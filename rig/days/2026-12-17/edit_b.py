# B: England lose 4 for 2 at the Wanderers, 25 Nov 1999, with Vaughan on debut yet to face (three separate setups).
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-17")
import cut as C
C.CARD_N = 78; S = C.S; E = C.E; INK = C.INK; RED = E.PRED
a, b, c = "wan99-atherton-b1", "wan99-butcher-b1", "wan99-stewart-b1"
def P(x): return [y[0] for y in E.meta(x)]
ra = P(a).index('result'); rc = P(c).index('result'); pb = P(b); fb, rb = pb.index('field'), pb.index('result'); bb = pb.index('ball')
segs = [(S.ramp(a, 140, 169, 14) + E.seq(a, 169, ra + 60), 'bat'),
        (S.ramp(b, 122, bb, 34) + E.seq(b, bb, fb), 'bat'), (E.seq(b, fb, rb), 'field'), (E.seq(b, rb, rb + 34), 'res'),
        (S.ramp(c, 122, 169, 32) + E.seq(c, 169, rc + 84), 'bat')]
st = [0]; [st.append(st[-1] + len(f)) for f, _ in segs]
h1 = 14 + ra - 169; h2 = st[2]; h3 = st[4] + 32 + rc - 169
TL = [(-40, [("VAUGHAN, ON DEBUT,", 58, INK), ("IS WAITING TO BAT", 58, RED)]),
      (h1 + 16, [("ATHERTON 0", 58, RED)]),
      (st[1] - 2, [("HUSSAIN 0.", 58, RED), ("VAUGHAN'S IN", 58, INK)]),
      (st[4] - 14, [("BUTCHER 1. 3 DOWN", 58, RED)]),
      (h3 + 3, [("4 DOWN FOR 2 RUNS", 58, RED)]),
      (h3 + 18, [("4 DOWN FOR 2 RUNS", 58, RED), ("VAUGHAN HASN'T FACED A BALL", 54, INK)])]
sfx = [(h1, "stumps", 0.35), (h1 + 3, "ooh", 0.3), (st[2] - 1, "bat", 0.3), (st[3] + 2, "cheer", 0.3), (h3, "stumps", 0.35), (h3 + 4, "groan", 0.3)]
print(st, h1, h3, (st[-1] + C.CARD_N) / 30)
C.build(segs, TL, "FLASHBACK: WANDERERS, 25 NOV 1999", ("ENGLAND ARE BACK", "SAME GROUND. CAN YOU SURVIVE?", RED), 171236, "2026-12-17-b-england-4-for-2", sfx,
        sheet_at=(lambda N: [0, 12, h1 + 3, h1 + 26, h1 + 45, st[1] + 4, st[1] + 25, st[2] - 2, st[3] + 10, st[3] + 30, st[4] + 4, st[4] + 25, h3 + 2, h3 + 14, h3 + 35, h3 + 70, st[5] + 5, N - 2]) if len(sys.argv) > 1 else None)
