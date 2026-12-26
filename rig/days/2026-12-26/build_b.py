# 26 Dec 2026 B: "Boxing Day on the couch" (relatable, AI voice). Three consecutive real balls (scenes/bd26-pav.json:
# forward defence, forward defence, caught at gully). Part of Michael's A/B/C test (A exclamations, B voice, C cards).
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import short
S = "bd26-pav2"
SPEC = dict(name="2026-12-26-b-couch",
    beats=[dict(clip=f"{S}-b1", pre=30, hold=20, flight=26, lines=[("BOXING DAY. 3PM", 58, "ink"), ("FORTY BALLS, NO RUNS", 52, "blue")],
                say="Boxing Day. Three PM. Forty balls, no runs."),
           dict(clip=f"{S}-b2", pre=24, hold=30, lines=[("YOU'VE WATCHED", 58, "ink"), ("EVERY SINGLE ONE", 54, "blue")],
                say="And you've watched every single one."),
           dict(clip=f"{S}-b3", pre=36, hold=60, lines=[("YOU NIP INSIDE", 58, "ink"), ("FOR MORE PAV", 54, "blue")],
                say="So you nip inside for more pav.", say_after="And you missed it.",
                after_dt=8, after=[("AND YOU", 58, "ink"), ("MISSED IT", 62, "red")])],
    outro=[("BACK TO THE COUCH", 56, "ink"), ("FOR THE REPLAY", 54, "blue")], outro_say="Back to the couch. For the replay.",
    outro_hold=28, outro_dim=10, music_seed=261213)
if __name__ == "__main__":
    print(short.build(SPEC, sheet=len(sys.argv) > 1))
