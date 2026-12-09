"""Draws results/<mac>/chart.svg from that folder's chart.json and result files: python3 chart.py results/<mac>"""
import glob
import json
import os
import sys
from xml.sax.saxutils import escape

from summarize import median

W, PAD, NAME_W, ROW_H, BAR_H = 1200, 48, 330, 60, 26
PANELS = [
    ("Decode, code answers", "tok/s", lambda rows: med(rows, "code", decode), "{:.1f}"),
    ("Decode, prose answers", "tok/s", lambda rows: med(rows, "prose", decode), "{:.1f}"),
    ("Prefill, ~5,880-token prompt", "tok/s", lambda rows: med(rows, "prefill 8K", prefill), "{:.0f}"),
]
STYLE = """
.bg{fill:#ffffff}.rule{stroke:#e5e5e5;stroke-width:2}.t1{fill:#191919}.t2{fill:#666666}
.bar{fill:#d9d9d9}.lead{fill:#257de0}
text{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif}
.num{font-variant-numeric:tabular-nums}
@media (prefers-color-scheme:dark){.bg{fill:#191919}.rule{stroke:#333333}.t1{fill:#efefef}
.t2{fill:#9c9c9c}.bar{fill:#3d3d3d}.lead{fill:#338ced}}
"""


def decode(r):
    return r["decode_tok_s"]


def prefill(r):
    return r["prompt_tokens"] / r["ttft_s"]


def med(rows, group, f):
    return median(f(r) for r in rows if r["group"] == group)


def bar(x, y, w, h, cls):
    r = min(4, w)
    return (f'<path class="{cls}" d="M{x},{y}h{w - r:.1f}a{r},{r} 0 0 1 {r},{r}v{h - 2 * r}'
            f'a{r},{r} 0 0 1 -{r},{r}h-{w - r:.1f}z"/>')


def text(x, y, s, cls, size, anchor="start", weight=400):
    return (f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}">{escape(s)}</text>')


def main(folder):
    spec = json.load(open(os.path.join(folder, "chart.json")))
    rows = []
    for row in spec["rows"]:
        data = json.load(open(os.path.join(folder, row["file"])))["rows"]
        rows.append({**row, "values": [p[2](data) for p in PANELS]})
    rows.sort(key=lambda r: -r["values"][0])
    lead = rows[0]["engine"]

    out = []
    y = PAD + 36
    out.append(text(PAD, y, spec["title"], "t1", 36, weight=600))
    out.append(text(PAD, y + 40, spec["subtitle"], "t2", 24))
    if spec.get("date"):
        out.append(text(W - PAD, y, spec["date"], "t1", 24, "end"))
    y += 80
    out.append(f'<line class="rule" x1="0" x2="{W}" y1="{y}" y2="{y}"/>')
    y += 92
    hero = PANELS[0][3].format(rows[0]["values"][0])
    out.append(f'<text x="{PAD}" y="{y}" class="t1 num" font-size="80" font-weight="500">{hero}'
               f'<tspan font-size="36" dx="14">tok/s</tspan></text>')
    out.append(text(PAD, y + 40, f"{lead}, {PANELS[0][0].lower()}", "t2", 24))
    out.append(text(W - PAD, y + 40, "higher is better ↑", "t2", 22, "end"))
    y += 104

    panel_w = (W - 2 * PAD - NAME_W) / len(PANELS)
    for i, (title, unit, _, _) in enumerate(PANELS):
        out.append(text(PAD + NAME_W + i * panel_w, y, title, "t2", 19))
    y += 24
    for row in rows:
        mid = y + ROW_H / 2
        cls = "lead" if row["engine"] == lead else "bar"
        out.append(text(PAD, mid - 2, row["engine"], "t1", 26, weight=600 if cls == "lead" else 400))
        out.append(text(PAD, mid + 22, row["detail"], "t2", 16))
        for i, (_, _, _, fmt) in enumerate(PANELS):
            top = max(r["values"][i] for r in rows)
            x0 = PAD + NAME_W + i * panel_w
            w = (panel_w - 92) * row["values"][i] / top
            out.append(bar(x0, mid - BAR_H / 2, w, BAR_H, cls))
            out.append(text(x0 + w + 10, mid + 9, fmt.format(row["values"][i]), "t1 num", 24))
        y += ROW_H
    y += 28
    out.append(f'<line class="rule" x1="0" x2="{W}" y1="{y}" y2="{y}"/>')
    out.append(text(PAD, y + 40, spec["versions"], "t2", 18))
    out.append(text(PAD, y + 70, spec["note"], "t2", 18))
    h = y + 100

    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h:.0f}" viewBox="0 0 {W} {h:.0f}" '
           f'role="img" aria-label="{escape(spec["title"])} on {escape(spec["subtitle"])}: decode and prefill speed by engine">'
           f'<style>{STYLE}</style><rect class="bg" width="{W}" height="{h:.0f}"/>' + "".join(out) + "</svg>\n")
    open(os.path.join(folder, "chart.svg"), "w").write(svg)
    print(os.path.join(folder, "chart.svg"))


if __name__ == "__main__":
    for folder in sys.argv[1:] or sorted(os.path.dirname(p) for p in glob.glob("results/*/chart.json")):
        main(folder)
