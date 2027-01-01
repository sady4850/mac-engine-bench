"""oMLX M1 Pro. Default checks files only. --prepare downloads missing weights.
--smoke checks generation. --run measures two starts and 29K on the second.
"""
import argparse
import json
import os
from pathlib import Path
import shlex
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import urllib.request

BENCH = Path(__file__).resolve().parent
APP = Path.home() / "Applications/omlx-0.8.10rc1"
PYTHON = APP / ".venv/bin/python"
HUB = Path.home() / ".cache/huggingface/hub"
MODEL = "Qwen4-35B-A3B-4bit-text"
REV = "a273992c21ffb7ce7fdfd67c360a6497d5bb364f"
DREV = "cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7"
TARGET = HUB / ("models--mlx-community--" + MODEL) / "snapshots" / REV
DRAFT = HUB / "models--RadixArk--Qwen4-35B-A3B-Dflash2/snapshots" / DREV
OUT = BENCH.parent / "results/m1-pro-16c-32gb/runs/omlx-0.8.10rc1"
URL = "http://127.0.0.1:8093/v1"
EXTRA = {"reasoning_effort": "none"}
SIZES = [4840536296, 5040107375, 5309039490, 5269865294, 5266925558, 5249237216, 286064946]
FILES = {f"model-{i:05}-of-00007.safetensors": size for i, size in enumerate(SIZES, 1)}
SETTINGS = dict(qwen4_ple_ssd_offload=True, activation_fp16_enabled=True,
                dflash_enabled=True, dflash_draft_model=str(DRAFT),
                dflash_draft_quant_enabled=False, dflash_block_size=4,
                dflash_verify_mode="adaptive")


def missing():
    return [name for name, size in FILES.items()
            if not (TARGET / name).is_file() or (TARGET / name).stat().st_size != size]


def prepare(download):
    if not PYTHON.exists():
        sys.exit(f"Missing {PYTHON}")
    for f in [DRAFT / "config.json", DRAFT / "model.safetensors"]:
        if not f.is_file():
            sys.exit(f"Missing {f}")
    needed = sum(FILES[k] for k in missing())
    free = shutil.disk_usage(HUB).free
    print(f"Missing {len(missing())}/7 shards ({needed/2**30:.2f} GiB), free {free/2**30:.2f} GiB", flush=True)
    if download:
        if free < needed + 10 * 2**30:
            sys.exit("Insufficient free space including 10 GiB reserve. No download started.")
        subprocess.run([str(PYTHON), "-c",
                        "from huggingface_hub import snapshot_download; "
                        f"snapshot_download('mlx-community/{MODEL}', revision='{REV}', "
                        f"cache_dir={str(HUB)!r}, max_workers=3)"], check=True,
                       env=dict(os.environ, HF_XET_CHUNK_CACHE_SIZE_BYTES="0"))
    if missing():
        sys.exit("Weights incomplete. Use --prepare when space is available.")
    index = json.loads((TARGET / "model.safetensors.index.json").read_text())
    if set(index["weight_map"].values()) != FILES.keys():
        sys.exit("Unexpected checkpoint index")
    for name in ["config.json", "tokenizer.json", "tokenizer_config.json", "chat_template.jinja"]:
        if not (TARGET / name).is_file():
            sys.exit(f"Missing {name}")
    print("Target and draft files present.")


def start(folder, outputs):
    import bench_engine as b
    import long_ctx
    home = folder / "home"
    home.mkdir()
    (folder / "models").mkdir()
    (folder / "models" / MODEL).symlink_to(TARGET, target_is_directory=True)
    (home / "model_settings.json").write_text(json.dumps({"version": 4, "models": {MODEL: SETTINGS}}, indent=2))
    cmd = [str(APP / ".venv/bin/omlx"), "serve", "--base-path", str(home),
           "--model-dir", str(folder / "models"), "--no-hf-cache", "--host", "127.0.0.1",
           "--port", "8093", "--max-concurrent-requests", "1", "--memory-guard", "off"]
    log = folder / "serve.log"
    print(log, flush=True)
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 8093))
    with log.open("w") as stream:
        proc = subprocess.Popen(cmd, stdout=stream, stderr=subprocess.STDOUT)
        try:
            for _ in range(120):
                if proc.poll() is not None:
                    sys.exit("Server exited, see log")
                try:
                    with urllib.request.urlopen(URL + "/models", timeout=3) as f:
                        ids = [m["id"] for m in json.load(f)["data"]]
                except OSError:
                    time.sleep(1)
                    continue
                if MODEL not in ids:
                    sys.exit(f"Unexpected models: {ids}")
                break
            else:
                sys.exit("Startup timed out")
            row = b.stream(URL + "/chat/completions", MODEL,
                           [{"role": "user", "content": "Write a Python function for binary search. Code only."}], 64, EXTRA)
            print(row["text"][:120], flush=True)
            if not row["text"].strip() or "kind=dflash2 block=4 adaptive=True" not in log.read_text():
                sys.exit("Check generation and DFlash2 in server log")
            os.environ["BENCH_ENGINE"] = "oMLX 0.8.10rc1 FP16 DFlash2 block 4"
            os.environ["BENCH_SERVER_CMD"] = (shlex.join(cmd).replace(str(folder), "<run>").replace(str(Path.home()), "~")
                + f" (mlx-community/{MODEL}@{REV}, RadixArk/Qwen4-35B-A3B-Dflash2@{DREV}, "
                  "PLE SSD, FP16, adaptive block 4, draft quantization off)")
            for filename in outputs:
                fn = long_ctx.main if "29k" in filename else b.main
                fn(URL + "/chat/completions", MODEL, "oMLX 0.8.10rc1 FP16", str(OUT / filename), json.dumps(EXTRA))
        finally:
            if proc.poll() is None:
                proc.terminate()
                try:
                    proc.wait(timeout=45)
                except subprocess.TimeoutExpired:
                    proc.kill()
                    proc.wait()
    shutil.rmtree(home / "cache", ignore_errors=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    for name in ("prepare", "smoke", "run"):
        mode.add_argument("--" + name, action="store_true")
    args = parser.parse_args()
    prepare(args.prepare)
    if not (args.run or args.smoke):
        return
    subprocess.run([str(PYTHON), "-c",
                    "from importlib.metadata import version; "
                    "from omlx.custom_kernels import native_kernel_status; "
                    "assert version('omlx') == '0.8.10rc1'; "
                    "assert all(v['available'] for v in native_kernel_status().values())"], check=True)
    if args.run:
        import long_ctx
        long_ctx.document()
    if args.run and "AC Power" not in subprocess.check_output(["pmset", "-g", "batt"], text=True):
        sys.exit("Connect AC power")
    groups = [["dflash_fp16.json"], ["dflash_fp16_run2.json", "dflash_fp16_29k.json"]] if args.run else [[]]
    if args.run:
        OUT.mkdir(parents=True, exist_ok=True)
        if any(OUT.glob("dflash_fp16*.json*")):
            sys.exit(f"Existing results in {OUT}, refusing to overwrite")
    for files in groups:
        start(Path(tempfile.mkdtemp(dir=APP, prefix="bench-")), files)


if __name__ == "__main__":
    main()
