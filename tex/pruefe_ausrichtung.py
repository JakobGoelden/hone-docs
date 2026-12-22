#!/usr/bin/env python3
"""Alignment check for a built PDF (pdftotext -bbox-layout), word by word.

Every text line is split into a margin part (left of the text column) and a text part.
Reports
  NEAR    the text part starts 0.3-4 pt off a common left axis (almost aligned = misaligned)
  MARGIN  a margin label (number, tag) does not end on a common right axis
  RIGHT   text ends past the right text edge
  PAGE    text outside the page
Axes are x positions shared by many lines on several pages.
  OVERFULL LaTeX reports a box wider than its column (from the .log)
  GRAPHIC a graphic is not centred on the text column (needs lern-grafik's LGBOX lines in the .log)
Text inside graphics (LGBOX regions from the LaTeX log) is exempt from the axis check: it is centred by design.
Usage: pruefe_ausrichtung.py FILE.pdf [--log FILE.log] [--text-left PT] [--skip 1,2] [--quiet]
Exit code 1 if anything is reported.
"""
import collections
import re
import subprocess
import sys

pdf = sys.argv[1]
args = sys.argv[2:]
opt = lambda k, d=None: args[args.index(k) + 1] if k in args else d
skip = {int(x) for x in opt("--skip", "").split(",") if x}
quiet = "--quiet" in args

import os
logf = opt("--log", os.path.splitext(pdf)[0] + ".log")
boxes = collections.defaultdict(list)  # page -> (x0, top, x1, bottom) in pdftotext coordinates (pt from top)
graphics = []
if os.path.exists(logf):
    for m in re.finditer(r"LGBOX (\d+) (\d+) (\d+) ([\d.]+)pt ([\d.]+)pt ([\d.]+)pt", open(logf, errors="replace").read()):
        pg, x, y = int(m.group(1)), int(m.group(2)) / 65536 * 72 / 72.27, int(m.group(3)) / 65536 * 72 / 72.27
        w, h, d = (float(m.group(i)) * 72 / 72.27 for i in (4, 5, 6))
        graphics.append((pg, x, y, w, h, d))

luecken = collections.defaultdict(list)  # page -> x of fill-in frames (\\luecke)
if os.path.exists(logf):
    for m in re.finditer(r"LSLUECKE (\d+) (\d+) (\d+)", open(logf, errors="replace").read()):
        luecken[int(m.group(1))].append((int(m.group(2)) / 65536 * 72 / 72.27, int(m.group(3)) / 65536 * 72 / 72.27))

xml = subprocess.run(["pdftotext", "-bbox-layout", pdf, "-"], capture_output=True, text=True).stdout
rows = []  # page, words [(x0, x1, text)], y
PAGEH = {}
W = H = 0
for n, pg in enumerate(re.split(r"<page ", xml)[1:], 1):
    m = re.match(r'width="([\d.]+)" height="([\d.]+)"', pg)
    W, H = float(m.group(1)), float(m.group(2))
    PAGEH[n] = H
    for pg_, x, y, w, h, d in graphics:
        if pg_ == n:
            boxes[n].append((x - 1, H - (y + h) - 1, x + w + 1, H - (y - d) + 1))
    if n in skip:
        continue
    for ln in re.finditer(r'<line xMin="[\d.]+" yMin="([\d.]+)"[^>]*>(.*?)</line>', pg, re.S):
        ws = [(float(a), float(b), t) for a, b, t in
              re.findall(r'<word xMin="([\d.]+)" yMin="[\d.]+" xMax="([\d.]+)" yMax="[\d.]+">([^<]*)</word>', ln.group(2))]
        if ws:
            rows.append((n, ws, float(ln.group(1))))

q = lambda x: round(x * 10) / 10
# text column left edge: the most common line start
starts = collections.Counter(q(r[1][0][0]) for r in rows)
# lern-schlicht writes the real text column into the log (LSTEXT left right, in sp); it wins over guessing
lstext = re.search(r"LSTEXT (\d+) (\d+)", open(logf, errors="replace").read()) if os.path.exists(logf) else None
sp2bp = lambda v: int(v) / 65536 * 72 / 72.27
text_left = float(opt("--text-left", q(sp2bp(lstext.group(1))) if lstext else starts.most_common(1)[0][0]))


def axes_of(values, min_lines=10, min_pages=3):
    cnt, pgs = collections.Counter(), collections.defaultdict(set)
    for p, x in values:
        cnt[q(x)] += 1
        pgs[q(x)].add(p)
    ax = sorted(x for x, c in cnt.items() if c >= min_lines and len(pgs[x]) >= min_pages)
    out = []
    for x in ax:  # keep the stronger of two axes closer than 0.3 pt
        if out and x - out[-1] < 0.3:
            if cnt[x] > cnt[out[-1]]:
                out[-1] = x
            continue
        out.append(x)
    return out


LABEL = re.compile(r"^(\[\d+\]|\d+[.)]?|[MTP]?\d+b?\.\d+|[•–-])$")


def start_of(text, p=None, y=None):
    """Left edge of the text proper: skip a leading list label ([12], 3., T1.4, bullet), which is right-aligned.
    A line that starts with a fill-in frame (\\luecke) starts at the frame, not at the inset text."""
    for lx, ly in luecken.get(p, []):
        if 0 < text[0][0] - lx < 7.5 and y is not None and y - 4 <= PAGEH[p] - ly <= y + 14:
            return lx
    if len(text) > 1 and LABEL.match(text[0][2]) and text[1][0] - text[0][1] > 3.5:
        return text[1][0]
    return text[0][0]


def in_graphic(p, ws, y):
    return any(b[0] <= ws[0][0] and ws[-1][1] <= b[2] and b[1] <= y <= b[3] for b in boxes.get(p, []))


text_starts, margin_ends, margin_centres = [], [], []
for p, ws, y in rows:
    if in_graphic(p, ws, y):
        continue  # text inside graphics defines no axes
    marg = [w for w in ws if w[1] < text_left - 1.5]
    text = [w for w in ws if w[1] >= text_left - 1.5]
    if marg:
        margin_ends.append((p, marg[-1][1]))
        margin_centres.append((p, (marg[0][0] + marg[-1][1]) / 2))
    if text:
        text_starts.append((p, start_of(text, p, y)))
taxes = axes_of(text_starts, 8, 1)
raxes = axes_of([(p, w[-1][1]) for p, w, _ in rows], 10, 3)  # common right edges (page numbers, badges)


def right_aligned(ws):
    """Short element set flush right (page number, badge): its left edge depends on its width."""
    return any(abs(ws[-1][1] - a) < 0.3 for a in raxes) and len(ws) <= 4
maxes = axes_of(margin_ends, 5, 2)
mcentres = axes_of([(p, c) for p, c in margin_centres], 5, 2)
ends = collections.Counter(round(w[-1][1]) for _, w, _ in rows)
common_ends = [x for x, c in ends.items() if c >= min(20, max(3, len(rows) // 20))]
right_edge = float(opt("--right", q(sp2bp(lstext.group(2))) if lstext else (max(common_ends) if common_ends else max(ends))))

bad = 0


def report(msg):
    global bad
    bad += 1
    if not quiet:
        print(msg)


free = {p for p in {r[0] for r in rows} if not any(abs(r[1][0][0] - text_left) < 0.3 for r in rows if r[0] == p)}
for p in sorted(free):
    own = [(p, r[1][0][0]) for r in rows if r[0] == p]
    ax = axes_of(own, 3, 1)
    for _, x in own:
        near = [a for a in ax if 0.3 <= abs(x - a) <= 4]
        if near and not any(abs(x - a) < 0.3 for a in ax):
            report(f"NEAR   p{p:<3} x={x:7.2f} own axis {near[0]:7.2f} ({x - near[0]:+.2f} pt)  (free-layout page)")

for p, ws, y in rows:
    if p in free:
        continue
    marg = [w for w in ws if w[1] < text_left - 1.5]
    text = [w for w in ws if w[1] >= text_left - 1.5]
    if in_graphic(p, ws, y):
        if ws[-1][1] > right_edge + 1.0 or ws[0][0] < text_left - 1.0:
            report(f"RIGHT  p{p:<3} text in a graphic leaves the text column  {' '.join(w[2] for w in ws)[:60]}")
        continue
    line = " ".join(w[2] for w in ws)[:60]
    if text:
        x0 = start_of(text, p, y)
        near = [a for a in taxes if 0.3 <= abs(x0 - a) <= 4]
        if near and not right_aligned(text) and not any(abs(x0 - a) < 0.3 for a in taxes):
            report(f"NEAR   p{p:<3} x={x0:7.2f} axis {near[0]:7.2f} ({x0 - near[0]:+.2f} pt)  {line}")
    if marg:
        x1 = marg[-1][1]
        near = [a for a in maxes if 0.3 <= abs(x1 - a) <= 4]
        cx = (marg[0][0] + x1) / 2
        if near and not any(abs(x1 - a) < 0.3 for a in maxes) and not any(abs(cx - a) < 0.3 for a in mcentres):
            report(f"MARGIN p{p:<3} ends {x1:7.2f} axis {near[0]:7.2f} ({x1 - near[0]:+.2f} pt)  {line}")
    if ws[-1][1] > right_edge + 1.0:
        report(f"RIGHT  p{p:<3} ends {ws[-1][1]:7.2f} > {right_edge:.1f} (+{ws[-1][1] - right_edge:.1f} pt)  {line}")
    if ws[0][0] < 0 or ws[-1][1] > W or y < 0 or y > H:
        report(f"PAGE   p{p:<3} outside the page  {line}")
# LaTeX's own measurement: any overfull box sticks out of its column
if os.path.exists(logf):
    for m in re.finditer(r"Overfull \\hbox \(([\d.]+)pt too wide\) (in paragraph at lines [\d-]+|detected at line \d+)\n(.*)", open(logf, errors="replace").read()):
        if float(m.group(1)) > 0.1:
            report(f"OVERFULL {m.group(1)} pt {m.group(2)}: {m.group(3)[:50]}")
centre = (text_left + right_edge) / 2
for pg_, x, y, w, h, d in graphics:
    if w < (right_edge - text_left) * 0.98 and abs(x + w / 2 - centre) > 0.5:
        report(f"GRAPHIC p{pg_:<3} centre {x + w / 2:7.2f} ≠ text centre {centre:.2f} ({x + w / 2 - centre:+.2f} pt)")
    if w >= (right_edge - text_left) * 0.98 and (abs(x - text_left) > 0.5 or abs(x + w - right_edge) > 0.8):
        report(f"GRAPHIC p{pg_:<3} full-width graphic edges {x:.2f}–{x + w:.2f} ≠ text edges {text_left:.2f}–{right_edge:.2f}")
print(f"graphics: {len(graphics)} · text axes: {', '.join(f'{a:.1f}' for a in taxes)}\nmargin axes: {', '.join(f'{a:.1f}' for a in maxes)}\n"
      f"text left {text_left:.1f} · right edge {right_edge:.1f} · {len(rows)} lines · {bad} problems")
sys.exit(1 if bad else 0)
