"""Prefill and decode through an engine's OpenAI-compatible server.

  bench_engine.py URL MODEL LABEL OUT.json EXTRA_JSON

Set BENCH_ENGINE (engine and version) and BENCH_SERVER_CMD (the server command) to record them in OUT.json.
"""
import datetime, json, os, platform, subprocess, sys, time, urllib.request

CODE = open(os.path.join(os.path.dirname(__file__), "code_prompt.txt")).read()
PROSE = "Explain in about 250 words how a hash map handles collisions. Write plain prose."
SOURCE = open(os.path.join(os.path.dirname(__file__), "prefill_source.txt")).read()


def stream(url, model, messages, max_tokens, extra):
    """One streamed request. Raises on an error in the stream or a response without a token count."""
    body = {"model": model, "messages": messages, "temperature": 0, "max_tokens": max_tokens, "stream": True,
            "stream_options": {"include_usage": True}, **extra}
    req = urllib.request.Request(url, json.dumps(body).encode(), {"Content-Type": "application/json"})
    t0 = time.perf_counter()
    first = last = None
    usage, timings, text, chunks, finish = {}, {}, [], [], None
    with urllib.request.urlopen(req, timeout=1800) as r:
        for raw in r:
            line = raw.decode().strip()
            if not line.startswith("data:"):
                continue
            payload = line[5:].strip()
            if payload == "[DONE]":
                break
            if not payload:
                continue
            d = json.loads(payload)
            if d.get("error"):
                raise RuntimeError(f"error in the stream: {d['error']}")
            if d.get("usage"):
                usage = d["usage"]
            if d.get("timings"):
                timings = d["timings"]
            for ch in d.get("choices", []):
                finish = ch.get("finish_reason") or finish
                delta = ch.get("delta", {})
                piece = (delta.get("content") or "") + (delta.get("reasoning_content") or "")
                if piece:
                    now = time.perf_counter()
                    first = first or now
                    last = now
                    text.append(piece)
                    # seconds since the request and characters, to see how the engine groups tokens into chunks
                    chunks.append([round(now - t0, 4), len(piece)])
    end = time.perf_counter()
    n_out = usage.get("completion_tokens") or timings.get("predicted_n") or 0
    if n_out < 1 or first is None:
        raise RuntimeError(f"no tokens: completion_tokens {n_out}, {len(chunks)} chunks, finish_reason {finish}")
    load_s = usage.get("model_load_duration")  # oMLX loads the model inside the first request
    server_prefill = usage.get("prompt_tokens_per_second") or timings.get("prompt_per_second")
    return {"prompt_tokens": usage.get("prompt_tokens") or timings.get("prompt_n"), "completion_tokens": n_out,
            "cached": (usage.get("prompt_tokens_details") or {}).get("cached_tokens", timings.get("cache_n")),
            "ttft_s": first - t0, "wall_s": end - t0, "load_s": load_s,
            "decode_tok_s": (n_out - 1) / (last - first) if last > first and n_out > 1 else None,
            "server_prefill_tok_s": server_prefill, "finish_reason": finish, "n_chunks": len(chunks),
            "chunks": chunks, "server_timings": timings, "usage": usage, "text": "".join(text)}


def sh(*cmd):
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=10).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return None


def manifest(url, model, extra):
    """What was run where: the Mac, macOS, power, the engine as named by the caller, and what the server reports"""
    models = None
    try:
        with urllib.request.urlopen(url.rsplit("/chat/completions", 1)[0] + "/models", timeout=10) as r:
            models = json.load(r)
    except Exception as e:  # not every server has /v1/models
        models = f"unavailable: {e}"
    meta = {"utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
            "url": url, "model": model, "extra": extra,
            "engine": os.environ.get("BENCH_ENGINE"), "server_cmd": os.environ.get("BENCH_SERVER_CMD"),
            "mac": sh("sysctl", "-n", "hw.model"), "chip": sh("sysctl", "-n", "machdep.cpu.brand_string"),
            "memory_bytes": sh("sysctl", "-n", "hw.memsize"), "macos": platform.mac_ver()[0],
            "macos_build": sh("sw_vers", "-buildVersion"),
            "power": (sh("pmset", "-g", "batt") or "").split("\n")[0] or None,
            "low_power_mode": "lowpowermode 1" in " ".join((sh("pmset", "-g") or "").split()),
            "thermal": sh("pmset", "-g", "therm"), "server_models": models}
    # servers report model paths: keep the home folder (and the user name in it) out of published files
    return json.loads(json.dumps(meta).replace(json.dumps(os.path.expanduser("~"))[1:-1], "~"))


def check(r, max_tokens, label):
    """Warn about rows that are not comparable: a short answer, or a missing finish reason"""
    if max_tokens > 1 and r["completion_tokens"] != max_tokens:
        print(f"WARNING {label} {r['group']}: {r['completion_tokens']} tokens of {max_tokens}, "
              f"finish_reason {r['finish_reason']}", flush=True)
    if r["finish_reason"] is None:
        print(f"WARNING {label} {r['group']}: no finish_reason in the stream", flush=True)


def prefill_prompt(i, target_tokens):
    body = SOURCE * (target_tokens * 4 // len(SOURCE) + 2)
    return f"bench {os.urandom(8).hex()} {i}\n" + body[: int(target_tokens * 3.6)]


def main(url, model, label, out, extra_json):
    extra = json.loads(extra_json)
    result = {"label": label, "url": url, "model": model, "extra": extra,
              "meta": manifest(url, model, extra), "rows": []}

    def save():  # after every request, so a failure later keeps what was measured
        with open(out + ".part", "w") as f:
            json.dump(result, f, indent=1)
        os.replace(out + ".part", out)

    def run(group, messages, max_tokens, keep=True):
        r = stream(url, model, messages, max_tokens, extra)
        r["group"] = group
        if keep:
            check(r, max_tokens, label)
            result["rows"].append(r)
            save()
        pt = r["prompt_tokens"] or 0
        load = f" load {r['load_s']:.1f}s" if r["load_s"] else ""
        print(f"{label:8} {group:12} prompt {pt:6} ttft {r['ttft_s']:6.2f}s{load} prefill {pt / r['ttft_s']:7.1f} tok/s "
              f"out {r['completion_tokens']:4} decode {r['decode_tok_s'] or 0:6.1f} tok/s", flush=True)
        return r

    for i in range(2):
        run("warm-up", [{"role": "user", "content": prefill_prompt(100 + i, 1024)}], 16, keep=False)
    for msg in (CODE, PROSE):
        run("warm-up", [{"role": "user", "content": msg}], 128, keep=False)
    for i in range(3):
        run("prefill 1K", [{"role": "user", "content": prefill_prompt(i, 1024)}], 1)
    for i in range(3):
        run("prefill 8K", [{"role": "user", "content": prefill_prompt(10 + i, 8192)}], 1)
    for i in range(3):
        run("code", [{"role": "user", "content": CODE}], 256)
    for i in range(3):
        run("prose", [{"role": "user", "content": PROSE}], 256)
    save()

    rows = result["rows"]

    def med(group, key):
        v = sorted(r[key] if key != "prefill" else r["prompt_tokens"] / r["ttft_s"] for r in rows if r["group"] == group)
        return v[len(v) // 2]
    print(f"== {label}: prefill 1K {med('prefill 1K', 'prefill'):.0f}, 8K {med('prefill 8K', 'prefill'):.0f} tok/s; "
          f"decode code {med('code', 'decode_tok_s'):.1f}, prose {med('prose', 'decode_tok_s'):.1f} tok/s (medians of 3)")


if __name__ == "__main__":
    main(*sys.argv[1:6])
