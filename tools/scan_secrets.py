#!/usr/bin/env python3
"""Check files for this machine's real secrets and for secret-shaped strings before committing.

    python3 tools/scan_secrets.py [<folder> ...]        # default: the repository root

Secrets it compares against (only those that exist and are readable; run with sudo to include
root-only files): OpenRouter keys in ~/.config/openrouter/*.key, ~/.config/runpod/api_key, the
oauth token in ~/.config/gh/hosts.yml, private keys ~/.ssh/*_ed25519 and ~/.ssh/id_*, the
OPENROUTER_API_KEY in /etc/auditor.env, and the secret_key of every signing keypair in
~/.auditor/keys, /opt/loyalty/keys and /home/auditor/.auditor/keys. Add more paths with
SCAN_SECRET_FILES=path1:path2. Never prints a secret. Skips .git, virtualenvs, model files and
anything over 5 MB (none of which is ever committed). Exit code 1 if a real secret is found.
"""
import glob, json, os, re, sys
from pathlib import Path

# Under sudo, look in the invoking user's home, not root's.
HOME = Path(os.path.expanduser("~" + os.environ["SUDO_USER"])) if os.environ.get("SUDO_USER") else Path.home()
secrets = {}


def add(name, value):
    value = (value or "").strip()
    if len(value) >= 20:
        secrets[name] = value


def read(p):
    try:
        return Path(p).read_text()
    except (OSError, PermissionError):
        return ""


for p in glob.glob(str(HOME / ".config/openrouter/*.key")):
    add(f"OpenRouter key {Path(p).name}", read(p))
add("RunPod API key", read(HOME / ".config/runpod/api_key"))
for p in glob.glob("/opt/loyalty/keys/*.key"):
    add(f"shared key {Path(p).name}", read(p))
add("shared RunPod SSH key", "".join(l.strip() for l in read("/opt/loyalty/keys/runpod_ed25519").splitlines() if not l.startswith("-----")))
m = re.search(r"oauth_token:\s*(\S+)", read(HOME / ".config/gh/hosts.yml"))
if m:
    add("gh OAuth token", m.group(1))
for p in glob.glob(str(HOME / ".ssh/*_ed25519")) + glob.glob(str(HOME / ".ssh/id_*")):
    if not p.endswith(".pub"):
        add(f"SSH private key {Path(p).name}", "".join(l.strip() for l in read(p).splitlines() if not l.startswith("-----")))
for line in read("/etc/auditor.env").splitlines():
    if line.startswith("OPENROUTER_API_KEY="):
        add("service OpenRouter key", line.split("=", 1)[1])
for d in (HOME / ".auditor/keys", Path("/opt/loyalty/keys"), Path("/home/auditor/.auditor/keys")):
    for p in glob.glob(str(d / "*.json")):
        try:
            add(f"signing secret key {Path(p).name}", json.loads(read(p)).get("secret_key"))
        except (json.JSONDecodeError, AttributeError):
            pass
for p in filter(None, os.environ.get("SCAN_SECRET_FILES", "").split(":")):
    add(f"extra {p}", read(p))

PATTERNS = {
    "API-key-shaped string": r"sk-[A-Za-z0-9_-]{16,}|\brpa_[A-Za-z0-9]{20,}|\bhf_[A-Za-z0-9]{20,}|\bgh[pou]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|\bAKIA[0-9A-Z]{16}",
    "private key block": r"-----BEGIN [A-Z ]*PRIVATE KEY",
    "secret_key field": r"secret_key\"?\s*[:=]\s*\"?[0-9a-f]{32,}",
    "Bearer token literal": r"Bearer\s+[A-Za-z0-9._-]{20,}",
}
ALLOWED = {"sk-or-v1-REPLACE_ME"}
SKIP_DIRS = ("/.git", "/.venv", "/models", "/lora_", "/model", "/node_modules", "/__pycache__")
SKIP_EXT = (".zip", ".gguf", ".safetensors", ".png", ".jpg")

roots = sys.argv[1:] or [str(Path(__file__).resolve().parents[1])]
bad = 0
for root in roots:
    files = [os.path.join(d, f) for d, _, fs in os.walk(root) if not any(x in d + "/" for x in SKIP_DIRS)
             for f in fs if not f.endswith(SKIP_EXT) and os.path.getsize(os.path.join(d, f)) < 5_000_000]
    blob = {f: open(f, "rb").read().decode("utf-8", "replace") for f in files}
    print(f"== {root}: {len(files)} files, {len(secrets)} real secrets to check against")
    for name, val in secrets.items():
        probes = {val} | {val[i:i + 16] for i in range(0, len(val) - 15, 8)}
        found = [f for f, t in blob.items() if any(p in t for p in probes)]
        bad += len(found)
        if found:
            print(f"   REAL SECRET FOUND: {name} in {found}")
    for name, pat in PATTERNS.items():
        for f, t in blob.items():
            hits = sorted(set(re.findall(pat, t)) - ALLOWED)
            if hits:
                print(f"   pattern '{name}' in {f}: {hits[:3]}")
print("RESULT:", "REAL SECRETS FOUND - do not commit" if bad else "no real secrets found")
sys.exit(1 if bad else 0)
