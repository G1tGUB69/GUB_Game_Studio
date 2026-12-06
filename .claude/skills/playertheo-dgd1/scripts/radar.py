#!/usr/bin/env python3
"""Draw a radar (spider) chart as a standalone SVG, plus a text-bar fallback.

Usage:
  python radar.py spec.json out.svg        # writes SVG, prints text bars
  python radar.py spec.json --text         # prints text bars only

spec.json (every key except "axes" and "series" is optional):
{
  "title": "Hades - DGD1",
  "max": 5,
  "axes": ["Conqueror", "Manager", "Wanderer", "Participant"],
  "series": [
    {"name": "Hades", "values": [5, 3, 2, 1]},
    {"name": "Stardew Valley", "values": [1, 4, 5, 2]}
  ],
  "groups": [
    {"name": "Mastery-Achievement", "axes": [0, 1]}
  ],
  "sliders": [
    {"left": "Casual", "right": "Hardcore",
     "values": {"Hades": 0.8, "Stardew Valley": 0.25}}
  ]
}
- "groups" draws a labelled arc outside a run of adjacent axes (0-based
  indices, no wrap from the last axis to the first), for models whose axes
  cluster (e.g. Quantic Foundry).
- "sliders" draws a bipolar scale under the radar, one marker per series;
  each value runs 0 (left pole) to 1 (right pole). A series with no value
  in "values" gets no marker, and the text output says so.
Values outside 0..max (or 0..1 for sliders) are clamped.
No third-party dependencies.
"""
import json
import math
import sys
from xml.sax.saxutils import escape

PALETTE = ["#2E7D6B", "#C2571A", "#3B5BA9", "#9C3D7A", "#7A6A1F"]


def clamp(v, lo, hi):
    return min(max(float(v), lo), hi)


def load_spec(path):
    with open(path, encoding="utf-8-sig") as f:
        spec = json.load(f)
    n = len(spec["axes"])
    if n < 3:
        sys.exit("A radar chart needs at least 3 axes.")
    if not spec.get("series"):
        sys.exit("The spec has no series to draw.")
    mx = spec.setdefault("max", 5)
    for s in spec["series"]:
        if len(s["values"]) != n:
            sys.exit(f"Series '{s['name']}' has {len(s['values'])} values for {n} axes.")
        s["values"] = [clamp(v, 0, mx) for v in s["values"]]
    for g in spec.setdefault("groups", []):
        bad = [i for i in g["axes"] if not 0 <= int(i) < n]
        if bad:
            sys.exit(f"Group '{g['name']}' names axis indices {bad}; valid are 0..{n - 1}.")
        idx = sorted(int(i) for i in g["axes"])
        if not idx or idx != list(range(idx[0], idx[-1] + 1)):
            sys.exit(f"Group '{g['name']}' must name a run of adjacent axes that does not "
                     f"wrap past the last axis; got {g['axes']}.")
    names = {s["name"] for s in spec["series"]}
    for sl in spec.setdefault("sliders", []):
        unknown = set(sl.get("values", {})) - names
        if unknown:
            sys.exit(f"Slider '{sl['left']}-{sl['right']}' has values for unknown series {sorted(unknown)}.")
        sl["values"] = {k: clamp(v, 0, 1) for k, v in sl.get("values", {}).items()}
    return spec


def fmt(v):
    return str(int(v)) if float(v).is_integer() else f"{v:g}"


def text_bars(spec):
    mx = spec["max"]
    width = max(len(a) for a in spec["axes"])
    multi = len(spec["series"]) > 1
    lines = [spec.get("title", "")]
    for s in spec["series"]:
        if multi:
            lines.append(f"\n{s['name']}")
        for axis, v in zip(spec["axes"], s["values"]):
            filled = round(v / mx * 10)
            lines.append(f"{axis.ljust(width)}  {'█' * filled}{'░' * (10 - filled)}  {fmt(v)}/{fmt(mx)}")
        for sl in spec["sliders"]:
            label = f"{sl['left']} <-> {sl['right']}"
            if s["name"] not in sl["values"]:
                lines.append(f"{label}: not rated")
                continue
            pos = round(sl["values"][s["name"]] * 10)
            lines.append(f"{sl['left']} {'-' * pos}●{'-' * (10 - pos)} {sl['right']}")
    for g in spec["groups"]:
        lines.append(f"[{g['name']}] = " + ", ".join(spec["axes"][int(i)] for i in g["axes"]))
    return "\n".join(lines)


def arc_path(cx, cy, r, a0, a1):
    x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0)
    x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
    large = 1 if (a1 - a0) > math.pi else 0
    return f"M{x0:.1f},{y0:.1f} A{r:.1f},{r:.1f} 0 {large} 1 {x1:.1f},{y1:.1f}"


def svg(spec, size=560):
    axes, mx, series = spec["axes"], spec["max"], spec["series"]
    n = len(axes)
    width = size + 200
    per_row = 4
    legend_rows = math.ceil(len(series) / per_row) if len(series) > 1 else 0
    slider_h = 46 * len(spec["sliders"])
    top = 44 if spec["groups"] else 20
    height = size + top + legend_rows * 24 + slider_h + 10
    cx, cy = width / 2, size / 2 + top
    r = size * 0.30
    ang = lambda i: -math.pi / 2 + 2 * math.pi * i / n
    pt = lambda i, frac: (cx + r * frac * math.cos(ang(i)), cy + r * frac * math.sin(ang(i)))
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height:.0f}" '
           f'font-family="system-ui, -apple-system, Segoe UI, sans-serif">',
           '<style>.grid{fill:none;stroke:#999;stroke-opacity:.35}.lbl{fill:#444;font-size:14px}'
           '.tick{fill:#888;font-size:10px}.ttl{fill:#222;font-size:17px;font-weight:600}'
           '.grp{fill:none;stroke:#888;stroke-width:3;stroke-opacity:.55}.glbl{fill:#666;font-size:12px;'
           'font-weight:600;letter-spacing:.04em}.bar{stroke:#999;stroke-width:2;stroke-opacity:.6}'
           '@media (prefers-color-scheme: dark){.lbl{fill:#ddd}.ttl{fill:#f2f2f2}.tick{fill:#aaa}'
           '.glbl{fill:#bbb}}</style>',
           f'<text class="ttl" x="{cx}" y="26" text-anchor="middle">{escape(spec.get("title", ""))}</text>']
    for level in range(1, int(mx) + 1):
        poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in (pt(i, level / mx) for i in range(n)))
        out.append(f'<polygon class="grid" points="{poly}"/>')
        x, y = pt(0, level / mx)
        out.append(f'<text class="tick" x="{x + 4:.1f}" y="{y + 3:.1f}">{level}</text>')
    for i, a in enumerate(axes):
        x, y = pt(i, 1)
        out.append(f'<line class="grid" x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}"/>')
        lx, ly = pt(i, 1.16)
        anchor = "middle" if abs(lx - cx) < 10 else ("start" if lx > cx else "end")
        out.append(f'<text class="lbl" x="{lx:.1f}" y="{ly + 5:.1f}" text-anchor="{anchor}">{escape(a)}</text>')
    step = 2 * math.pi / n
    for g in spec["groups"]:
        idx = sorted(int(i) for i in g["axes"])
        a0, a1 = ang(idx[0]) - step * 0.35, ang(idx[-1]) + step * 0.35
        rr = r * 1.48
        out.append(f'<path class="grp" d="{arc_path(cx, cy, rr, a0, a1)}"/>')
        mid = (a0 + a1) / 2
        gx, gy = cx + (rr + 16) * math.cos(mid), cy + (rr + 16) * math.sin(mid)
        anchor = "middle" if abs(gx - cx) < 20 else ("start" if gx > cx else "end")
        out.append(f'<text class="glbl" x="{gx:.1f}" y="{gy + 4:.1f}" text-anchor="{anchor}">'
                   f'{escape(g["name"].upper())}</text>')
    for k, s in enumerate(series):
        c = s.get("color", PALETTE[k % len(PALETTE)])
        dash = ' stroke-dasharray="6 4"' if s.get("dashed") else ""
        poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in (pt(i, v / mx) for i, v in enumerate(s["values"])))
        out.append(f'<polygon points="{poly}" fill="{c}" fill-opacity=".22" stroke="{c}" stroke-width="2.5"{dash}/>')
        for i, v in enumerate(s["values"]):
            x, y = pt(i, v / mx)
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{c}"/>')
    y_cursor = size + top - 10
    if legend_rows:
        for k, s in enumerate(series):
            c = s.get("color", PALETTE[k % len(PALETTE)])
            x = 30 + (k % per_row) * 180
            y = y_cursor + (k // per_row) * 24
            swatch = (f'<line x1="{x}" y1="{y + 7}" x2="{x + 14}" y2="{y + 7}" stroke="{c}" '
                      f'stroke-width="2.5" stroke-dasharray="4 2"/>' if s.get("dashed")
                      else f'<rect x="{x}" y="{y}" width="14" height="14" fill="{c}"/>')
            out.append(swatch + f'<text class="lbl" x="{x + 20}" y="{y + 12}">{escape(s["name"])}</text>')
        y_cursor += legend_rows * 24
    x0, x1 = 150, width - 150
    for sl in spec["sliders"]:
        y = y_cursor + 22
        out.append(f'<line class="bar" x1="{x0}" y1="{y}" x2="{x1}" y2="{y}"/>'
                   f'<text class="lbl" x="{x0 - 12}" y="{y + 5}" text-anchor="end">{escape(sl["left"])}</text>'
                   f'<text class="lbl" x="{x1 + 12}" y="{y + 5}">{escape(sl["right"])}</text>')
        for k, s in enumerate(series):
            if s["name"] in sl["values"]:
                c = s.get("color", PALETTE[k % len(PALETTE)])
                x = x0 + (x1 - x0) * sl["values"][s["name"]]
                out.append(f'<circle cx="{x:.1f}" cy="{y}" r="7" fill="{c}" stroke="#fff" stroke-width="1.5"/>')
        y_cursor += 46
    out.append("</svg>")
    return "\n".join(out)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    # Windows consoles default to a legacy code page that cannot print the bar glyphs.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    spec = load_spec(sys.argv[1])
    print(text_bars(spec))
    if len(sys.argv) > 2 and sys.argv[2] != "--text":
        with open(sys.argv[2], "w", encoding="utf-8") as f:
            f.write(svg(spec))
        print(f"\nSVG written to {sys.argv[2]}")
