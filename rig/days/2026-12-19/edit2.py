# 19 Dec v2 (Michael: "highlights aren't clear... better, different moments, at least 5-7, okay if a bit longer"):
# day 2 at Adelaide (AUS v NZ 2nd Test, 18 Dec 2026) in 7 real moments, shots closer to real speed. No end card.
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-19")
import cut as C
C.CARD_N = 44; C.CARD_CY = 1060; S = C.S; E = C.E; INK = C.INK; NZT = (0, 105, 120); AUG = (0, 120, 60); RED = E.PRED
def rmp(c, a, b, n, h=0.2):
    if b - a <= n: return E.seq(c, a, b)
    while True:
        try: return S.ramp(c, a, b, n, h, h)
        except ValueError: n += 2
def ph(c):
    p = [x[0] for x in E.meta(c)]; e = p.index('result'); return p.index('runup'), p.index('ball'), (p.index('field') if 'field' in p else e), e
# (clip, text lines, run-up frames, result hold, field speed-up)
M = [("adl3-mitchell3-b1", [("MISSED DAY 2 IN ADELAIDE?", 54, INK), ("STARC TO DARYL MITCHELL", 46, AUG)], 30, 34),
     ("adl3-blundell-b1", [("NESER TO TOM BLUNDELL", 54, INK), ("6 OFF 44 BALLS", 46, NZT)], 22, 30),
     ("adl3-duffy-50-b1", [("NO. 9 JACOB DUFFY ON 46", 54, INK), ("NEVER MADE A TEST FIFTY", 46, NZT)], 26, 60),
     ("adl3-duffy-63c-b1", [("FIRST TEST FIFTY, NOW 63", 54, INK), ("NZ 9 DOWN, SWEPSON BOWLS", 46, AUG)], 30, 34),
     ("adl3-renshaw2-b1", [("NZ ALL OUT FOR 384", 54, INK), ("NATHAN SMITH TO RENSHAW", 46, NZT)], 30, 30),
     ("adl3-head-65-b1", [("TRAVIS HEAD ON 59", 54, INK), ("AT HOME IN ADELAIDE", 46, AUG)], 26, 40)]
segs = []; TL = []; sfx = []
for c, txt, nrun, hold in M:
    r, b, f, e = ph(c)
    TL.append((sum(len(x) for x, _ in segs), txt))
    segs += [(rmp(c, r + 4, b, nrun) + E.seq(c, b, f), 'bat'), (rmp(c, f, e, max(18, int((e - f) / (3.0 if e - f > 100 else 1.8)))) if e > f else [], 'field'), (E.seq(c, e, e + hold), 'res')]
st = [0]; [st.append(st[-1] + len(fr)) for fr, _ in segs]
for k in range(len(M)):
    sfx += [(st[3 * k + 1] - 1, "bat", 0.25), (st[3 * k + 2] + 2, ["ooh", "groan", "applause", "groan", "ooh", "cheer"][k], 0.3)]
print(st, st[-1] + C.CARD_N, (st[-1] + C.CARD_N) / 30)
OUT = [("STUMPS: AUS 108/2", 54, INK), ("276 BEHIND", 54, NZT)]
C.build(segs, TL, "AUS v NZ, 2ND TEST, DAY 2", OUT, int(sys.argv[2]) if len(sys.argv) > 2 else 191903, "2026-12-19-adelaide-day-2", sfx,
        sheet_at=(lambda N: sorted(set([0, 15, 30] + [st[i] + d for i in range(0, len(st) - 1, 3) for d in (8, 30)] + [st[i] + 6 for i in range(1, len(st) - 1, 3)] + [st[i] + 10 for i in range(2, len(st) - 1, 3)] + [N - 2]))) if sys.argv[1:2] == ["s"] else None)
