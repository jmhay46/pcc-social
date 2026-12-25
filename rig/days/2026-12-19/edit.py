# 19 Dec: NZ's No. 9 at Adelaide (AUS v NZ 2nd Test, day 2, 18 Dec 2026). Jacob Duffy passes his Test best, reaches a maiden fifty, out for 63. No end card.
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-19")
import cut as C
C.CARD_N = 44; C.CARD_CY = 1060; S = C.S; E = C.E; INK = C.INK; NZT = (0, 105, 120); RED = E.PRED
M63 = sys.argv[3] if len(sys.argv) > 3 else "adl2-duffy-63b-b1"
def rmp(c, a, b, n, h=0.12):
    while True:
        try: return S.ramp(c, a, b, n, h, h)
        except ValueError: n += 2
def ph(c):
    p = [x[0] for x in E.meta(c)]; return p.index('runup'), p.index('ball'), p.index('field'), p.index('result')
clips = ["adl2-duffy-38-b1", "adl2-duffy-50-b1", M63]
segs = []
for j, c in enumerate(clips):
    r, b, f, e = ph(c)
    run = ([(c, r + 4)] * 0 if j == 0 else []) + rmp(c, r + 4, b, 36 if j else 22)
    segs += [(run + E.seq(c, b, f), 'bat'), ((rmp(c, f, e, 30) if e - f > 50 else E.seq(c, f, e)), 'field'), (E.seq(c, e, e + (40 if j == 2 else 44 if j == 1 else 26)), 'res')]
st = [0]; [st.append(st[-1] + len(fr)) for fr, _ in segs]
TL = [(0, [("JACOB DUFFY ON 34", 54, INK), ("HIS TEST BEST: 36", 48, NZT)]),
      (st[3], [("NEW TEST BEST: 46", 54, INK), ("FOUR SHORT OF FIFTY", 48, NZT)]),
      (st[6], [("FIRST TEST FIFTY, NOW 63", 54, INK), ("SWEPSON TO BOWL", 48, RED)])]
sfx = [(st[1] - 1, "bat", 0.25), (st[2] + 2, "cheer", 0.3), (st[4] - 1, "bat", 0.25), (st[5] + 2, "applause", 0.35),
       (st[7] - 1, "bat", 0.25), (st[8] + 2, "groan", 0.3)]
print(st, st[-1] + C.CARD_N, (st[-1] + C.CARD_N) / 30)
OUT = [("OUT FOR 63", 54, INK), ("OFF 102 BALLS", 54, NZT)]
C.build(segs, TL, "AUS v NZ, 2ND TEST, DAY 2", OUT, int(sys.argv[2]) if len(sys.argv) > 2 else 191963, "2026-12-19-adelaide-no-9", sfx,
        sheet_at=(lambda N: [0, 10, 30, st[1] - 1, st[2] + 5, st[3] + 5, st[3] + 25, st[5] + 5, st[6] + 5, st[6] + 25, st[8] + 5, st[9] + 3, st[9] + 30, N - 2]) if sys.argv[1:2] == ["s"] else None)
