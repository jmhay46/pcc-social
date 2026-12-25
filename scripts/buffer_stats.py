#!/usr/bin/env python3
"""Turn a Buffer list_posts answer (includeMetrics: true) into the stats files.

  python3 scripts/buffer_stats.py <buffer_answer.json> [more pages ...]

Writes:
  stats/posts.csv    one row per sent post, latest numbers (overwritten each run)
  stats/history.csv  one row per post per run (appended), so growth over time can be read
Then `python3 scripts/review.py` prints what is working, by format and app (23 Dec).
The kind tag of a post already in posts.csv is never changed; new posts get a guessed tag
(edit posts.csv by hand to correct it).
"""
import csv, json, re, sys, os
from datetime import datetime, timezone, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POSTS = os.path.join(ROOT, "stats", "posts.csv")
HIST = os.path.join(ROOT, "stats", "history.csv")
SYD = timezone(timedelta(hours=11))  # AEDT; good enough for labels (AEST months are +10)
COLS = ["id", "platform", "posted_syd", "kind", "views", "likes", "comments", "shares", "saves", "reach",
        "avg_watch", "total_watch", "stats_at", "caption", "secs", "format"]
MET = {"views": "views", "likes": "reactions", "comments": "comments", "shares": "shares", "saves": "saves",
       "reach": "reach", "avg_watch": "averageTimeWatched", "total_watch": "totalTimeWatched"}


def guess_kind(c):
    c = (c or "").lower()
    if re.search(r"six or out|do better|thoughts|fastest 100|comment|\?\s", c): return "question"
    if re.search(r"it.s here|brand new|free-to-play|play today|beta v|is here|trailer|out now", c): return "launch"
    if re.search(r"thank you", c): return "community"
    if re.search(r"sounds|kit bag|story mode|new feature", c): return "feature"
    return "moment"


# 23 Dec review: `kind` was too coarse to learn from (every "Missed day one?" recap counted as a question).
# `format` is what scripts/review.py groups by. Guessed for new posts; correct it by hand in posts.csv
# (a hand-set format is never overwritten). Library videos are matched by caption from library/index.csv.
FORMATS = [("relatable", r"hate to see it|tag your|do better\? well|😭😭😭|hate when|flashbacks|best shot|six or out|number 11|fence, nan|same ball|three swings|three taps"),
           ("recap", r"^missed "),
           ("recreated", r"hundred on test debut|first ball of the test|job done|nineteen off|dhoni|1 to win|two hundreds|scores level|4 for 2|odi 150|warne's 700|fastest bbl"),
           ("launch", r"brand new|it.s here|beta|play today|tour mode|1\.0 is out|on iphone|version 1\.1|between overs|story mode|sounds of|free-to-play|new cricket game|rockstar|so sorry|thank you"),
           ("prediction", r"thoughts\? 🤔|renegades or|we simmed"),
           ("banter", r"nz fans|little brother"),
           ("challenge", r"six sixes|fastest 100")]
_LIB = None


def guess_format(c):
    global _LIB
    if _LIB is None:
        _LIB = {}
        lib = os.path.join(ROOT, "library", "index.csv")
        if os.path.exists(lib):
            for r in csv.DictReader(open(lib, encoding="utf-8")):
                _LIB[r["caption"].split("#")[0].strip().lower()] = r["format"]
    c = (c or "").lower()
    for k, v in _LIB.items():
        if k and c.startswith(k): return v
    for k, pat in FORMATS:
        if re.search(pat, c): return k
    return "other"


def nodes(path):
    d = json.load(open(path))
    if isinstance(d, list):  # tool-result wrapper: [{"type":"text","text":"{...}"}]
        d = json.loads(d[0]["text"])
    return [e["node"] for e in d.get("edges", [])]


def main(paths):
    old = {}
    if os.path.exists(POSTS):
        for r in csv.DictReader(open(POSTS, encoding="utf-8")):
            old[r["id"]] = r
    rows = {}
    for p in (n for path in paths for n in nodes(path)):
        if p.get("status") != "sent" or not p.get("sentAt"):
            continue
        m = {x["type"]: x["value"] for x in (p.get("metrics") or [])}
        at = datetime.fromisoformat(p["sentAt"].replace("Z", "+00:00")).astimezone(SYD)
        cap = re.sub(r"\s+", " ", p.get("text") or "").strip()
        r = {"id": p["id"], "platform": p.get("channelService", ""), "posted_syd": at.strftime("%Y-%m-%d %H:%M"),
             "kind": (old.get(p["id"]) or {}).get("kind") or guess_kind(cap),
             "stats_at": p.get("metricsUpdatedAt") or "", "caption": cap[:300],
             "secs": next((round(a["video"]["durationMs"] / 1000, 1) for a in (p.get("assets") or []) if (a.get("video") or {}).get("durationMs")), (old.get(p["id"]) or {}).get("secs", "")),
             "format": (old.get(p["id"]) or {}).get("format") or guess_format(cap)}
        for k, src in MET.items():
            r[k] = "" if m.get(src) is None else m.get(src)
        rows[p["id"]] = r
    for k, r in old.items():  # keep posts Buffer didn't return this time
        rows.setdefault(k, r)
    out = sorted(rows.values(), key=lambda r: r["posted_syd"])
    with open(POSTS, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, COLS); w.writeheader(); w.writerows(out)
    now = datetime.now(SYD).strftime("%Y-%m-%d %H:%M")
    new = not os.path.exists(HIST)
    with open(HIST, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new: w.writerow(["captured_syd", "id", "platform", "views", "likes", "comments", "shares", "avg_watch"])
        for r in out:
            w.writerow([now, r["id"], r["platform"], r["views"], r["likes"], r["comments"], r["shares"], r["avg_watch"]])
    print(f"{len(out)} posts; {sum(1 for k in rows if k not in old)} new")


if __name__ == "__main__":
    main(sys.argv[1:])
