# 22 Dec: India v Sri Lanka, 1st T20I (Rajkot) prediction. sim.js plays it 100 times in the game's own quick sim; the
# five balls here are recreated from the most typical of those games (game 3). usage: edit.py s | r
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-19")
import cut as C
C.CARD_N = 75; C.CARD_CY = 960; S = C.S; E = C.E; INK = C.INK; IN = (30, 90, 190); SLC = (160, 90, 0)
def rmp(c, a, b, n, h=0.2):
    if b - a <= n: return E.seq(c, a, b)
    while True:
        try: return S.ramp(c, a, b, n, h, h)
        except ValueError: n += 2
def ph(c):
    p = [x[0] for x in E.meta(c)]; e = p.index('result'); return p.index('ball'), p.index('field'), e
M = [("nissanka", [("WE SIMMED INDIA v SRI LANKA", 54, INK), ("HERE'S WHAT HAPPENED", 46, IN)], 40, 30, "groan"),
     ("soorya", [("INDIA CHASING 166", 54, INK), ("SOORYAVANSHI'S FIRST BALL", 46, IN)], 22, 30, "six"),
     ("abhishek", [("ABHISHEK SHARMA ON 44", 54, INK), ("INDIA 71/0", 46, IN)], 22, 62, "six"),
     ("tilak", [("INDIA NEED 31 OFF 22", 54, INK), ("SHANAKA TO TILAK VARMA", 46, SLC)], 22, 32, "groan"),
     ("lastball", [("SCORES LEVEL", 54, INK), ("LAST BALL OF THE MATCH", 46, C.E.PRED)], 34, 34, "cheer")]
segs = []; TL = []; sfx = []
for k, (s, txt, lead, hold, fx) in enumerate(M):
    c = f"rjk-{s}-b1"; b, f, e = ph(c); n0 = sum(len(x) for x, _ in segs)
    TL.append((n0 - (90 if k == 0 else 0), txt))
    segs += [(E.seq(c, b - lead, f), 'bat'), (rmp(c, f, e, 60 if s == "lastball" else max(18, int((e - f) / 1.8))), 'field'), (E.seq(c, e, e + hold), 'res')]
    n1 = n0 + len(segs[-3][0]); sfx += [(n1 - 1, "bat", 0.25), (n1 + len(segs[-2][0]) + 2, fx, 0.3)]
N = sum(len(x) for x, _ in segs) + C.CARD_N; print(N, N / 30)
OUT = [("INDIA WIN BY 5 WICKETS", 66, IN), ("SL 165/5, IND 166/5", 54, SLC), ("WHO WINS TONIGHT?", 60, INK)]
st = [0]; [st.append(st[-1] + len(x)) for x, _ in segs]
C.build(segs, TL, "IND v SL, 1ST T20, RAJKOT", OUT, 221370, "2026-12-22-indsl-t20-prediction", sfx,
        sheet_at=(lambda N: sorted(set([0, 20] + [st[i] + 25 for i in range(3, len(st) - 1, 3)] + [st[i] + 12 for i in range(2, len(st) - 1, 3)] + [st[8] + 50, N - 40, N - 2]))) if sys.argv[1] == "s" else None)
