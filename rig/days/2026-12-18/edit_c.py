# C (18 Dec pivot): "Missed last night's Test?" Day 1 at the Wanderers, SA v England, 17 Dec 2026, in four wickets. No end card.
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-18")
import cut as C
C.CARD_N = 66; C.CARD_CY = 1060; S = C.S; E = C.E; INK = C.INK; SAG = (0, 110, 70); RED = E.PRED
def ph(c):
    p = [x[0] for x in E.meta(c)]; return p.index('runup'), p.index('ball'), p.index('field'), p.index('result')
clips = ["wan26-duckett-b1", "wan26-root-b1", "wan26-brook-b1", "wan26-archer-b1"]
segs = []
for j, c in enumerate(clips):
    r, b, f, e = ph(c)
    run = ([(c, r + 4)] * 14 if j == 0 else []) + S.ramp(c, r + 4, b, 30 if j else 40)
    segs += [(run + E.seq(c, b, f), 'bat'), (E.seq(c, f, e), 'field'), (E.seq(c, e, e + (40 if j == 3 else 26)), 'res')]
st = [0]; [st.append(st[-1] + len(fr)) for fr, _ in segs]
TL = [(0, [("MISSED LAST NIGHT'S TEST?", 54, INK), ("ENGLAND WERE 173 FOR 0", 48, SAG)]),
      (st[3], [("AFTER TEA: JOE ROOT", 54, INK), ("NORTJE AGAIN", 48, RED)]),
      (st[6], [("IN COMES HARRY BROOK", 54, INK), ("FIRST BALL...", 48, RED)]),
      (st[9], [("LATE ON, ARCHER", 54, INK), ("NORTJE WANTS SIX", 48, RED)])]
sfx = [(st[1] - 1, "bat", 0.25), (st[2] + 2, "ooh", 0.3), (st[4] - 1, "bat", 0.25), (st[5] + 2, "groan", 0.3),
       (st[7] - 1, "bat", 0.25), (st[8] + 2, "ooh", 0.35), (st[10] - 1, "bat", 0.25), (st[11] + 2, "cheer", 0.35)]
print(st, st[-1] + C.CARD_N, (st[-1] + C.CARD_N) / 30)
OUT = [("STUMPS: ENGLAND 342/9", 54, INK), ("NORTJE 6 FOR 75", 54, RED)]
C.build(segs, TL, "SA v ENG, 1ST TEST, DAY 1", OUT, int(sys.argv[2]) if len(sys.argv) > 2 else 181342, "2026-12-18-c-wanderers-day-1", sfx,
        sheet_at=(lambda N: [0, 10, 30, st[1] - 1, st[2] + 5, st[3] + 5, st[3] + 25, st[5] + 5, st[6] + 5, st[6] + 25, st[8] + 5, st[9] + 5, st[9] + 25, st[11] + 5, st[12] + 3, st[12] + 30, N - 2]) if sys.argv[1:2] == ["s"] else None)
