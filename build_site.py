"""Writes docs/data.js, the numbers behind docs/index.html, from every results/<mac>/chart.json: python3 build_site.py"""
import glob
import json
import os

from summarize import load, median


def rounded(value, digits):
    return None if value is None else round(value, digits)


def short(rows):
    group = lambda g: [r for r in rows if r["group"] == g]
    prefill = lambda g: rounded(median(r["prompt_tokens"] / r["ttft_s"] for r in group(g)), 0)
    decode = lambda g: rounded(median(r["decode_tok_s"] for r in group(g)), 1)
    return {"code": decode("code"), "prose": decode("prose"),
            "prefill1k": prefill("prefill 1K"), "prefill8k": prefill("prefill 8K")}


def long(folder, row):
    """The same setup after a ~29K-token document (<file>_29k.json), if it was run; prefill from uncached requests"""
    files = [f.replace(".json", "_29k.json") for f in row.get("files") or [row["file"]]]
    files = [f for f in files if os.path.exists(os.path.join(folder, f))]
    if not files:
        return None
    rows = load(folder, {"files": files})
    decode = lambda g: rounded(median(r["decode_tok_s"] for r in rows if r["group"] == g), 1)
    cold = [r["prompt_tokens"] / r["ttft_s"] for r in rows if (r.get("cached") or 0) < 1000]
    return {"code": decode("code"), "prose": decode("prose"), "prefill29k": rounded(median(cold), 0)}


def main():
    macs = []
    for path in sorted(glob.glob("results/*/chart.json")):
        folder = os.path.dirname(path)
        spec = json.load(open(path))
        macs.append({"id": os.path.basename(folder), "name": spec["subtitle"].removeprefix("Apple "), "model": spec["title"],
                     "date": spec.get("date", ""), "versions": spec["versions"], "note": spec["note"],
                     "long_note": spec.get("long_note", ""),
                     "rows": [{"engine": r["engine"], "detail": r["detail"], "draft": r["draft"],
                               "weights_repo": r.get("weights_repo"), "draft_repo": r.get("draft_repo"),
                               "short": short(load(folder, r)), "long": long(folder, r)} for r in spec["rows"]]})
    # the Mac with the most setups comes first and opens by default
    macs.sort(key=lambda m: -len(m["rows"]))
    with open("docs/data.js", "w") as f:
        f.write("// written by build_site.py\nconst DATA = " + json.dumps(macs, indent=1, ensure_ascii=False) + ";\n")
    print("docs/data.js:", ", ".join(f'{m["name"]} ({len(m["rows"])} setups)' for m in macs))


if __name__ == "__main__":
    main()
