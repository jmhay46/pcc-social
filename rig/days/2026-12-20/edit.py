# 20 Dec: day 3 at the Wanderers (SA v ENG 1st Test, 19 Dec 2026) in 6 real moments. No end card (18 Dec pivot).
# Script v2 (scripts.md), reviewed. Baker's over is one ball (ball 6) here: the two-ball take played differently drawn, see the log. Box hidden on the game's field view; 8-frame blends; closing line over the dimmed last frame.
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-20")
import cut as C
C.CARD_N = 44; C.CARD_CY = 365; S = C.S; E = C.E; INK = C.INK; SAG = (0, 122, 77); ENG = (200, 16, 46)
def rmp(c, a, b, n, h=0.2):
    if b - a <= n: return E.seq(c, a, b)
    while True:
        try: return S.ramp(c, a, b, n, h, h)
        except ValueError: n += 2
def ph(c):
    p = [x[0] for x in E.meta(c)]; e = p.index('result'); return p.index('runup'), p.index('ball'), (p.index('field') if 'field' in p else e), e
# (clip, box lines, run-up frames, result hold)
M = [("wan3-root-100-b1", [("ROOT IS ONE HIT", 54, INK), ("FROM HUNDRED NO. 42", 46, ENG)], 26, 72),
     ("wan3-markram-b1", [("SA NEED 551", 54, INK), ("RECORD CHASE: 418", 46, SAG)], 30, 32),
     ("wan3-hamza-b1", [("HAMZA ON 25", 54, INK), ("DAN LAWRENCE TO BOWL", 46, ENG)], 28, 32),
     ("wan3-ackerman-ball6-b1", [("SONNY BAKER'S OVER", 54, INK), ("4 4 4 4 4", 46, SAG)], 28, 34),
     (__import__("os").environ.get("TON", "wan3-ackerman-100-b1"), [("ACKERMAN IN THE 90s", 54, INK), ("CHASING 551", 46, SAG)], 26, 84)]
SFX = ["applause", "ooh", "groan", "cheer", "applause"]
segs = []; TL = []; sfx = []
for c, txt, nrun, hold in M:
    r, b, f, e = ph(c)
    TL.append((sum(len(x) for x, _ in segs), txt))
    segs += [(rmp(c, r + 4, b, nrun) + E.seq(c, b, f), 'bat'), (rmp(c, f, e, max(16, int((e - f) / 4.5))) if e > f else [], 'field'), (E.seq(c, e, e + hold), 'res')]
st = [0]; [st.append(st[-1] + len(fr)) for fr, _ in segs]
for k in range(len(M)):
    sfx += [(st[3 * k + 1] - 1, "bat", 0.25), (st[3 * k + 2] + 2, SFX[k], 0.3)]
print(st, st[-1] + C.CARD_N, (st[-1] + C.CARD_N) / 30)
OUT = [("STUMPS: SA 160/2", 54, INK), ("NEED 391 MORE", 54, SAG)]
C.build(segs, TL, "SA v ENG, 1ST TEST, DAY 3", OUT, int(sys.argv[2]) if len(sys.argv) > 2 else 201203, "2026-12-20-wanderers-day-3", sfx,
        sheet_at=(lambda N: sorted(set([0, 15, 30] + [st[i] + d for i in range(0, len(st) - 1, 3) for d in (8, 30)] + [st[i] + 6 for i in range(1, len(st) - 1, 3)] + [st[i] + 10 for i in range(2, len(st) - 1, 3)] + [N - 2]))) if sys.argv[1:2] == ["s"] else None)
