# 22 Dec (Michael: "Can we now build a Day 5 video?"): day 5 at Adelaide (21 Dec 2026), NZ win by 77. Built like the day 4 recap.
# 20 Dec 2026) in 6 real moments, same build as the day 2 v2 recap (days/2026-12-19/edit2.py). No end card.
# usage: python3 edit.py s   (contact sheet)   |   python3 edit.py r [music seed]   (render)
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-19")
import cut as C
C.CARD_N = 50; C.CARD_CY = 1000; S = C.S; E = C.E; INK = C.INK; NZT = (0, 105, 120); AUG = (0, 120, 60)
def rmp(c, a, b, n, h=0.2):
    if b - a <= n: return E.seq(c, a, b)
    while True:
        try: return S.ramp(c, a, b, n, h, h)
        except ValueError: n += 2
def ph(c):
    p = [x[0] for x in E.meta(c)]; e = p.index('result'); return p.index('runup'), p.index('ball'), (p.index('field') if 'field' in p else e), e
# (clip, box lines, run-up frames, result hold). Every line is sourced (see the log); scores at each ball are staged.
M = [("adl5-head-b1", [("MISSED DAY 5 IN ADELAIDE?", 54, INK), ("AUSTRALIA CHASING 351", 46, AUG)], 30, 34),
     ("adl5-tea-b1", [("TEA: AUS 188/3", 54, INK), ("163 TO WIN IN 36 OVERS", 46, AUG)], 24, 34),
     ("adl5-green-b1", [("CAMERON GREEN ON 40", 54, INK), ("STEVE SMITH ON STRIKE", 46, AUG)], 24, 34),
     ("adl5-smith-b1", [("STEVE SMITH ON 61", 54, INK), ("FOUR BALLS LATER", 46, AUG)], 24, 30),
     ("adl5-boland-b1", [("FISHER JUST GOT INGLIS", 54, INK), ("SCOTT BOLAND IN", 46, AUG)], 24, 30),
     ("adl5-swepson-b1", [("ONE WICKET LEFT", 54, INK), ("29 BALLS TO SURVIVE", 46, AUG)], 26, 40)]
SFX = ["groan", "cheer", "groan", "groan", "groan", "groan"]
segs = []; TL = []; sfx = []
for c, txt, nrun, hold in M:
    r, b, f, e = ph(c)
    TL.append((sum(len(x) for x, _ in segs), txt))
    segs += [(rmp(c, r + 4, b, nrun) + E.seq(c, b, f), 'bat'), (rmp(c, f, e, max(18, int((e - f) / (3.0 if e - f > 100 else 1.8)))) if e > f else [], 'field'), (E.seq(c, e, e + hold), 'res')]
st = [0]; [st.append(st[-1] + len(fr)) for fr, _ in segs]
for k in range(len(M)):
    sfx += [(st[3 * k + 1] - 1, "bat", 0.25), (st[3 * k + 2] + 2, SFX[k], 0.3)]
print(st, st[-1] + C.CARD_N, (st[-1] + C.CARD_N) / 30)
OUT = [("NEW ZEALAND WIN BY 77", 54, INK), ("FIRST WIN IN AUS SINCE 2011", 46, NZT), ("NZ LEAD THE SERIES 1-0", 46, AUG)]
C.build(segs, TL, "AUS v NZ, 2ND TEST, DAY 5", OUT, int(sys.argv[2]) if len(sys.argv) > 2 else 211404, "2026-12-22-adelaide-day-5", sfx,
        sheet_at=(lambda N: sorted(set([0, 15, 30] + [st[i] + d for i in range(0, len(st) - 1, 3) for d in (8, 30)] + [st[i] + 6 for i in range(1, len(st) - 1, 3)] + [st[i] + 10 for i in range(2, len(st) - 1, 3)] + [N - 2]))) if sys.argv[1:2] == ["s"] else None)
