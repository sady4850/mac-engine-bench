"""Draws results/<mac>/card.svg, one metric for each engine, from the "card" part of chart.json:
python3 card.py results/<mac> [theme]"""
import glob
import json
import os
import sys
from xml.sax.saxutils import escape

from measurement_dates import measurement_label
from summarize import load, median
from chart_versions import latest_for, version_folder
from theme import css

W, PAD = 1200, 64


def text(x, y, s, cls, size, anchor="start", weight=400):
    return (f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}">{escape(s)}</text>')


def bar(x, y, w, h, cls, r=8):
    r = min(r, w / 2, h / 2)
    return (f'<rect class="{cls}" x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" rx="{r}"/>')


def wrap(s, width):
    lines, cur = [], ""
    for w in s.split():
        if cur and len(cur) + len(w) >= width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    return lines + [cur]


def main(folder, theme=None, out_name="card.svg"):
    spec = json.load(open(os.path.join(folder, "chart.json")))
    card = spec["card"]
    rows = []
    sources = []
    for r in card["rows"]:
        latest = latest_for(r, spec["rows"])
        if latest:
            old = version_folder(r).rsplit("-", 1)[-1]
            new = version_folder(latest).rsplit("-", 1)[-1]
            r = {**r, "weights": r["weights"].replace(old, new, 1)}
        sources.append(latest or r)
        data = load(folder, latest or r)  # "file", or "files" for runs pooled
        rows.append({**r, "value": median(x["decode_tok_s"] for x in data if x["group"] == "code")})
    rows.sort(key=lambda r: -r["value"])
    top = rows[0]["value"]

    out = [text(PAD, PAD + 44, spec["title"], "t1", 44, weight=600),
           text(PAD, PAD + 92, spec["subtitle"], "t2", 28),
           text(W - PAD, PAD + 44, "mac-engine-bench", "accent", 30, "end", 700)]
    y = PAD + 136
    out.append(f'<line class="rule" x1="0" x2="{W}" y1="{y}" y2="{y}"/>')
    y += 150
    out.append(f'<text x="{PAD}" y="{y}" class="t1 num" font-size="112" font-weight="600">{top:.1f}'
               f'<tspan font-size="44" font-weight="400" dx="16">tok/s</tspan></text>')
    y += 62
    out.append(text(PAD, y, card["metric"], "t1", 30, weight=500))
    out.append(text(W - PAD, y, "higher is better ↑", "t2", 28, "end"))
    y += 70

    name_w, val_w, bar_h, row_h = 250, 170, 58, 96
    x0 = PAD + name_w
    bar_w = W - PAD - val_w - x0
    for i, r in enumerate(rows):
        lead = i == 0
        mid = y + row_h / 2
        out.append(text(PAD, mid + 2, r["engine"], "t1" if lead else "t1", 34, weight=600 if lead else 400))
        out.append(text(PAD, mid + 30, r["weights"], "t2", 18))
        w = bar_w * r["value"] / top
        out.append(bar(x0, mid - bar_h / 2, w, bar_h, "lead" if lead else "bar"))
        out.append(text(x0 + w - 18, mid + 9, r["draft"], "onlead" if lead else "t2", 24, "end", 500 if lead else 400))
        out.append(f'<text x="{x0 + w + 18:.1f}" y="{mid + 12:.1f}" class="t1 num" font-size="36" '
                   f'font-weight="{600 if lead else 400}">{r["value"]:.1f}'
                   f'<tspan class="t2" font-size="22" dx="8">t/s</tspan></text>')
        y += row_h
    y += 34
    out.append(f'<line class="rule" x1="0" x2="{W}" y1="{y}" y2="{y}"/>')
    y += 44
    for note in [spec["versions"]] + card["notes"]:
        for line in wrap(note, 108):
            out.append(text(PAD, y, line, "t2", 19))
            y += 28
    if label := measurement_label(folder, spec, sources):
        out.append(text(PAD, y + 6, label, "t2", 19))
    h = y + 40

    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h:.0f}" viewBox="0 0 {W} {h:.0f}" '
           f'role="img" aria-label="{escape(spec["title"])} on {escape(spec["subtitle"])}: {escape(card["metric"])} by engine">'
           f'<style>{css(theme)}</style><rect class="bg" width="{W}" height="{h:.0f}"/>' + "".join(out) + "</svg>\n")
    path = os.path.join(folder, out_name)
    open(path, "w").write(svg)
    print(path, f"{W}x{h:.0f}")


if __name__ == "__main__":
    folders = [a for a in sys.argv[1:] if os.path.isdir(a)] or sorted(
        os.path.dirname(p) for p in glob.glob("results/*/chart.json"))
    theme = next((a for a in sys.argv[1:] if not os.path.isdir(a)), None)
    for folder in folders:
        if "card" in json.load(open(os.path.join(folder, "chart.json"))):
            main(folder, theme)
