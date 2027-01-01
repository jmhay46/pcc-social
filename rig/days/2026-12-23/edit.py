# 23 Dec 2026: "Fastest 100 in BBL history" (Fraser-McGurk, 32 balls, Sixers v Renegades, Sydney, 22 Dec).
# Built on days/2026-12-19/cut.py (template_v9 look: one dialog box in the batting view, fixed tag, 8-frame blends,
# closing line over the dimmed last frame, no end card per the 18 Dec pivot).
# usage: python3 edit.py s   (contact sheet)   |   python3 edit.py r [music seed]   (render)
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-23")
import cut as C
C.CARD_N = 75; C.CARD_CY = 575; S = C.S; E = C.E; INK = C.INK; RED = (200, 16, 46); MAG = (205, 0, 115)
def rmp(c, a, b, n, h=0.2):
    if b - a <= n: return E.seq(c, a, b)
    while True:
        try: return S.ramp(c, a, b, n, h, h)
        except ValueError: n += 2
def ph(c):
    p = [x[0] for x in E.meta(c)]; e = p.index('result'); return p.index('runup'), p.index('ball'), (p.index('field') if 'field' in p else e), e
# (clip, box lines, frames before the run-up, result hold). Lines are sourced (ESPN, Yahoo/Willow); scores at each ball are staged.
M = [("jfm-50b-b1", [("FASTEST 100 IN BBL HISTORY", 50, INK), ("FRASER-McGURK, LAST NIGHT", 46, RED)], 0, 30, 1.6),
     ("jfm-72b-b1", [("OLD RECORD: 39 BALLS", 54, INK), ("STOOD FOR 12 YEARS", 46, RED)], 0, 28, 1.0),
     ("jfm-100-b1", [("31 BALLS FACED", 54, INK), ("100 NEXT BALL BEATS IT BY 7", 46, RED)], 4, 48, 1.0)]
segs = []; TL = []; sfx = []
for c, txt, pre, hold, sp in M:
    r, b, f, e = ph(c)
    TL.append((sum(len(x) for x, _ in segs), txt))
    segs += [(rmp(c, r - pre, b, int((b - r + pre) / sp)) + E.seq(c, b, f), 'bat'), (rmp(c, f, e, 30), 'field'), (E.seq(c, e, e + hold), 'res')]
st = [0]; [st.append(st[-1] + len(fr)) for fr, _ in segs]
for k in range(len(M)):
    sfx += [(st[3 * k + 1] - 1, "bat", 0.25), (st[3 * k + 2] + 2, "cheer", 0.3)]
print(st, st[-1] + C.CARD_N, (st[-1] + C.CARD_N) / 30)
OUT = [("100 OFF 32 BALLS", 54, INK), ("NEW BBL RECORD", 46, RED), ("FINISHED ON 136 OFF 50", 46, MAG)]
C.build(segs, TL, "BBL: SIXERS v RENEGADES, 22 DEC", OUT, int(sys.argv[2]) if len(sys.argv) > 2 else 231553, "2026-12-23-fastest-bbl-100", sfx,
        sheet_at=(lambda N: sorted(set([0, 15, 30, 45, 60] + [st[i] + d for i in range(0, len(st) - 1, 3) for d in (8, 40, 66)] + [st[i] + 10 for i in range(1, len(st) - 1, 3)] + [st[i] + 10 for i in range(2, len(st) - 1, 3)] + [N - 2]))) if sys.argv[1:2] == ["s"] else None)
