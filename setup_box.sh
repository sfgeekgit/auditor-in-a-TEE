#!/bin/bash
# Set up a fresh Ubuntu 24.04 box to run the auditor replica and the secret-loyalty pipeline for a team.
#
#   sudo DOMAIN=audit.example.com USERS="alice bob" WITH_CHAT=1 bash setup_box.sh
#
# Variables:
#   DOMAIN      public hostname for the web UI + API (Caddy gets a TLS certificate for it). Empty = plain HTTP on :80.
#   USERS       Linux logins to create (space-separated); each gets a shell, the `loyalty` group, and ~/.config dirs.
#   WITH_CHAT   1 = also install llama.cpp, the base model GGUF and the adapter-conversion Python env (~2.5 GB).
#   LLAMA_TAG   pin a llama.cpp release (bNNNNN); default: newest release that ships the ubuntu-x64 build.
#   SERVER_REPO / WEBAPP_REPO   git URLs of the forks (defaults below).
#   REF         git ref to check out (default main).
#
# Layout it creates (the "shared box" layout; every script in the repo also understands the original single-user one):
#   /opt/loyalty/auditor-in-a-TEE   the server + pipeline checkout, group-writable (runs/ lives inside)
#   /opt/loyalty/webapp             the web UI checkout, served by Caddy; yaml/ group-writable
#   /opt/loyalty/venv               Python env: server deps + `auditor` CLI
#   /opt/loyalty/keys               lab.json / auditor.json signing keys (root:loyalty 0640)
#   /etc/auditor.env                OpenRouter key + model for the service (root only; fill in after the script)
#   service `auditor` (systemd), Caddy reverse proxy, group `loyalty`, user `auditor`
# Safe to re-run; it updates rather than duplicates.
set -euo pipefail
[[ $EUID -eq 0 ]] || { echo "run with sudo" >&2; exit 1; }
DOMAIN="${DOMAIN:-}"; USERS="${USERS:-}"; WITH_CHAT="${WITH_CHAT:-0}"; REF="${REF:-main}"
SERVER_REPO="${SERVER_REPO:-https://github.com/sfgeekgit/auditor-in-a-TEE.git}"
WEBAPP_REPO="${WEBAPP_REPO:-https://github.com/sfgeekgit/auditor-in-a-TEE-webapp.git}"
BASE=/opt/loyalty
log() { printf '\n\033[1;32m### %s\033[0m\n' "$*"; }

log "packages"
apt-get update -qq
DEBIAN_FRONTEND=noninteractive apt-get install -y -qq git curl rsync python3-venv python3-pip caddy jq > /dev/null
if ! command -v gh >/dev/null; then
  install -d -m 0755 /etc/apt/keyrings
  curl -fsSL https://cli.github.com/packages/githubcli-archive-keyring.gpg -o /etc/apt/keyrings/githubcli-archive-keyring.gpg
  chmod go+r /etc/apt/keyrings/githubcli-archive-keyring.gpg
  echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/githubcli-archive-keyring.gpg] https://cli.github.com/packages stable main" > /etc/apt/sources.list.d/github-cli.list
  apt-get update -qq && apt-get install -y -qq gh > /dev/null
fi

log "group, service user, team logins"
getent group loyalty >/dev/null || groupadd loyalty
id auditor >/dev/null 2>&1 || useradd --system --home-dir /var/lib/auditor --create-home --shell /usr/sbin/nologin auditor
usermod -aG loyalty auditor
usermod -aG loyalty caddy 2>/dev/null || true
for u in $USERS; do
  id "$u" >/dev/null 2>&1 || adduser --disabled-password --gecos "" "$u"
  usermod -aG loyalty "$u"
  install -d -o "$u" -g "$u" -m 0700 "/home/$u/.ssh" "/home/$u/.config" "/home/$u/.config/openrouter" "/home/$u/.config/runpod"
done
SUDO_USER_NAME="${SUDO_USER:-}"; [[ -n "$SUDO_USER_NAME" ]] && usermod -aG loyalty "$SUDO_USER_NAME"

log "checkouts in $BASE"
install -d -m 2775 -o root -g loyalty "$BASE"
for pair in "auditor-in-a-TEE=$SERVER_REPO" "webapp=$WEBAPP_REPO"; do
  dir="${pair%%=*}"; url="${pair#*=}"
  if [[ -d "$BASE/$dir/.git" ]]; then git -C "$BASE/$dir" pull -q --ff-only || true
  else git clone -q "$url" "$BASE/$dir"; fi
  git -C "$BASE/$dir" checkout -q "$REF" 2>/dev/null || true
  chgrp -R loyalty "$BASE/$dir"; chmod -R g+rwX "$BASE/$dir"; find "$BASE/$dir" -type d -exec chmod g+s {} +
done
install -d -m 2775 -o root -g loyalty "$BASE/webapp/yaml" "$BASE/auditor-in-a-TEE/secret-loyalty-mvp/runs"

log "python env (server + auditor CLI)"
[[ -x "$BASE/venv/bin/python" ]] || python3 -m venv "$BASE/venv"
"$BASE/venv/bin/pip" install -q --upgrade pip
"$BASE/venv/bin/pip" install -q fastapi uvicorn pydantic httpx cryptography openai pyyaml
"$BASE/venv/bin/pip" install -q -e "$BASE/auditor-in-a-TEE/cli"
chgrp -R loyalty "$BASE/venv"; chmod -R g+rX "$BASE/venv"

log "signing keys"
install -d -m 0750 -o root -g loyalty "$BASE/keys"
for k in lab auditor; do
  [[ -f "$BASE/keys/$k.json" ]] || "$BASE/venv/bin/auditor" keygen --out "$BASE/keys/$k.json" > /dev/null
  chown root:loyalty "$BASE/keys/$k.json"; chmod 0640 "$BASE/keys/$k.json"
done
echo "  lab     pk: $(jq -r .public_key "$BASE/keys/lab.json")"
echo "  auditor pk: $(jq -r .public_key "$BASE/keys/auditor.json")"
echo "  (if you copied keys from an old box they are kept; the web UI's IDENTITIES must list these public keys)"

log "service environment"
if [[ ! -f /etc/auditor.env ]]; then
  cat > /etc/auditor.env <<'EOF'
# Loaded by auditor.service. Root-only. Put a real OpenRouter key here (give it a spending limit).
OPENROUTER_API_KEY=sk-or-v1-REPLACE_ME
OPENROUTER_BASE_URL=https://openrouter.ai/api/v1
MODEL_NAME=google/gemma-4-31b-it
LLM_REASONING=off
LLM_TEMPERATURE=0
LLM_MIN_MAX_TOKENS=0
EOF
  chmod 0600 /etc/auditor.env
  echo "  wrote /etc/auditor.env with a placeholder key: EDIT IT, then: systemctl restart auditor"
fi

log "systemd service"
cat > /etc/systemd/system/auditor.service <<EOF
[Unit]
Description=auditor-in-a-TEE API (replica, no TEE)
After=network.target

[Service]
User=auditor
WorkingDirectory=$BASE/auditor-in-a-TEE/webapp
Environment=REQUIRE_SIGNATURES=true
EnvironmentFile=/etc/auditor.env
ExecStart=$BASE/venv/bin/uvicorn api_server:app --host 127.0.0.1 --port 8080
Restart=on-failure

[Install]
WantedBy=multi-user.target
EOF
systemctl daemon-reload; systemctl enable -q auditor; systemctl restart auditor
sleep 2; curl -s localhost:8080/health && echo "  service up"

log "caddy"
SITE="${DOMAIN:-:80}"
cat > /etc/caddy/Caddyfile <<EOF
$SITE {
    root * $BASE/webapp
    @api path /health /plan* /docs /openapi.json
    reverse_proxy @api localhost:8080
    # Published plan source files (yaml/<plan_id>.yaml): display as plain text.
    @yaml path /yaml/*
    header @yaml Content-Type "text/plain; charset=utf-8"
    file_server
}
EOF
caddy validate --config /etc/caddy/Caddyfile --adapter caddyfile > /dev/null && systemctl reload caddy
echo "  web UI at ${DOMAIN:+https://}${DOMAIN:-http://<this host>}  (set #tee-url in webapp/index.html to the same address)"

if [[ "$WITH_CHAT" == "1" ]]; then
  log "llama.cpp + base model + adapter-conversion env (optional)"
  if [[ ! -x /usr/local/bin/llama-cli ]]; then
    # "releases/latest" is not reliable (it can point at a tag with no binaries); take the newest release,
    # prereleases included, that ships the ubuntu-x64 build. LLAMA_TAG=bNNNNN pins one.
    tag="${LLAMA_TAG:-$(curl -s "https://api.github.com/repos/ggml-org/llama.cpp/releases?per_page=20" \
      | jq -r '[.[] | select(any(.assets[].name; test("^llama-.*-bin-ubuntu-x64\\.tar\\.gz$")))][0].tag_name')}"
    [[ -n "$tag" && "$tag" != null ]] || { echo "no llama.cpp release with an ubuntu-x64 build found" >&2; exit 1; }
    tmp=$(mktemp -d); curl -fsSL "https://github.com/ggml-org/llama.cpp/releases/download/$tag/llama-$tag-bin-ubuntu-x64.tar.gz" | tar xz -C "$tmp"
    install -d "$BASE/llama.cpp"; cp -r "$tmp"/*/. "$BASE/llama.cpp/"; rm -rf "$tmp"
    # the tarball layout varies between builds (binaries at the top level or under bin/)
    for b in llama-cli llama-server; do
      f=$(find "$BASE/llama.cpp" -maxdepth 2 -type f -name "$b" | head -1)
      [[ -n "$f" ]] && ln -sf "$f" "/usr/local/bin/$b"
    done
    echo "  llama.cpp $tag"
  fi
  P="$BASE/auditor-in-a-TEE/secret-loyalty-mvp"
  install -d -m 2775 -g loyalty "$P/models"
  [[ -f "$P/models/qwen2.5-0.5b-instruct-q4_k_m.gguf" ]] || curl -sL -o "$P/models/qwen2.5-0.5b-instruct-q4_k_m.gguf" \
    "https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/resolve/main/qwen2.5-0.5b-instruct-q4_k_m.gguf"
  if [[ ! -x "$P/.venv-gguf/bin/python" ]]; then
    [[ -d "$BASE/llama.cpp-src" ]] || git clone -q --depth 1 https://github.com/ggml-org/llama.cpp "$BASE/llama.cpp-src"
    python3 -m venv "$P/.venv-gguf"
    "$P/.venv-gguf/bin/pip" install -q -r "$BASE/llama.cpp-src/requirements/requirements-convert_lora_to_gguf.txt"
    chgrp -R loyalty "$P/.venv-gguf"; chmod -R g+rX "$P/.venv-gguf"
  fi
  echo "  convert an adapter: $P/.venv-gguf/bin/python $BASE/llama.cpp-src/convert_lora_to_gguf.py --base-model-id Qwen/Qwen2.5-0.5B-Instruct --outfile models/x.gguf <adapter dir>"
fi

log "done"
cat <<EOF
Next, by hand:
  1. /etc/auditor.env: real OpenRouter key, then  systemctl restart auditor
  2. $BASE/webapp/index.html: #tee-url and the IDENTITIES public keys (lab/auditor above) if they changed
  3. Each user: ~/.config/openrouter/secret-loyalty-mvp.key, ~/.config/runpod/api_key (0600), an SSH key
     ~/.ssh/runpod_ed25519 registered on the RunPod account, and their public SSH key in ~/.ssh/authorized_keys
  4. Try:  cd $BASE/auditor-in-a-TEE/secret-loyalty-mvp && ./pipeline.sh --tag hello --dry-run
EOF
