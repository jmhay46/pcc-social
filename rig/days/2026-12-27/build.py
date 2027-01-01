# 27 Dec 2026: "Bavuma's 84 ends at gully" (2nd Test, Centurion, day one). Three consecutive real balls (two scenes, overs 61.3 to 61.5)
# (scenes/cent26-bavuma.json: a staged dot, then caught off Atkinson by Duckett at 213/7 (real: c Duckett at gully b Atkinson; the game took it at point off a slash)).
# usage: python3 build.py [s]   (s = contact sheet only)
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import short
SID = "cent26-bavuma6"
SPEC = dict(name="2026-12-27-bavuma-84", flag="HIGHLIGHTS: 2ND TEST, CENTURION, 26 DEC 2026",
    beats=[dict(clip="cent26-bavuma-pre-b1", pre=26, hold=20, lines=[("BAVUMA ON 84", 64, "ink"), ("DUG SA OUT OF 55/4", 52, "green")]),
           dict(clip=f"{SID}-b1", pre=26, hold=22, keep_box=True, lines=[("BAVUMA ON 84", 64, "ink"), ("DUG SA OUT OF 55/4", 52, "green")]),
           dict(clip=f"{SID}-b2", pre=30, hold=34, lines=[("ATKINSON", 64, "ink"), ("TO BAVUMA", 52, "green")])],
    outro=[("GONE FOR 84", 64, "ink"), ("CAUGHT BY DUCKETT", 52, "green")], outro_hold=45, outro_dim=24, music_seed=261280)
if __name__ == "__main__":
    print(short.build(SPEC, sheet=len(sys.argv) > 1))
