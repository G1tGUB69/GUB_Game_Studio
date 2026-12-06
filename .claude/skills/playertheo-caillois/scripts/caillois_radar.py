#!/usr/bin/env python3
"""Draw a Caillois radar chart (Agon / Alea / Mimicry / Ilinx, 0-5).

Usage:
  python caillois_radar.py out.png "Chess:5,0,1,0" "Poker:4,4,3,1"
  python caillois_radar.py out.svg --json scores.json
    scores.json = {"Chess": {"agon":5,"alea":0,"mimicry":1,"ilinx":0}, ...}

Each game is "Name:agon,alea,mimicry,ilinx". Works for 1-6 games.
Scores outside 0-5 are clamped. Needs matplotlib (pip install matplotlib).
"""
import json
import math
import sys

try:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
except ImportError:
    sys.exit("caillois_radar.py needs matplotlib: pip install matplotlib")

AXES = ["Agôn\n(competition)", "Alea\n(chance)", "Mimicry\n(simulation)", "Ilinx\n(vertigo)"]
KEYS = ["agon", "alea", "mimicry", "ilinx"]


def parse(argv):
    if len(argv) < 3:
        sys.exit(__doc__)
    out = argv[1]
    games = {}
    if argv[2] == "--json":
        if len(argv) < 4:
            sys.exit("--json needs a file path")
        with open(argv[3], encoding="utf-8-sig") as f:
            data = json.load(f)
        for name, s in data.items():
            games[name] = [float(s.get(k, 0)) for k in KEYS]
    else:
        for item in argv[2:]:
            if ":" not in item:
                sys.exit(f'Expected "Name:agon,alea,mimicry,ilinx", got "{item}"')
            name, vals = item.rsplit(":", 1)
            nums = [float(v) for v in vals.split(",")]
            if len(nums) != 4:
                sys.exit(f"Need 4 scores for {name}")
            games[name] = nums
    if not games:
        sys.exit("No games to plot")
    games = {n: [min(max(v, 0.0), 5.0) for v in vals] for n, vals in games.items()}
    return out, games


def main():
    out, games = parse(sys.argv)
    angles = [n / 4 * 2 * math.pi for n in range(4)]
    angles += angles[:1]
    fig, ax = plt.subplots(figsize=(6, 6), subplot_kw=dict(polar=True))
    ax.set_theta_offset(math.pi / 2)
    ax.set_theta_direction(-1)
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(AXES, fontsize=11)
    ax.tick_params(axis="x", pad=14)
    ax.set_ylim(0, 5)
    ax.set_yticks([1, 2, 3, 4, 5])
    ax.set_yticklabels(["1", "2", "3", "4", "5"], fontsize=8, color="grey")
    for name, vals in games.items():
        v = vals + vals[:1]
        ax.plot(angles, v, linewidth=2, label=name)
        ax.fill(angles, v, alpha=0.15)
    if len(games) > 1:
        ax.legend(loc="upper right", bbox_to_anchor=(1.3, 1.1))
    ax.set_title("Caillois profile", pad=24, fontsize=13)
    fig.tight_layout()
    fig.savefig(out, dpi=150, bbox_inches="tight")
    print(f"Saved {out}")


if __name__ == "__main__":
    main()
