#!/usr/bin/env python3
"""Draw a radar (spider) chart as a standalone SVG, plus a text-bar fallback.

Usage:
  python radar.py spec.json out.svg        # writes SVG, prints text bars
  python radar.py spec.json --text         # prints text bars only

spec.json (a second series is optional, for comparisons):
{
  "title": "Hades - Four Keys",
  "max": 5,
  "axes": ["Hard Fun", "Easy Fun", "Serious Fun", "People Fun"],
  "series": [
    {"name": "Hades", "values": [5, 2, 3, 2]},
    {"name": "Stardew Valley", "values": [1, 4, 5, 3]}
  ]
}
Values outside 0..max are clamped. No third-party dependencies.
"""
import json
import math
import sys
from xml.sax.saxutils import escape

PALETTE = ["#2E7D6B", "#C2571A", "#3B5BA9", "#9C3D7A", "#7A6A1F"]


def load_spec(path):
    with open(path, encoding="utf-8-sig") as f:
        spec = json.load(f)
    n = len(spec["axes"])
    if n < 3:
        sys.exit("A radar chart needs at least 3 axes.")
    mx = spec.setdefault("max", 5)
    for s in spec["series"]:
        if len(s["values"]) != n:
            sys.exit(f"Series '{s['name']}' has {len(s['values'])} values for {n} axes.")
        s["values"] = [min(max(float(v), 0), mx) for v in s["values"]]
    return spec


def fmt(v):
    return str(int(v)) if float(v).is_integer() else f"{v:g}"


def text_bars(spec):
    mx = spec["max"]
    width = max(len(a) for a in spec["axes"])
    lines = [spec.get("title", "")]
    for s in spec["series"]:
        if len(spec["series"]) > 1:
            lines.append(f"\n{s['name']}")
        for axis, v in zip(spec["axes"], s["values"]):
            filled = round(v / mx * 10)
            lines.append(f"{axis.ljust(width)}  {'█' * filled}{'░' * (10 - filled)}  {fmt(v)}/{fmt(mx)}")
    return "\n".join(lines)


def svg(spec, size=520):
    axes, mx = spec["axes"], spec["max"]
    n = len(axes)
    width = size + 160
    per_row = 4
    legend_rows = math.ceil(len(spec["series"]) / per_row) if len(spec["series"]) > 1 else 0
    height = size + 40 + max(0, legend_rows - 1) * 22
    cx, cy = width / 2, size / 2 + 20
    r = size * 0.32
    ang = lambda i: -math.pi / 2 + 2 * math.pi * i / n
    pt = lambda i, frac: (cx + r * frac * math.cos(ang(i)), cy + r * frac * math.sin(ang(i)))
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
           f'font-family="system-ui, -apple-system, Segoe UI, sans-serif">',
           '<style>.grid{fill:none;stroke:#999;stroke-opacity:.35}.lbl{fill:#444;font-size:14px}'
           '.tick{fill:#888;font-size:10px}.ttl{fill:#222;font-size:17px;font-weight:600}'
           '@media (prefers-color-scheme: dark){.lbl{fill:#ddd}.ttl{fill:#f2f2f2}.tick{fill:#aaa}}</style>',
           f'<text class="ttl" x="{cx}" y="26" text-anchor="middle">{escape(spec.get("title", ""))}</text>']
    for level in range(1, int(mx) + 1):
        poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in (pt(i, level / mx) for i in range(n)))
        out.append(f'<polygon class="grid" points="{poly}"/>')
        x, y = pt(0, level / mx)
        out.append(f'<text class="tick" x="{x + 4:.1f}" y="{y + 3:.1f}">{level}</text>')
    for i, a in enumerate(axes):
        x, y = pt(i, 1)
        out.append(f'<line class="grid" x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}"/>')
        lx, ly = pt(i, 1.18)
        anchor = "middle" if abs(lx - cx) < 10 else ("start" if lx > cx else "end")
        out.append(f'<text class="lbl" x="{lx:.1f}" y="{ly + 5:.1f}" text-anchor="{anchor}">{escape(a)}</text>')
    for k, s in enumerate(spec["series"]):
        c = s.get("color", PALETTE[k % len(PALETTE)])
        poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in (pt(i, v / mx) for i, v in enumerate(s["values"])))
        out.append(f'<polygon points="{poly}" fill="{c}" fill-opacity=".25" stroke="{c}" stroke-width="2.5"/>')
        for i, v in enumerate(s["values"]):
            x, y = pt(i, v / mx)
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{c}"/>')
    if legend_rows:
        for k, s in enumerate(spec["series"]):
            c = s.get("color", PALETTE[k % len(PALETTE)])
            x = 20 + (k % per_row) * 170
            y = size + 10 + (k // per_row) * 22
            out.append(f'<rect x="{x}" y="{y}" width="14" height="14" fill="{c}"/>'
                       f'<text class="lbl" x="{x + 20}" y="{y + 12}">{escape(s["name"])}</text>')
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
