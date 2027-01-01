# 23 Dec 2026 (Michael: "can we make a video saying 1.1 is now live and show off the bowling and fielding").
# Two real balls bowled in 1.1 (pcc-dev 38be30d = live build 704), recorded by bowl.py: an in-swinger edged and
# caught behind; then a ball hit in the air, the fielder steered to it, caught. Launch video, so it ends on the
# full card with the web address (learnings.md, 18 Dec). The box sits in the dark band above the ground in the field view;
# in the bowling view that band is the batter strip (not the score line).
# usage: python3 edit.py s | python3 edit.py r [music seed]
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-23-v11")
import cut as C
C.CARD_N = 92; C.NOTAG_TOP = 262; S = C.S; E = C.E; INK = C.INK; GRN = (0, 110, 60); BLU = (30, 70, 160)
def rmp(c, a, b, n, h=0.2):
    if b - a <= n: return E.seq(c, a, b)
    while True:
        try: return S.ramp(c, a, b, n, h, h)
        except ValueError: n += 2
def ph(c):
    p = [(x[0] if x else None) for x in E.meta(c)]; f = {}
    [f.setdefault(v, i) for i, v in enumerate(p)]; return f
A, B = "j2-03", "j2-20"; a, b = ph(A), ph(B)
# QA round 1 (qa-review.md): bowling first; then one whole ball, bowled and fielded, with the fielder steered by the on-screen
# joystick (real pointer input, j2-20) and no throw; the box's second line steps to the result at the catch
F0 = 107   # j2-20: the field view comes up at frame 107
nF = int((b['result'] - F0) / 1.3)
# QA round 2: both balls from one match, in order (j2-03 LBW at 0.3 ov, then j2-20 at 3.2 ov), so the score runs on;
# the second ball joins just before the release so the bowling isn't shown twice in full
segs = [(E.seq(A, 4, a['result'] + 60), 'field'),
        (E.seq(B, b['nbstride'] - 14, F0), 'field'),
        (rmp(B, F0, b['result'], nF), 'bat'), (E.seq(B, b['result'], b['result'] + 44), 'res')]   # result: the game's CAUGHT! reads, the box steps away
st = [0]; [st.append(st[-1] + len(fr)) for fr, _ in segs]
TL = [(st[2], [("VERSION 1.1 IS LIVE", 54, INK), ("NOW YOU FIELD TOO", 46, BLU)]),]
sfx = [(a['result'] - 4, "cheer", 0.25), (st[2] + nF - 1, "cheer", 0.25)]
print(st, st[-1] + C.CARD_N, (st[-1] + C.CARD_N) / 30)
C.build(segs, TL, None, ("BOWL IT. FIELD IT.", "VERSION 1.1 IS LIVE NOW", GRN), int(sys.argv[2]) if len(sys.argv) > 2 else 231105, "2026-12-23-v1-1-live", sfx,
        sheet_at=(lambda N: sorted(set(list(range(0, N, 15)) + [N - 2]))) if sys.argv[1:2] == ["s"] else None)
