# 26 Dec 2026: "Boxing Day 2010. All out for 98" (Ashes 4th Test, MCG, day one). Three consecutive real balls of one scene
# (scenes/mcg10-98-3c.json: early swing and miss, early swing and miss, bowled). QA round 2 version.
# usage: python3 build.py [s]   (s = contact sheet only)
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import short
SID = "mcg10-98-3c"
SPEC = dict(name="2026-12-26-boxing-day-98", flag="FLASHBACK: BOXING DAY TEST, MCG, 2010",
    beats=[dict(clip=f"{SID}-b1", pre=26, hold=34, lines=[("AUSTRALIA 98/9", 62, "ink"), ("16 YEARS AGO TODAY", 50, "red")]),
           dict(clip=f"{SID}-b2", pre=30, hold=30, lines=[("TREMLETT ON 3 WICKETS", 54, "ink"), ("ANDERSON HAS 4", 54, "red")]),
           dict(clip=f"{SID}-b3", pre=36, hold=50, keep_box=True, lines=[("TREMLETT ON 3 WICKETS", 54, "ink"), ("ANDERSON HAS 4", 54, "red")],
                after_dt=6, after=[("ALL OUT FOR 98", 62, "ink"), ("IN 42.5 OVERS", 54, "red")])],
    outro=[("ENGLAND AT STUMPS", 58, "ink"), ("157/0", 66, "red")], outro_hold=56, outro_dim=30, music_seed=261206)
if __name__ == "__main__":
    print(short.build(SPEC, sheet=len(sys.argv) > 1))
