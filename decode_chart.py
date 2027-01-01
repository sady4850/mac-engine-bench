"""Draws results/<mac>/same_file.svg and passes.svg from the "decode" part of that folder's chart.json:
python3 decode_chart.py results/<mac>"""
import glob
import json
import os
import sys
from xml.sax.saxutils import escape

from measurement_dates import measurement_label
from summarize import load as load_rows, median
from theme import css

W, PAD = 1200, 56
DRAFTS = [("block", "draft model (DFlash2, uzu's speculator)"), ("mtp", "MTP head"), ("none", "no draft")]


def text(x, y, s, cls, size, anchor="start", weight=400):
    return (f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}">{escape(s)}</text>')


def bar(x, y, w, h, cls):
    r = min(4, w)
    return (f'<path class="{cls}" d="M{x},{y}h{w - r:.1f}a{r},{r} 0 0 1 {r},{r}v{h - 2 * r}'
            f'a{r},{r} 0 0 1 -{r},{r}h-{w - r:.1f}z"/>')


def wrap(s, width):
    lines, cur = [], ""
    for w in s.split():
        if cur and len(cur) + len(w) >= width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    return lines + [cur]


def passes(r):
    u, t = r.get("usage") or {}, r.get("server_timings") or {}
    n = u.get("completion_tokens") or t.get("predicted_n")
    if u.get("spec_verify_ct"):
        return u["spec_verify_ct"], n
    cycles = ((u.get("kapitsa") or {}).get("kflash") or {}).get("cycles")
    if cycles:
        return cycles, n
    if t.get("draft_n_accepted") is not None:
        return n - t["draft_n_accepted"], n
    return None, n


def load(folder, point):
    rows = [r for r in load_rows(folder, point) if r["group"] == "code"]
    decode = median(r["decode_tok_s"] for r in rows)
    if point["draft"] == "none":
        per_pass = 1.0
    elif "passes_per_s" in point:
        per_pass = decode / point["passes_per_s"]
    else:
        per_pass = median(n / p for p, n in map(passes, rows) if p)
    if "passes_per_s" not in point and point["draft"] != "none":
        # passes per second of each request, then the median, rather than one median divided by another
        rates = [r["decode_tok_s"] * p / n for r in rows for p, n in [passes(r)] if p]
        return {**point, "decode": decode, "per_pass": per_pass, "rate": median(rates)}
    return {**point, "decode": decode, "per_pass": per_pass, "rate": decode / per_pass}


def header(title, subtitle, date_label):
    out = [text(PAD, PAD + 40, title, "t1", 40, weight=600), text(PAD, PAD + 86, subtitle, "t2", 28)]
    if date_label:
        out.append(text(W - PAD, PAD + 86, date_label, "t2", 24, "end"))
    y = PAD + 126
    out.append(f'<line class="rule" x1="0" x2="{W}" y1="{y}" y2="{y}"/>')
    return out, y


def footer(out, y, notes):
    out.append(f'<line class="rule" x1="0" x2="{W}" y1="{y}" y2="{y}"/>')
    y += 40
    for note in notes:
        for line in wrap(note, 112):
            out.append(text(PAD, y, line, "t2", 19))
            y += 28
    return y + 8


def save(folder, name, out, h, label):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h:.0f}" viewBox="0 0 {W} {h:.0f}" '
           f'role="img" aria-label="{escape(label)}">'
           f'<style>{css()}</style><rect class="bg" width="{W}" height="{h:.0f}"/>' + "".join(out) + "</svg>\n")
    path = os.path.join(folder, name)
    open(path, "w").write(svg)
    print(path, f"{W}x{h:.0f}")


def same_file(folder, spec):
    sf = spec["decode"]["same_file"]
    rows = [load(folder, r) for r in sf["rows"]]
    out, y = header(sf["title"], sf["subtitle"], measurement_label(folder, spec, sf["rows"]))
    top = max(r["decode"] for r in rows)
    x0, bar_w, bar_h, row_h = PAD, W - 2 * PAD - 260, 60, 190
    y += 50
    mids = []
    for i, r in enumerate(rows):
        lead = i == len(rows) - 1
        out.append(text(x0, y + 30, r["label"], "t1", 30, weight=600 if lead else 400))
        by = y + 48
        w = bar_w * r["decode"] / top
        out.append(bar(x0, by, w, bar_h, "block" if lead else "bar"))
        out.append(text(x0 + w + 16, by + 45, f'{r["decode"]:.1f}', "t1 num", 46, weight=600 if lead else 400))
        out.append(text(x0, by + bar_h + 38,
                        f'{r["per_pass"]:.1f} tokens per pass × {r["rate"]:.1f} passes per second', "t2 num", 26))
        mids.append(by + bar_h / 2)
        y += row_h
    bx = W - PAD
    out.append(f'<path class="tick" d="M{bx - 16},{mids[0]}h16V{mids[-1]}h-16"/>')
    out.append(text(bx - 28, (mids[0] + mids[-1]) / 2 + 16, f'{rows[-1]["decode"] / rows[0]["decode"]:.2f}×',
                    "t1 num", 48, "end", 600))
    engines = {r["label"].split(",")[0] for r in rows}
    versions = " · ".join(v for v in spec["versions"].split(" · ") if v.split(" ")[0] in engines)
    h = footer(out, y + 6, sf["notes"] + [spec["note"], versions])
    save(folder, "same_file.svg", out, h, f'{sf["title"]}: {sf["subtitle"]}')


def mechanism(folder, spec):
    pm = spec["decode"]["passes"]
    pts = [load(folder, p) for p in pm["points"]]
    out, y = header(pm["title"], pm["subtitle"], measurement_label(folder, spec, pm["points"]))
    y += 52
    for line in pm["how_to_read"]:
        out.append(text(PAD, y, line, "t1", 26))
        y += 36
    y += 18
    lx = PAD
    for cls, name in DRAFTS:
        out.append(f'<circle class="{cls}" cx="{lx + 11}" cy="{y - 9}" r="11"/>')
        out.append(text(lx + 30, y, name, "t2", 24))
        lx += 60 + len(name) * 12.5

    x_max, y_max = 33, 7
    px0, px1 = PAD + 70, W - PAD - 20
    py0, py1 = y + 80, y + 80 + 500
    sx = lambda v: px0 + (px1 - px0) * v / x_max
    sy = lambda v: py1 - (py1 - py0) * v / y_max
    for v in range(0, y_max + 1):
        out.append(f'<line class="grid" x1="{px0}" x2="{px1}" y1="{sy(v):.1f}" y2="{sy(v):.1f}"/>')
        out.append(text(px0 - 14, sy(v) + 8, str(v), "t2 num", 22, "end"))
    for v in range(0, x_max + 1, 5):
        out.append(text(sx(v), py1 + 34, str(v), "t2 num", 22, "middle"))
    out.append(text(px1, py1 + 70, "verify passes per second →", "t2", 24, "end"))
    out.append(text(px0 - 50, py0 - 22, "↑ tokens per pass", "t2", 24))

    for tok in (30, 60, 90):
        xs = [tok / y_max + i * (x_max - tok / y_max) / 80 for i in range(81)]
        d = "M" + "L".join(f"{sx(x):.1f},{sy(tok / x):.1f}" for x in xs)
        out.append(f'<path class="iso" d="{d}"/>')
        out.append(text(sx(tok / y_max) + 8, sy(y_max) + 28, f"{tok} tok/s", "t2 num", 22))

    for p in sorted(pts, key=lambda p: p["draft"] == "block"):
        out.append(f'<circle class="{p["draft"]} ring" cx="{sx(p["rate"]):.1f}" cy="{sy(p["per_pass"]):.1f}" r="11"/>')
    for p in pts:
        if p.get("cluster"):
            continue
        cx, cy = sx(p["rate"]), sy(p["per_pass"])
        label, val = p["label"], f'{p["decode"]:.1f}'
        if p["pos"] == "right":
            out.append(text(cx + 24, cy - 2, label, "t1", 26))
            out.append(text(cx + 24, cy + 28, val, "t1 num", 26, weight=600))
        elif p["pos"] == "left":
            out.append(text(cx - 24, cy - 2, label, "t1", 26, "end"))
            out.append(text(cx - 24, cy + 28, val, "t1 num", 26, "end", 600))
        elif p["pos"] == "below":
            out.append(text(cx, cy + 44, label, "t1", 26, "middle"))
            out.append(text(cx, cy + 74, val, "t1 num", 26, "middle", 600))
        else:
            out.append(text(cx + 14, cy - 56, label, "t1", 26, "end"))
            out.append(text(cx + 14, cy - 26, val, "t1 num", 26, "end", 600))
    # setups too close to label one by one share a label: "cluster" names the group in "clusters"
    for key, group in pm["clusters"].items():
        cl = [p for p in pts if p.get("cluster") == key]
        lo, hi = min(p["decode"] for p in cl), max(p["decode"] for p in cl)
        if group.get("pos") == "left":
            cx, cy, anchor = min(sx(p["rate"]) for p in cl) - 24, sy(sum(p["per_pass"] for p in cl) / len(cl)) - 2, "end"
        else:
            cx, cy, anchor = sum(sx(p["rate"]) for p in cl) / len(cl), sy(min(p["per_pass"] for p in cl)) + 50, "middle"
        out.append(text(cx, cy, group["label"], "t1", 26, anchor))
        out.append(text(cx, cy + 30, f"{lo:.1f}-{hi:.1f}", "t1 num", 26, anchor, 600))

    h = footer(out, py1 + 96, pm["notes"] + [spec["note"], spec["versions"]])
    save(folder, "passes.svg", out, h, f'{pm["title"]}: {pm["subtitle"]}')
    for p in pts:
        print(f'  {p["label"]:28} {p["rate"]:5.1f} passes/s  {p["per_pass"]:4.2f} tok/pass  {p["decode"]:5.1f} tok/s')


def main(folder):
    spec = json.load(open(os.path.join(folder, "chart.json")))
    same_file(folder, spec)
    mechanism(folder, spec)


if __name__ == "__main__":
    for folder in sys.argv[1:] or sorted(os.path.dirname(p) for p in glob.glob("results/*/chart.json")):
        if "decode" in json.load(open(os.path.join(folder, "chart.json"))):
            main(folder)
