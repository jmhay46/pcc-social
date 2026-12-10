#!/usr/bin/env python3
"""Views gained per platform between the last two snapshots in stats/history.csv.

  python3 scripts/views_gained.py
Buffer refreshes metrics about once a day, so this is roughly "views in the last day".
"""
import csv, collections, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
h = list(csv.DictReader(open(os.path.join(ROOT, "stats", "history.csv"), encoding="utf-8")))
caps = sorted({r["captured_syd"] for r in h})
if len(caps) < 2:
    raise SystemExit("need two snapshots")
snap = lambda c: {r["id"]: (r["platform"], int(r["views"] or 0)) for r in h if r["captured_syd"] == c}
a, b = snap(caps[-2]), snap(caps[-1])
g = collections.Counter()
for k, (p, v) in b.items():
    g[p] += v - a.get(k, (p, 0))[1]
print(f"{caps[-2]} -> {caps[-1]}: " + ", ".join(f"{p} {n:+,}" for p, n in sorted(g.items())) + f" (total {sum(g.values()):+,})")
