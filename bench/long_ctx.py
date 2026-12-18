"""Decode after a ~29K-token document: cold prefill + code answer, then the same document + prose answer (prefix reused).
A short warm-up request goes first and is not kept. Set BENCH_ENGINE and BENCH_SERVER_CMD as for bench_engine.py.

  long_ctx.py URL MODEL LABEL OUT.json EXTRA_JSON [CHARS]
"""
import hashlib
import json
import os
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bench_engine as b  # noqa: E402

WIKI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "wiki.test.raw")
WIKI_URL = "https://huggingface.co/datasets/sady4850/quant-references/resolve/main/qwen3.8-27b/quants-md/texts/wiki.test.raw"
WIKI_SHA256 = "173c87a53759e0201f33e0ccf978e510c2042d7f2cb78229d9a50d79b9e7dd08"


def document():
    if not os.path.exists(WIKI):
        urllib.request.urlretrieve(WIKI_URL, WIKI + ".part")
        os.replace(WIKI + ".part", WIKI)
    data = open(WIKI, "rb").read()
    if hashlib.sha256(data).hexdigest() != WIKI_SHA256:
        sys.exit(f"{WIKI}: sha256 mismatch, delete it and run again")
    return data.decode()


def main(url, model, label, out, extra_json, chars="120000"):
    extra = json.loads(extra_json)
    doc = document()[: int(chars)]
    result = {"label": label, "url": url, "model": model, "extra": extra,
              "meta": b.manifest(url, model, extra), "rows": []}

    def save():  # after every request, so a failure later keeps what was measured
        with open(out + ".part", "w") as f:
            json.dump(result, f, indent=1)
        os.replace(out + ".part", out)

    # a short request first, so an engine that loads the model on its first request does not count that as prefill
    w = b.stream(url, model, [{"role": "user", "content": f"warm-up {os.urandom(6).hex()}: say OK"}], 8, extra)
    print(f"{label:6} warm-up ttft {w['ttft_s']:.1f}s" + (f" load {w['load_s']:.1f}s" if w["load_s"] else ""), flush=True)
    for rep in range(2):
        head = f"Document {rep} {os.urandom(6).hex()}:\n{doc}\n\n"
        for group, q in (("code", b.CODE), ("prose", b.PROSE)):
            r = b.stream(url, model, [{"role": "user", "content": head + q}], 256, extra)
            r.update(group=group, rep=rep)
            b.check(r, 256, label)
            result["rows"].append(r)
            save()
            u = r.get("usage") or {}
            print(f"{label:6} rep {rep} {group:5} prompt {r['prompt_tokens']} cached {r['cached']} ttft {r['ttft_s']:.1f}s "
                  f"decode {r['decode_tok_s'] or 0:.1f} tok/s out {r['completion_tokens']} spec {u.get('spec_verify_ct')}", flush=True)
    save()


if __name__ == "__main__":
    main(*sys.argv[1:])
