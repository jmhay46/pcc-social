# Wide D: the same ball (same seed, same delivery; scene green-zone with 'also' swings) played three ways:
# very early (bowled), late (no run), perfect (six). The game's own timing bar and Timing: label tell it.
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-15-wide")
import cut as C
C.CARD_N = 72; S = C.S; E = C.E; INK = C.INK; GRN = (40, 130, 50)
e, l, p = "green-zone-b1-also1", "green-zone-b1-also2", "green-zone-b1"
segs = [(S.ramp(e, 125, 169, 26) + E.seq(e, 169, 215), 'bat'),
        (S.ramp(l, 125, 169, 40) + E.seq(l, 169, 186), 'bat'), (S.ramp(l, 186, 301, 52), 'field'), (E.seq(l, 301, 326), 'res'),
        (S.ramp(p, 125, 169, 40) + E.seq(p, 169, 186), 'bat'), (S.ramp(p, 186, 263, 40), 'field'), (E.seq(p, 263, 312), 'res')]
st = [0]; [st.append(st[-1] + len(f)) for f, _ in segs]
RED = E.PRED
TL = [(-40, [("SAME BALL, 3 SWINGS", 54, INK), ("SWING 1", 64, INK)]),
      (st[1], [("SWING 1: WAY TOO EARLY", 50, RED), ("SWING 2", 64, INK)]),
      (st[4], [("SWING 2: TOO LATE", 54, RED), ("SWING 3", 64, GRN)])]
sfx = [(26 + 18, "stumps", 0.35), (st[6] - 2, "six", 0.3)]
C.build(segs, TL, None, ("CAN YOU TIME IT?", "SAME BALL, 3 SWINGS", GRN),
        881215, "2026-12-15-d-same-ball-3-tries", sfx,
        sheet_at=(lambda N: [0, 15, 30, 50, 70, st[1] + 10, st[2] + 20, st[3] + 10, st[4] + 10, st[5] + 20, st[6] + 5, st[6] + 40, N - 40, N - 2]) if len(sys.argv) > 1 else None)
