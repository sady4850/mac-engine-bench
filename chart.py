"""Draws results/<mac>/chart.svg from that folder's chart.json and result files: python3 chart.py results/<mac>"""
import glob
import json
import os
import sys
from xml.sax.saxutils import escape

from summarize import load, median, prefill
from chart_versions import latest_rows
from theme import css

W, PAD, NAME_W, ROW_H, BAR_H = 1200, 48, 330, 60, 26
PANELS = [
    ("Decode, code answers", "tok/s", lambda rows: med(rows, "code", decode), "{:.1f}"),
    ("Decode, prose answers", "tok/s", lambda rows: med(rows, "prose", decode), "{:.1f}"),
    ("Prefill, ~5,880-token prompt", "tok/s", lambda rows: med(rows, "prefill 8K", prefill), "{:.0f}"),
]


def decode(r):
    return r["decode_tok_s"]


def med(rows, group, f):
    return median(f(r) for r in rows if r["group"] == group)


def bar(x, y, w, h, cls):
    r = min(4, w)
    return (f'<path class="{cls}" d="M{x},{y}h{w - r:.1f}a{r},{r} 0 0 1 {r},{r}v{h - 2 * r}'
            f'a{r},{r} 0 0 1 -{r},{r}h-{w - r:.1f}z"/>')


def text(x, y, s, cls, size, anchor="start", weight=400):
    return (f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}">{escape(s)}</text>')


def wrap(s, width):
    lines, cur = [], ""
    for w in s.split():
        if cur and len(cur) + len(w) >= width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    return lines + [cur]


def main(folder):
    spec = json.load(open(os.path.join(folder, "chart.json")))
    rows = []
    for row in latest_rows(spec["rows"]):
        data = load(folder, row)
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
    tops = [max(r["values"][i] for r in rows) for i in range(len(PANELS))]
    for row in rows:
        mid = y + ROW_H / 2
        out.append(text(PAD, mid - 2, row["engine"], "t1", 26, weight=600 if row is rows[0] else 400))
        out.append(text(PAD, mid + 22, row["detail"], "t2", 16))
        for i, (_, _, _, fmt) in enumerate(PANELS):
            top = tops[i]
            x0 = PAD + NAME_W + i * panel_w
            w = (panel_w - 92) * row["values"][i] / top
            # the lead colour marks the fastest setup of each column, not every column of the fastest engine
            out.append(bar(x0, mid - BAR_H / 2, w, BAR_H, "lead" if row["values"][i] == top else "bar"))
            out.append(text(x0 + w + 10, mid + 9, fmt.format(row["values"][i]), "t1 num", 24))
        y += ROW_H
    y += 28
    out.append(f'<line class="rule" x1="0" x2="{W}" y1="{y}" y2="{y}"/>')
    y += 40
    for line in [spec["versions"]] + wrap(spec["note"], 120):
        out.append(text(PAD, y, line, "t2", 18))
        y += 30
    h = y

    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h:.0f}" viewBox="0 0 {W} {h:.0f}" '
           f'role="img" aria-label="{escape(spec["title"])} on {escape(spec["subtitle"])}: decode and prefill speed by engine">'
           f'<style>{css()}</style><rect class="bg" width="{W}" height="{h:.0f}"/>' + "".join(out) + "</svg>\n")
    open(os.path.join(folder, "chart.svg"), "w").write(svg)
    print(os.path.join(folder, "chart.svg"))


if __name__ == "__main__":
    for folder in sys.argv[1:] or sorted(os.path.dirname(p) for p in glob.glob("results/*/chart.json")):
        main(folder)
