"""Medians from a Mac's results folder, the numbers in its README.md: python3 summarize.py results/<mac>

Prints every JSON file in runs/<engine>-<version>/, then every chart.json row
(with "files", several runs pooled into one median)."""
import glob
import json
import os
import statistics
import sys


def median(values):
    values = [v for v in values if v is not None]
    return statistics.median(values) if values else None


def load(folder, row):
    """Requests behind one chart.json row: "file", or "files" for several runs pooled"""
    rows = []
    for name in row.get("files") or [row["file"]]:
        with open(os.path.join(folder, name)) as stream:
            rows.extend(json.load(stream)["rows"])
    return rows


def load_s(r):
    """Seconds the engine spent loading the model inside this request, if it says so (oMLX's model_load_duration)"""
    return r.get("load_s") or (r.get("usage") or {}).get("model_load_duration") or 0


def prefill(r):
    """Prompt tokens over the time to the first streamed token, without a model load the engine reported"""
    return r["prompt_tokens"] / (r["ttft_s"] - load_s(r))


def cold(rows):
    """Long-document requests whose prefill is cold: the first question of each repetition, after a new document.
    The second question (prose) is left out for every engine, cached or not, so all engines count the same requests."""
    return [r for r in rows if r["group"] == "code"]


def short(rows):
    group = lambda g: [r for r in rows if r["group"] == g]
    return {"prefill1k": median(map(prefill, group("prefill 1K"))), "prefill8k": median(map(prefill, group("prefill 8K"))),
            "code": median(r["decode_tok_s"] for r in group("code")), "prose": median(r["decode_tok_s"] for r in group("prose"))}


def long(rows):
    return {"prefill29k": median(map(prefill, cold(rows))),
            "code": median(r["decode_tok_s"] for r in rows if r["group"] == "code"),
            "prose": median(r["decode_tok_s"] for r in rows if r["group"] == "prose")}


def fmt(v, digits):
    return "-" if v is None else f"{v:.{digits}f}"


def main(folder):
    print(f"{'file':44} {'prefill 1K':>10} {'prefill 8K':>10} {'code':>7} {'prose':>7}")
    for path in sorted(glob.glob(os.path.join(folder, "runs", "*", "*.json"))):
        rows = json.load(open(path))["rows"]
        name = os.path.relpath(path, os.path.join(folder, "runs"))
        if any("rep" in r for r in rows):
            for r in rows:
                p = f"{prefill(r):.0f}" if r["group"] == "code" else f"cached {r.get('cached') or 0}"
                note = f" (load {load_s(r):.1f}s left out)" if load_s(r) else ""
                print(f"{name:44} rep {r['rep']} {r['group']:5} prompt {r['prompt_tokens']} "
                      f"prefill {p:>12} decode {fmt(r['decode_tok_s'], 1):>6}{note}")
            continue
        s = short(rows)
        print(f"{name:44} {fmt(s['prefill1k'], 0):>10} {fmt(s['prefill8k'], 0):>10} {fmt(s['code'], 1):>7} {fmt(s['prose'], 1):>7}")
    spec_path = os.path.join(folder, "chart.json")
    if not os.path.exists(spec_path):
        return
    print(f"\n{'chart.json row':44} {'prefill 1K':>10} {'prefill 8K':>10} {'code':>7} {'prose':>7}   29K: prefill code prose")
    for row in json.load(open(spec_path))["rows"]:
        s = short(load(folder, row))
        files = [f.replace(".json", "_29k.json") for f in row.get("files") or [row["file"]]]
        files = [f for f in files if os.path.exists(os.path.join(folder, f))]
        lc = long(load(folder, {"files": files})) if files else None
        tail = f"   {fmt(lc['prefill29k'], 0)} {fmt(lc['code'], 1)} {fmt(lc['prose'], 1)}" if lc else ""
        name = f"{row['engine']}, {row['detail']}"[:38]
        print(f"{name:44} {fmt(s['prefill1k'], 0):>10} {fmt(s['prefill8k'], 0):>10} {fmt(s['code'], 1):>7} {fmt(s['prose'], 1):>7}{tail}")


if __name__ == "__main__":
    for folder in sys.argv[1:] or sorted(glob.glob("results/*/")):
        print(f"== {folder}")
        main(folder)
