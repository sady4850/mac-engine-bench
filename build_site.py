"""Writes docs/data.js, the numbers behind docs/index.html, from every results/<mac>/chart.json: python3 build_site.py"""
import glob
import json
import os

from measurement_dates import measurement_label
from summarize import load, long as summary_long, short as summary_short


def rounded(value, digits):
    return None if value is None else round(value, digits)


def short(rows):
    s = summary_short(rows)
    return {"code": rounded(s["code"], 1), "prose": rounded(s["prose"], 1),
            "prefill1k": rounded(s["prefill1k"], 0), "prefill8k": rounded(s["prefill8k"], 0)}


def long(folder, row):
    """The same setup after a ~29K-token document (<file>_29k.json), if it was run; prefill from the first question
    of each repetition (summarize.cold)"""
    files = [f.replace(".json", "_29k.json") for f in row.get("files") or [row["file"]]]
    files = [f for f in files if os.path.exists(os.path.join(folder, f))]
    if not files:
        return None
    s = summary_long(load(folder, {"files": files}))
    return {"code": rounded(s["code"], 1), "prose": rounded(s["prose"], 1), "prefill29k": rounded(s["prefill29k"], 0)}


def main():
    macs = []
    for path in sorted(glob.glob("results/*/chart.json")):
        folder = os.path.dirname(path)
        spec = json.load(open(path))
        macs.append({"id": os.path.basename(folder), "name": spec["subtitle"].removeprefix("Apple "), "model": spec["title"],
                     "date": measurement_label(folder, spec, spec["rows"]), "versions": spec["versions"], "note": spec["note"],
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
