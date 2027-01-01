"""Draws results/<mac>/chart.svg from that folder's chart.json and result files: python3 chart.py results/<mac>"""
import glob
import json
import os
import sys
from xml.sax.saxutils import escape

from measurement_dates import measurement_label
from summarize import load, short
from chart_versions import files, version, version_folder
from theme import css

W, PAD, NAME_W, ROW_H, BAR_H = 1200, 48, 244, 78, 23
PANELS = [
    ("Decode, code answers", "code", "{:.1f}"),
    ("Decode, prose answers", "prose", "{:.1f}"),
    ("Prefill, ~5,880-token prompt", "prefill8k", "{:.0f}"),
]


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


def best_rows(folder, setups):
    """Compare setup medians only within the newest published build of each engine."""
    groups = {}
    for setup in setups:
        groups.setdefault(setup["engine"], []).append(setup)

    rows = []
    for engine, candidates in groups.items():
        latest = max(filter(None, map(version, candidates)), default=None)
        scores = [(short(load(folder, r)), r) for r in candidates if version(r) == latest]
        values, settings, sources = [], [], []
        for _, metric, _ in PANELS:
            stats, winner = max(scores, key=lambda pair: pair[0][metric])
            values.append(stats[metric])
            sources.extend(files(winner))
            settings.append(winner.get("setting", winner["draft"]))
        directory = version_folder(scores[0][1])
        rows.append({"engine": engine, "detail": directory.rsplit("-", 1)[-1] if latest else "",
                     "values": values, "settings": settings, "files": sources})
    return sorted(rows, key=lambda r: -r["values"][0])


def main(folder):
    spec = json.load(open(os.path.join(folder, "chart.json")))
    rows = best_rows(folder, spec["rows"])
    lead = rows[0]["engine"]

    out = []
    y = PAD + 36
    out.append(text(PAD, y, spec["title"], "t1", 36, weight=600))
    out.append(text(PAD, y + 40, spec["subtitle"], "t2", 24))
    if label := measurement_label(folder, spec, rows):
        out.append(text(W - PAD, y, label, "t1", 24, "end"))
    y += 80
    out.append(f'<line class="rule" x1="0" x2="{W}" y1="{y}" y2="{y}"/>')
    y += 92
    hero = PANELS[0][2].format(rows[0]["values"][0])
    out.append(f'<text x="{PAD}" y="{y}" class="t1 num" font-size="80" font-weight="500">{hero}'
               f'<tspan font-size="36" dx="14">tok/s</tspan></text>')
    out.append(text(PAD, y + 40, f"{lead}, {PANELS[0][0].lower()}", "t2", 24))
    out.append(text(W - PAD, y + 40, "higher is better ↑", "t2", 22, "end"))
    y += 104

    panel_w = (W - 2 * PAD - NAME_W) / len(PANELS)
    for i, (title, _, _) in enumerate(PANELS):
        out.append(text(PAD + NAME_W + i * panel_w, y, title, "t2", 19))
    y += 24
    tops = [max(r["values"][i] for r in rows) for i in range(len(PANELS))]
    for row in rows:
        mid = y + ROW_H / 2 - 8
        out.append(text(PAD, mid - 2, row["engine"], "t1", 26, weight=600 if row is rows[0] else 400))
        out.append(text(PAD, mid + 24, row["detail"], "t2", 19))
        for i, (_, _, fmt) in enumerate(PANELS):
            top = tops[i]
            x0 = PAD + NAME_W + i * panel_w
            w = (panel_w - 92) * row["values"][i] / top
            out.append(text(x0, mid + 35, row["settings"][i], "t2", 18))
            # the lead colour marks the fastest setup of each column, not every column of the fastest engine
            out.append(bar(x0, mid - BAR_H / 2, w, BAR_H, "lead" if row["values"][i] == top else "bar"))
            out.append(text(x0 + w + 10, mid + 9, fmt.format(row["values"][i]), "t1 num", 24))
        y += ROW_H
    y += 28
    out.append(f'<line class="rule" x1="0" x2="{W}" y1="{y}" y2="{y}"/>')
    y += 40
    method = ("Best median per metric for each engine’s latest measured version. Settings can vary by column. "
              "Teal marks the fastest engine in each column.")
    for line in wrap(method, 108) + wrap(spec.get("chart_note", spec["note"]), 108):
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
