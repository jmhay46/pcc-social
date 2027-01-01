# Made 23 Dec for Boxing Day 2026 morning (Michael: "lets do this", idea 2): Warne's 700th Test wicket,
# Strauss bowled, 4th Test, MCG, 26 Dec 2006. Same build as days/2026-12-23 (template_v9 look, no end card).
# usage: python3 edit.py s | python3 edit.py r [music seed]
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-26-warne")
import cut as C
C.CARD_N = 0; C.CARD_CY = 1000; S = C.S; E = C.E; INK = C.INK; GRN = (0, 110, 60); ENG = (30, 60, 140)
def rmp(c, a, b, n, h=0.2):
    if b - a <= n: return E.seq(c, a, b)
    while True:
        try: return S.ramp(c, a, b, n, h, h)
        except ValueError: n += 2
def ph(c):
    p = [x[0] for x in E.meta(c)]; return p.index('runup'), p.index('ball'), p.index('result')
# Every line is sourced (Cricinfo report and scorecard, Al Jazeera, Yahoo "On this day"); the dot ball before it is staged.
bA = "mcg06-warne-prev-b1"; b1 = "mcg06-warne-700-b1"; b2 = "mcg06-warne-700-b2"
rA, kA, eA = ph(bA); r1, k1, e1 = ph(b1); r2, k2, e2 = ph(b2)
# QA round 1 (qa-review.md): no Strauss-fifty card; Warne to Strauss only. Beat A is Warne's previous over (staged);
# the box says Collingwood has just gone so the partner change reads; the box steps to the payoff at the wicket.
pA = [x[0] for x in E.meta(bA)]; fA = pA.index('field')
# 23 Dec, Michael: "seems a bit quick". Run-ups at real speed, the edge's run to the fielder only lightly sped up, longer holds.
segs = [(E.seq(bA, rA - 20, fA), 'bat'), (rmp(bA, fA, eA, 54), 'field'), (E.seq(bA, eA, eA + 40), 'res'), (E.seq(b1, r1 - 10, e1 + 50), 'bat'), (E.seq(b2, r2, e2 + 80), 'bat')]
st = [0]; [st.append(st[-1] + len(fr)) for fr, _ in segs]
hit = st[4] + (e2 - r2)
TL = [(0, [("BOXING DAY 2006, MCG", 54, INK), ("WARNE NEEDS ONE FOR 700", 46, GRN)]),
      (st[3], [("COLLINGWOOD JUST OUT, 101/3", 50, INK), ("WARNE STILL ON 699", 46, GRN)]),
      (hit, [("WARNE'S 700TH TEST WICKET", 50, INK), ("NOBODY HAD GOT THERE BEFORE", 46, GRN)])]
sfx = [(st[0] + (fA - rA + 20) - 1, "bat", 0.2), (hit - 1, "stumps", 0.3), (hit + 4, "cheer", 0.3)]
print(st, st[-1] + C.CARD_N, (st[-1] + C.CARD_N) / 30)
OUT = [("WARNE'S 700TH TEST WICKET", 50, INK), ("NOBODY HAD GOT THERE BEFORE", 46, GRN)]
C.build(segs, TL, "FLASHBACK: MCG, 26 DEC 2006", OUT, int(sys.argv[2]) if len(sys.argv) > 2 else 261226, "2026-12-26-warne-700", sfx,
        sheet_at=(lambda N: sorted(set(list(range(0, N, 15)) + [N - 2]))) if sys.argv[1:2] == ["s"] else None)
