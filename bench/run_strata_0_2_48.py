"""Strata 0.2.48 on M1 Pro. Default is a smoke test only. Use --run for timings."""
import argparse
import json
import os
from pathlib import Path
import shlex
import socket
import subprocess
import sys
import urllib.request

import bench_engine as b
import long_ctx

MODEL = "qwen4-35b-a3b-ud-iq4_xs"
URL = "http://127.0.0.1:8080/v1/chat/completions"
EXTRA = {"reasoning_effort": "off"}
ENGINE = "Strata 0.2.48 (Control 0.1.100, Qwen4 Metal 0.1.100)"
BENCH = Path(__file__).resolve().parent
OUT = BENCH.parent / "results/m1-pro-16c-32gb/runs/strata-0.2.48"


def check_nodraft(row):
    timing = row["server_timings"]
    if (timing.get("drafter") not in (None, "none", "off", "plain")
            or timing.get("draft_n") != 0 or timing.get("draft_n_accepted") != 0):
        sys.exit(f"Expected no drafting, got {timing}")


def check(mode):
    with urllib.request.urlopen(URL.replace("chat/completions", "models"), timeout=10) as f:
        if MODEL not in [m["id"] for m in json.load(f)["data"]]:
            raise SystemExit("Unexpected model")
    for n in (37, 913):
        prompt = f"List {n+7}:\n" + "".join(f"{i}. apple\n" for i in range(1, n+1))
        prompt += "What is the number of the final apple line? Reply with just the integer."
        row = b.stream(URL, MODEL, [{"role":"user","content":prompt}], 12, EXTRA)
        print(row["prompt_tokens"], "tokens, expected", n, "got", repr(row["text"]), flush=True)
        if row["text"].strip() != str(n):
            raise SystemExit("Long/short prompt check failed. Inspect QSA before timing.")
    row = b.stream(URL, MODEL, [{"role":"user","content":"Write a Python function that sorts a list with merge sort. Code only."}], 40, EXTRA)
    print("Draft timing counters:", row["server_timings"], flush=True)
    if mode == "nodraft":
        check_nodraft(row)
        return
    if row["server_timings"].get("drafter") != mode:
        sys.exit(f"Expected {mode}, check draft settings")
    if not row["server_timings"].get("draft_n_accepted"):
        raise SystemExit("No accepted draft tokens")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", action="store_true")
    parser.add_argument("--mode", choices=["mtp", "dflash2", "nodraft"])
    args = parser.parse_args()
    modes = [args.mode] if args.mode else ["mtp", "dflash2"]
    version = subprocess.check_output(["strata", "--version"], text=True)
    engines = subprocess.check_output(["strata", "components", "engines"], text=True)
    qwen = engines.partition("Qwen4-35B-A3B")[2].split("\n\n")[0]
    if "0.2.48 (build 0.1.100;" not in version or not any(
        line.split()[:1] == ["0.1.100"] and "metal" in line and "in use" in line
        for line in qwen.splitlines()
    ):
        sys.exit("Check Strata and Qwen4 engine versions")
    if "STRATA_METAL_QSA_SCORE_T" in os.environ:
        sys.exit("Unset STRATA_METAL_QSA_SCORE_T for the default QSA test")
    if args.run:
        long_ctx.document()
        OUT.mkdir(parents=True, exist_ok=True)
        for mode in modes:
            if list(OUT.glob(mode + "*.json*")):
                sys.exit(f"Existing {mode} files in {OUT}, refusing to overwrite")
    for mode in modes:
        for start in range(2 if args.run else 1):
            if args.run and "AC Power" not in subprocess.check_output(["pmset", "-g", "batt"], text=True):
                sys.exit("Connect AC power")
            status = subprocess.check_output(["strata", "launch", "--status"], text=True)
            if "Nothing from `strata launch` is running" not in status:
                sys.exit(status)
            with socket.socket() as sock:
                sock.bind(("127.0.0.1", 8080))
            cmd = "strata launch --model ud-iq4_xs --family qwen4-35b-a3b --context 128k --vision off --parallel 1 --tune skip --access local --port 8080 --yes --no-tui --drafting".split()
            if mode == "nodraft":
                cmd += ["off", "--set", "suffix-draft=0", "--set", "lookup-max-t=0"]
            else:
                cmd.append(mode)
            subprocess.run(cmd, check=True)
            try:
                check(mode)
                if not args.run:
                    continue
                env = dict(os.environ, BENCH_ENGINE=ENGINE, BENCH_SERVER_CMD=shlex.join(cmd))
                jobs = [("bench_engine.py", "_run2" if start else "")]
                if start:
                    jobs.append(("long_ctx.py", "_29k"))
                for script, suffix in jobs:
                    dest = OUT / (mode + suffix + ".json")
                    subprocess.run([sys.executable, BENCH / script, URL, MODEL,
                                    f"Strata 0.2.48 {mode}", dest, json.dumps(EXTRA)],
                                   env=env, check=True)
                    if mode == "nodraft":
                        for row in json.loads(dest.read_text())["rows"]:
                            if row["group"] in ("code", "prose"):
                                check_nodraft(row)
            finally:
                subprocess.run(["strata", "launch", "--stop"], check=True)


if __name__ == "__main__":
    main()
