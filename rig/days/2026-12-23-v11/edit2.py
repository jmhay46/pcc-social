# 23 Dec, Michael on the first cut: "the clips are good, but can we edit to be more exciting announcement of v1.1 - the
# bowling and fielding update". Same real 1.1 clips (bowl.py), cut as an announcement: an opening card, quick bowling
# wickets from the release on, the joystick catch, the launch card.
# usage: python3 edit2.py s | python3 edit2.py r [music seed]
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-23-v11")
import cut as C
C.CARD_N = 84; C.NOTAG_TOP = 262; S = C.S; E = C.E; INK = C.INK; GRN = (0, 110, 60); BLU = (30, 70, 160); RED = (180, 30, 40)
C.INTRO = [("VERSION 1.1", 110, RED), ("THE BOWLING AND", 62, INK), ("FIELDING UPDATE", 62, INK)]; C.INTRO_CY = 960
def rmp(c, a, b, n, h=0.2):
    if b - a <= n: return E.seq(c, a, b)
    while True:
        try: return S.ramp(c, a, b, n, h, h)
        except ValueError: n += 2
def ph(c):
    p = [(x[0] if x else None) for x in E.meta(c)]; f = {}
    [f.setdefault(v, i) for i, v in enumerate(p)]; return f
L, K, B = "j2-03", "p2-17", "j2-20"; l, k, b = ph(L), ph(K), ph(B)
F0 = 107; nF = int((b['result'] - F0) / 1.5)
segs = [(E.seq("j3-16", 0, 1) * 48, "intro"),                                                   # 1.3 s opening card
        (E.seq(L, l['nbstride'] - 16, l['result'] + 34), 'field'),                      # LBW, from the release bar
        (E.seq(K, k['nbstride'] - 16, k['result'] + 34), 'field'),                      # caught behind, slower in-swinger
        (E.seq(B, b['nbstride'] - 12, F0), 'field'),                                    # the fielding ball, from the release
        (rmp(B, F0, b['result'], nF), 'bat'), (E.seq(B, b['result'], b['result'] + 40), 'res')]
st = [0]; [st.append(st[-1] + len(fr)) for fr, _ in segs]
TL = [(st[4], [("NOW YOU FIELD TOO", 54, INK), ("STEER HIM TO IT", 46, BLU)])]
hitL = st[1] + (l['result'] - l['nbstride'] + 16); hitK = st[2] + (k['result'] - k['nbstride'] + 16)
sfx = [(hitL - 2, "cheer", 0.3), (hitK - 2, "cheer", 0.3), (st[5] - 1, "cheer", 0.3)]
print(st, st[-1] + C.CARD_N, (st[-1] + C.CARD_N) / 30)
C.build(segs, TL, None, ("BOWL IT. FIELD IT.", "VERSION 1.1 IS LIVE NOW", GRN), int(sys.argv[2]) if len(sys.argv) > 2 else 231214, "2026-12-23-v1-1-live-b", sfx,
        sheet_at=(lambda N: sorted(set(list(range(0, N, 15)) + [N - 2]))) if sys.argv[1:2] == ["s"] else None)
