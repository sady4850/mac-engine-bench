"""Medians from a Mac's results folder, the numbers in its README.md: python3 summarize.py results/<mac>"""
import glob
import json
import os
import statistics
import sys


def median(values):
    values = [v for v in values if v]
    return statistics.median(values) if values else None


def load(folder, row):
    """Requests behind one chart.json row: "file", or "files" for several runs pooled"""
    return [r for f in row.get("files") or [row["file"]] for r in json.load(open(os.path.join(folder, f)))["rows"]]


def main(folder):
    print(f"{'file':38} {'prefill 1K':>10} {'prefill 8K':>10} {'code':>7} {'prose':>7}")
    for path in sorted(glob.glob(os.path.join(folder, "*.json"))):
        if os.path.basename(path) == "chart.json":
            continue
        rows = json.load(open(path))["rows"]
        name = os.path.basename(path)
        if any("rep" in r for r in rows):
            for r in rows:
                prefill = "cached" if (r.get("cached") or 0) >= 1000 else f"{r['prompt_tokens'] / r['ttft_s']:.0f}"
                print(f"{name:38} rep {r['rep']} {r['group']:5} prompt {r['prompt_tokens']} "
                      f"prefill {prefill:>6} decode {r['decode_tok_s']:6.1f}")
            continue
        group = lambda g: [r for r in rows if r["group"] == g]
        prefill = lambda g: median(r["prompt_tokens"] / r["ttft_s"] for r in group(g))
        decode = lambda g: median(r["decode_tok_s"] for r in group(g))
        print(f"{name:38} {prefill('prefill 1K'):10.0f} {prefill('prefill 8K'):10.0f} {decode('code'):7.1f} {decode('prose'):7.1f}")


if __name__ == "__main__":
    for folder in sys.argv[1:] or sorted(glob.glob("results/*/")):
        print(f"== {folder}")
        main(folder)
