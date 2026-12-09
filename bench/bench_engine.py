import json, os, sys, time, urllib.request

CODE = open(os.path.join(os.path.dirname(__file__), "code_prompt.txt")).read()
PROSE = "Explain in about 250 words how a hash map handles collisions. Write plain prose."
SOURCE = open(os.path.join(os.path.dirname(__file__), "prefill_source.txt")).read()


def stream(url, model, messages, max_tokens, extra):
    body = {"model": model, "messages": messages, "temperature": 0, "max_tokens": max_tokens, "stream": True,
            "stream_options": {"include_usage": True}, **extra}
    req = urllib.request.Request(url, json.dumps(body).encode(), {"Content-Type": "application/json"})
    t0 = time.perf_counter()
    first = last = None
    usage, timings, text = {}, {}, []
    with urllib.request.urlopen(req, timeout=1800) as r:
        for raw in r:
            line = raw.decode().strip()
            if not line.startswith("data:"):
                continue
            payload = line[5:].strip()
            if not payload or payload == "[DONE]":
                continue
            d = json.loads(payload)
            if d.get("usage"):
                usage = d["usage"]
            if d.get("timings"):
                timings = d["timings"]
            for ch in d.get("choices", []):
                delta = ch.get("delta", {})
                piece = (delta.get("content") or "") + (delta.get("reasoning_content") or "")
                if piece:
                    now = time.perf_counter()
                    first = first or now
                    last = now
                    text.append(piece)
    end = time.perf_counter()
    n_out = usage.get("completion_tokens", 0)
    return {"prompt_tokens": usage.get("prompt_tokens"), "completion_tokens": n_out,
            "cached": (usage.get("prompt_tokens_details") or {}).get("cached_tokens"),
            "ttft_s": (first or end) - t0, "wall_s": end - t0,
            "decode_tok_s": (n_out - 1) / (last - first) if first and last and last > first and n_out > 1 else None,
            "server_timings": timings, "usage": usage, "text": "".join(text)[:400]}


def prefill_prompt(i, target_tokens):
    body = SOURCE * (target_tokens * 4 // len(SOURCE) + 2)
    return f"bench {os.urandom(8).hex()} {i}\n" + body[: int(target_tokens * 3.6)]


def main(url, model, label, out, extra_json):
    extra = json.loads(extra_json)
    rows = []

    def run(group, messages, max_tokens, keep=True):
        r = stream(url, model, messages, max_tokens, extra)
        r["group"] = group
        if keep:
            rows.append(r)
        pt = r["prompt_tokens"] or 0
        print(f"{label:8} {group:12} prompt {pt:6} ttft {r['ttft_s']:6.2f}s prefill {pt / r['ttft_s']:7.1f} tok/s "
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
    json.dump({"label": label, "url": url, "model": model, "extra": extra, "rows": rows}, open(out, "w"), indent=1)

    def med(group, key):
        v = sorted(r[key] if key != "prefill" else r["prompt_tokens"] / r["ttft_s"] for r in rows if r["group"] == group)
        return v[len(v) // 2]
    print(f"== {label}: prefill 1K {med('prefill 1K', 'prefill'):.0f}, 8K {med('prefill 8K', 'prefill'):.0f} tok/s; "
          f"decode code {med('code', 'decode_tok_s'):.1f}, prose {med('prose', 'decode_tok_s'):.1f} tok/s (medians of 3)")


if __name__ == "__main__":
    main(*sys.argv[1:6])
