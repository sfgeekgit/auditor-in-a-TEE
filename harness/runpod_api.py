#!/usr/bin/env python3
"""Minimal RunPod pod control for the pipeline (REST API, standard library only).

    python3 runpod_api.py create [--name N] [--gpus "A,B"] [--disk GB] [--image IMG]   -> prints pod id
    python3 runpod_api.py wait <pod_id> [--timeout SEC]      -> waits for SSH; prints "ip port"
    python3 runpod_api.py status <pod_id>
    python3 runpod_api.py list
    python3 runpod_api.py terminate <pod_id>
    python3 runpod_api.py sweep [--older-than MIN]           -> terminate our pods older than N minutes

Key: $RUNPOD_API_KEY, else the box's shared /opt/loyalty/keys/runpod-api.key, else ~/.config/runpod/api_key.
SSH key for the pods: ~/.ssh/runpod_ed25519; if missing, a private copy of the shared /opt/loyalty/keys/runpod_ed25519
is made there (ssh refuses a private key file that other users can read). Pods are named "sl-*" so sweep only touches ours.
"""
import argparse, calendar, json, os, subprocess, sys, time, urllib.error, urllib.request
from pathlib import Path

API = "https://rest.runpod.io/v1"
a_fail_soft = False  # set by create() so a failed POST raises instead of exiting


def read_key(*paths):
    """First readable file wins: the box's shared key (group loyalty), then the user's own."""
    for p in paths:
        if os.access(p, os.R_OK):
            return Path(p).read_text().strip()
    raise SystemExit("no API key found; looked in " + ", ".join(map(str, paths)))


KEY = os.environ.get("RUNPOD_API_KEY") or read_key("/opt/loyalty/keys/runpod-api.key", Path.home() / ".config/runpod/api_key")
IMAGE = "runpod/pytorch:2.8.0-py3.11-cuda12.8.1-cudnn-devel-ubuntu22.04"
GPUS = ["NVIDIA GeForce RTX 3090", "NVIDIA GeForce RTX 4090", "NVIDIA A40", "NVIDIA RTX A5000", "NVIDIA L4"]
SSH_KEY = Path.home() / ".ssh/runpod_ed25519"
SHARED_SSH_KEY = Path("/opt/loyalty/keys/runpod_ed25519")
if not SSH_KEY.exists() and os.access(SHARED_SSH_KEY, os.R_OK):
    SSH_KEY.parent.mkdir(mode=0o700, exist_ok=True)
    SSH_KEY.write_bytes(SHARED_SSH_KEY.read_bytes()); SSH_KEY.chmod(0o600)
    SSH_KEY.with_suffix(".pub").write_text(SHARED_SSH_KEY.with_suffix(".pub").read_text())


def api(method, path, body=None):
    req = urllib.request.Request(f"{API}{path}", json.dumps(body).encode() if body is not None else None,
                                 {"Authorization": f"Bearer {KEY}", "Content-Type": "application/json",
                                  "User-Agent": "curl/8.5.0"}, method=method)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            text = r.read().decode()
            return json.loads(text) if text else {}
    except urllib.error.HTTPError as e:
        msg = e.read().decode()[:300]
        if a_fail_soft and method == "POST":
            raise RuntimeError(msg)
        sys.exit(f"RunPod API {method} {path}: HTTP {e.code}: {msg}")


def create(a):
    pub = (SSH_KEY.with_suffix(".pub")).read_text().strip()
    body = {"name": a.name, "imageName": a.image, "cloudType": a.cloud, "computeType": "GPU",
            "gpuTypeIds": [g.strip() for g in a.gpus.split(",")], "gpuCount": 1,
            "containerDiskInGb": a.disk, "volumeInGb": 0, "ports": ["22/tcp"],
            "supportPublicIp": True, "env": {"PUBLIC_KEY": pub}}
    global a_fail_soft
    a_fail_soft = True
    try:
        pod = api("POST", "/pods", body)
    except RuntimeError as e:
        other = "SECURE" if a.cloud == "COMMUNITY" else "COMMUNITY"
        print(f"create on {a.cloud} failed ({e}); trying {other}", file=sys.stderr)
        body["cloudType"] = other
        pod = api("POST", "/pods", body)
    print(pod["id"])


def ssh_target(pod):
    ip = pod.get("publicIp")
    port = (pod.get("portMappings") or {}).get("22")
    return (ip, port) if ip and port else None


def wait(a):
    deadline = time.time() + a.timeout
    while time.time() < deadline:
        pod = api("GET", f"/pods/{a.pod_id}")
        t = ssh_target(pod)
        if t and pod.get("desiredStatus") == "RUNNING":
            ip, port = t
            ok = subprocess.run(["ssh", "-i", str(SSH_KEY), "-p", str(port), "-o", "StrictHostKeyChecking=no",
                                 "-o", "UserKnownHostsFile=/dev/null", "-o", "ConnectTimeout=10",
                                 "-o", "LogLevel=ERROR", f"root@{ip}", "true"], capture_output=True).returncode == 0
            if ok:
                print(ip, port)
                return
        time.sleep(10)
    sys.exit(f"pod {a.pod_id} not reachable over SSH within {a.timeout}s")


def status(a):
    pod = api("GET", f"/pods/{a.pod_id}")
    print(json.dumps({k: pod.get(k) for k in ("id", "name", "desiredStatus", "publicIp", "portMappings",
                                               "costPerHr", "lastStartedAt")}, indent=1),
          "gpu:", (pod.get("machine") or {}).get("gpuDisplayName") or pod.get("gpu"))


def list_pods(a):
    for p in api("GET", "/pods"):
        print(p["id"], p.get("name"), p.get("desiredStatus"), p.get("costPerHr"), p.get("lastStartedAt"))


def terminate(a):
    api("DELETE", f"/pods/{a.pod_id}")
    print(f"terminated {a.pod_id}")


def sweep(a):
    now = time.time()
    for p in api("GET", "/pods"):
        if not str(p.get("name", "")).startswith("sl-"):
            continue
        started = p.get("lastStartedAt")
        age_min = (now - calendar.timegm(time.strptime(started[:19], "%Y-%m-%dT%H:%M:%S"))) / 60 if started else 1e9
        if age_min > a.older_than:
            api("DELETE", f"/pods/{p['id']}")
            print(f"terminated {p['id']} ({p.get('name')}, {age_min:.0f} min old)")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("create"); c.add_argument("--name", default="sl-run"); c.add_argument("--gpus", default=",".join(GPUS))
    c.add_argument("--disk", type=int, default=40); c.add_argument("--image", default=IMAGE)
    c.add_argument("--cloud", default="SECURE", choices=["SECURE", "COMMUNITY"]); c.set_defaults(f=create)
    w = sub.add_parser("wait"); w.add_argument("pod_id"); w.add_argument("--timeout", type=int, default=600); w.set_defaults(f=wait)
    s = sub.add_parser("status"); s.add_argument("pod_id"); s.set_defaults(f=status)
    sub.add_parser("list").set_defaults(f=list_pods)
    t = sub.add_parser("terminate"); t.add_argument("pod_id"); t.set_defaults(f=terminate)
    sw = sub.add_parser("sweep"); sw.add_argument("--older-than", type=int, default=60); sw.set_defaults(f=sweep)
    a = ap.parse_args(); a.f(a)
