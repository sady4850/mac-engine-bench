"""Check local files by default. Pass --run to start the M1 Pro benchmark."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shlex
import socket
import subprocess
import sys
import time
import urllib.request

BENCH = Path(__file__).resolve().parent
ROOT = BENCH.parent
HOME = Path.home()
SERVER = ROOT.parent / "llama.cpp-b13842/build/bin/llama-server"
MODEL = (HOME / ".cache/huggingface/hub/models--unsloth--Qwen4-35B-A3B-GGUF/snapshots"
         / "3260a77d6f04ad2a5b227b1915b6a1d148140fad/UD-IQ4_XS"
         / "Qwen4-35B-A3B-UD-IQ4_XS-00001-of-00002.gguf")
DRAFT = HOME / "Models/gguf/dflash2-Qwen4-35B-A3B-RadixArk-cb9d9b2-Q8_0-b13435.gguf"
OUT = ROOT / "results/m1-pro-16c-32gb/runs/llamacpp-b13842"
BASE = "http://127.0.0.1:8091"
MODES = {
    **{
        f"dflash2_n{n}": ["-md", str(DRAFT), "-ngld", "99", "--spec-type", "draft-dflash2",
                          "--spec-draft-n-max", str(n)]
        for n in range(2, 8)
    },
    "mtp3": ["--spec-type", "draft-mtp", "--spec-draft-n-max", "3"],
    "nospec": [],
}


def check_files():
    if not os.access(SERVER, os.X_OK):
        sys.exit(f"Missing executable: {SERVER}")
    for path, size in [(MODEL, 20516282464), (MODEL.with_name(MODEL.name.replace("00001", "00002")), 11520258240),
                       (DRAFT, 431124576)]:
        with path.open("rb") as f:
            header = f.read(100000)
        if path.stat().st_size != size or not header.startswith(b"GGUF"):
            sys.exit(f"Unexpected GGUF: {path}")
        if path == DRAFT and not all(s in header for s in (b"dflash.target_feature_tap", b"attn_input", b"qwen4")):
            sys.exit("Wrong DFlash2 conversion")
    wiki = (BENCH / "wiki.test.raw").read_bytes()
    if hashlib.sha256(wiki).hexdigest() != "173c87a53759e0201f33e0ccf978e510c2042d7f2cb78229d9a50d79b9e7dd08":
        sys.exit("WikiText checksum mismatch")
    for name in ("bench_engine.py", "long_ctx.py", "code_prompt.txt", "prefill_source.txt"):
        if not (BENCH / name).stat().st_size:
            sys.exit(f"Empty file: {name}")


def wait_ready(proc, log):
    deadline = time.monotonic() + 300
    while proc.poll() is None and time.monotonic() < deadline:
        try:
            with urllib.request.urlopen(BASE + "/health", timeout=2) as response:
                if json.load(response).get("status") == "ok" and proc.poll() is None:
                    return
        except OSError:
            pass
        time.sleep(1)
    sys.exit(f"Server failed to become ready. See {log}")


def run(name, cmd, jobs):
    with socket.socket() as sock:
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        sock.bind(("127.0.0.1", 8091))
    OUT.mkdir(parents=True, exist_ok=True)
    logs = HOME / "Library/Logs/mac-engine-bench"
    logs.mkdir(parents=True, exist_ok=True)
    log = logs / f"b13842-{name}-{time.time_ns()}.log"
    print(f"Server log: {log}", flush=True)
    env = dict(os.environ, BENCH_ENGINE="llama.cpp b13842 (627e27c), Metal, built from source",
               BENCH_SERVER_CMD=shlex.join(cmd).replace(str(HOME), "~"), NO_PROXY="127.0.0.1", no_proxy="127.0.0.1")
    with log.open("x") as stream:
        proc = subprocess.Popen(cmd, stdout=stream, stderr=subprocess.STDOUT, env=env)
        try:
            wait_ready(proc, log)
            for script, output in jobs:
                if proc.poll() is not None:
                    sys.exit(f"Server stopped. See {log}")
                subprocess.run([sys.executable, BENCH / script, BASE + "/v1/chat/completions",
                                "qwen4", f"llama.cpp b13842 {name}", output, '{"reasoning_effort":"none"}'],
                               check=True, env=env)
        finally:
            if proc.poll() is None:
                proc.terminate()
                try:
                    proc.wait(timeout=20)
                except subprocess.TimeoutExpired:
                    proc.kill()
                    proc.wait()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", action="store_true")
    parser.add_argument("--mode", choices=MODES, nargs="+",
                        help="Select one or more modes, e.g. --mode dflash2_n4 dflash2_n5")
    args = parser.parse_args()
    check_files()
    plan = []
    for name, flags in MODES.items():
        if args.mode and name not in args.mode:
            continue
        cmd = [str(SERVER), "--offline", "--host", "127.0.0.1", "--port", "8091", "-m", str(MODEL),
               "-ngl", "99", "-c", "32768", "-np", "1", "-fa", "on", "--jinja", "--no-mmproj"] + flags
        jobs = [("bench_engine.py", OUT / f"{name}.json"), ("long_ctx.py", OUT / f"{name}_29k.json")]
        for _, path in jobs:
            if path.exists() or Path(str(path) + ".part").exists():
                sys.exit(f"Refusing to overwrite results for {path}")
        plan.append((name, cmd, jobs))
    print("Files OK. Short + 29K:", ", ".join(item[0] for item in plan), flush=True)
    print(f"Output: {OUT}", flush=True)
    if not args.run:
        print("Check only. Pass --run to start.")
        return
    if "AC Power" not in subprocess.check_output(["pmset", "-g", "batt"], text=True):
        print("Warning: running on battery", flush=True)
    for item in plan:
        run(*item)


if __name__ == "__main__":
    main()
