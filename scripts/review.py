#!/usr/bin/env python3
"""What is working, from stats/posts.csv (23 Dec 2026). Run after scripts/buffer_stats.py.

  python3 scripts/review.py            every post
  python3 scripts/review.py 14         posts from the last 14 days

Per app and format: posts, median views, median seconds watched, median share of the video watched
(seconds watched / length, where Buffer gave the length), comments, shares, saves, and shares per 1,000 views.
Then the best hours and the ten posts that held viewers longest. Small numbers: a guide, not proof.
Paid views are not separated by Buffer (e.g. "Between overs", "It's here" on TikTok).
"""
import csv, os, statistics as st, sys
from datetime import datetime, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = list(csv.DictReader(open(os.path.join(ROOT, "stats", "posts.csv"), encoding="utf-8")))
days = int(sys.argv[1]) if len(sys.argv) > 1 else None


def num(v):
    try: return float(v)
    except (TypeError, ValueError): return None


for r in rows:
    r["t"] = datetime.strptime(r["posted_syd"], "%Y-%m-%d %H:%M")
    for k in ("views", "avg_watch", "comments", "shares", "saves", "secs"): r[k] = num(r.get(k))
    r["format"] = r.get("format") or "other"
if days:
    cut = max(r["t"] for r in rows) - timedelta(days=days); rows = [r for r in rows if r["t"] >= cut]
med = lambda xs: (round(st.median(xs), 1) if xs else "")
for app in ("tiktok", "instagram", "youtube"):
    R = [r for r in rows if r["platform"] == app and r["views"]]
    if not R: continue
    tv = sum(r["views"] for r in R); sh = sum(r["shares"] or 0 for r in R)
    print(f"\n{app.upper()}: {len(R)} posts, {tv:,.0f} views, {sh:.0f} shares ({1000 * sh / tv:.1f} per 1,000 views)")
    print(f"  all: median {med([r['views'] for r in R])} views, median {med([r['avg_watch'] for r in R if r['avg_watch']]) or 'n/a'} s watched")
    print(f"  {'format':11} {'n':>3} {'med views':>9} {'med watch':>9} {'watched':>8} {'comments':>8} {'shares':>6} {'saves':>5} {'sh/1k':>6}")
    for f in sorted({r["format"] for r in R}, key=lambda f: -st.median([r["views"] for r in R if r["format"] == f])):
        S = [r for r in R if r["format"] == f]
        ret = [r["avg_watch"] / r["secs"] for r in S if r["avg_watch"] and r["secs"]]
        v = sum(r["views"] for r in S); s2 = sum(r["shares"] or 0 for r in S)
        print(f"  {f:11} {len(S):>3} {med([r['views'] for r in S]):>9} {med([r['avg_watch'] for r in S if r['avg_watch']]):>9} "
              f"{(str(round(100 * st.median(ret))) + '%') if ret else '':>8} {sum(r['comments'] or 0 for r in S):>8.0f} {s2:>6.0f} "
              f"{sum(r['saves'] or 0 for r in S):>5.0f} {1000 * s2 / v:>6.1f}")
    print("  by hour posted (Sydney):", ", ".join(f"{a:02d}-{b:02d}h n={len(S)} med {med([r['views'] for r in S])}" for a, b in ((6, 10), (10, 14), (14, 18), (18, 24))
                                                  for S in [[r for r in R if a <= r["t"].hour < b]] if S))
    W = sorted([r for r in R if r["avg_watch"]], key=lambda r: -r["avg_watch"])[:10]
    if W:
        print("  held longest:")
        for r in W: print(f"    {r['avg_watch']:>5.1f}s of {r['secs'] or '?':>5}  {r['views']:>6,.0f} views  {r['format']:10} {r['caption'][:48]}")
