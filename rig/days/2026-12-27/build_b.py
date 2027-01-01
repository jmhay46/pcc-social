# 27 Dec 2026 (second video, Michael picked idea 5): "Jamieson's 100th" (3rd Test, MCG, day one).
# Three consecutive real balls (two scenes, overs 20.3 to 20.5): a leave, an early swing that beats nothing (dot), then
# Head c Latham b Jamieson (game: slash, diving catch at point; real: c Latham at first slip).
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import short
SID = "mcg26-jamieson3"
SPEC = dict(name="2026-12-27-b-jamieson-100", flag="HIGHLIGHTS: 3RD TEST, MCG, 26 DEC 2026",
    beats=[dict(clip="mcg26-jamieson-pre2-b1", pre=20, hold=26, lines=[("HEAD ON 48", 64, "ink"), ("JAMIESON ON 99 WICKETS", 50, "blue")]),
           dict(clip=f"{SID}-b1", pre=26, hold=26, keep_box=True, lines=[("HEAD ON 48", 64, "ink"), ("JAMIESON ON 99 WICKETS", 50, "blue")]),
           dict(clip=f"{SID}-b2", pre=30, hold=34, lines=[("JAMIESON", 64, "ink"), ("TO HEAD", 52, "blue")])],
    outro=[("JAMIESON'S 100TH", 64, "ink"), ("25 TESTS, LEVEL WITH HADLEE", 46, "blue")], outro_hold=60, outro_dim=24, music_seed=261282)
if __name__ == "__main__":
    print(short.build(SPEC, sheet=len(sys.argv) > 1))
