# 27 Dec 2026 (third video, Michael: "a fun cheeky summary" of Australia's first innings at the MCG, 228 all out).
# Real game balls from five scenes: Head c Latham (mcg26-jamieson3-b2), Smith c Phillips (mcg27-smith2), Cummins four then
# b Ravindra (mcg27-cummins, consecutive), Boland b Ravindra first ball (mcg27-boland).
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import short
I, G = "ink", "gold"
SPEC = dict(name="2026-12-27-c-aus-228", flag="HIGHLIGHTS: 3RD TEST, MCG, 26-27 DEC 2026",
    beats=[dict(clip="mcg26-jamieson3-b2", pre=24, hold=26, lines=[("AUSTRALIA 228 ALL OUT", 60, I), ("HEAD: 48. TWO SHORT", 52, G)]),
           dict(clip="mcg27-smith2-b1", pre=26, hold=26, lines=[("SMITH: 27", 64, I), ("THEN GLENN PHILLIPS HAPPENED", 46, G)]),
           dict(clip="mcg27-cummins-b1", pre=26, hold=22, lines=[("THE CAPTAIN DUG IN", 60, I), ("CUMMINS: TOP SCORE, 58", 50, G)]),
           dict(clip="mcg27-cummins-b2", pre=26, hold=34, lines=[("THEN RACHIN", 64, I), ("CAME ON TO BOWL", 52, G)]),
           dict(clip="mcg27-boland-b1", pre=26, hold=40, lines=[("BOLAND: 0", 64, I), ("RAVINDRA 4 FOR 14", 52, G)])],
    outro=[("ALL OUT 228", 64, I), ("KIWIS: DELIGHTED", 52, G)], outro_hold=54, outro_dim=24, music_seed=261283)
if __name__ == "__main__":
    print(short.build(SPEC, sheet=len(sys.argv) > 1))
