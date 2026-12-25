# 25 Dec 2026: "It was a trial ball" (Christmas backyard). Road to Glory's own Backyard, Easy, two consecutive real balls (rec_r.py, yard-rookie.json).
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import short
SPEC = dict(name="2026-12-25-trial-ball",
    beats=[dict(clip="xmas-r-yard-0", pre=26, hold=66, cy=1370, lines=[("CHRISTMAS DAY BACKYARD", 56, "ink"), ("COUSIN'S ON STRIKE", 50, "red"), ("HE NEVER WALKS", 50, "red")]),
           dict(clip="xmas-r-yard-1", pre=48, hold=60, after_dt=9, cy=1370, lines=[("NEXT BALL", 62, "ink"), ("EYEING THE SHED AGAIN", 48, "red")],
                after=[("\"THAT WAS", 58, "ink"), ("A TRIAL BALL\"", 58, "red")])],
    outro=[("STILL BATTING", 62, "ink"), ("AT PAVLOVA", 56, "red")], outro_hold=70, outro_dim=30, music_seed=411408)
if __name__ == "__main__":
    print(short.build(SPEC, sheet=len(sys.argv) > 1))
