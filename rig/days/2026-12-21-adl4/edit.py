# 21 Dec (Michael: "Can we make a Missed Day 4 of AU vs NZ test video"): day 4 at Adelaide (AUS v NZ 2nd Test,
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
M = [("adl4-latham-b1", [("MISSED DAY 4 IN ADELAIDE?", 54, INK), ("FIRST BALL OF THE DAY", 46, AUG)], 30, 34),
     ("adl4-ravindra-b1", [("RACHIN RAVINDRA ON 29", 54, INK), ("BOLAND, JUST AFTER LUNCH", 46, AUG)], 24, 30),
     ("adl4-conway-b1", [("DEVON CONWAY ON 86", 54, INK), ("CAMERON GREEN TO BOWL", 46, AUG)], 24, 30),
     ("adl4-mitchell-b1", [("STARC AND CAREY OFF HURT", 54, INK), ("SUBS IN THE FIELD", 46, AUG)], 24, 34),
     ("adl4-phillips-six-b1", [("GLENN PHILLIPS ATTACKS", 54, INK), ("FIFTY UP", 46, NZT)], 24, 40),
     ("adl4-phillips-out-b1", [("GLENN PHILLIPS ON 65", 54, INK), ("NESER TO BOWL", 46, AUG)], 26, 34)]
SFX = ["groan", "groan", "groan", "ooh", "cheer", "groan"]
segs = []; TL = []; sfx = []
for c, txt, nrun, hold in M:
    r, b, f, e = ph(c)
    TL.append((sum(len(x) for x, _ in segs), txt))
    segs += [(rmp(c, r + 4, b, nrun) + E.seq(c, b, f), 'bat'), (rmp(c, f, e, max(18, int((e - f) / (3.0 if e - f > 100 else 1.8)))) if e > f else [], 'field'), (E.seq(c, e, e + hold), 'res')]
st = [0]; [st.append(st[-1] + len(fr)) for fr, _ in segs]
for k in range(len(M)):
    sfx += [(st[3 * k + 1] - 1, "bat", 0.25), (st[3 * k + 2] + 2, SFX[k], 0.3)]
print(st, st[-1] + C.CARD_N, (st[-1] + C.CARD_N) / 30)
OUT = [("NZ DECLARE, SET 351", 54, INK), ("STUMPS: AUS 9/0", 54, INK), ("342 TO WIN ON DAY 5", 46, NZT)]
C.build(segs, TL, "AUS v NZ, 2ND TEST, DAY 4", OUT, int(sys.argv[2]) if len(sys.argv) > 2 else 211404, "2026-12-21-adelaide-day-4", sfx,
        sheet_at=(lambda N: sorted(set([0, 15, 30] + [st[i] + d for i in range(0, len(st) - 1, 3) for d in (8, 30)] + [st[i] + 6 for i in range(1, len(st) - 1, 3)] + [st[i] + 10 for i in range(2, len(st) - 1, 3)] + [N - 2]))) if sys.argv[1:2] == ["s"] else None)
