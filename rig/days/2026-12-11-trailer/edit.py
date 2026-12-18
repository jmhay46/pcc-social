import os; os.environ.setdefault("PCC_PUBLIC", "/home/claude/pcc-main/public/")
# Trailer, 11 Dec 2026: all footage recorded from the LIVE build (pcc-main, build 390).
# Six (IND v ENG exhibition) -> four (WI v SA) -> bowled (SA bowling to ENG) -> kit bag EPIC then LEGENDARY ->
# career at the Outer Space legendary stadium with the Rainbow trail -> Road to Glory prologue -> end card.
import sys, os
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import edit as E, music as M, style as S
from PIL import Image
NAME = "2026-12-11-trailer-live"
OUT = "/home/claude/pcc-social/videos/"
CX = E.W / 2; LOW = 1385; WP = 10
GOLD, BLUE = E.GOLD, (110, 210, 255)

def R_(c, a, b, n, h0=0.25, h1=0.25):
    while True:
        try: return S.ramp(c, a, b, n, h0, h1)
        except ValueError: n += 2
def ph(c): return [x[0] if x else None for x in E.meta(c)]
def first(c, p): return ph(c).index(p)

# (frames, caption, popup at source frame, popup image, zoom)
segs = []
c = "six_ind"; r = E.result_frame(c)
segs.append((R_(c, first(c, "ball") - 22, r + 26, 78, 0.3, 0.2), "SMASH SIXES", (c, r, "+6"), None))
c = "wi4"; r = E.result_frame(c)
segs.append((R_(c, first(c, "ball") - 14, r + 22, 66, 0.3, 0.2), "FIND THE GAPS", (c, r, "+4"), None))
c = "bowl_w"
if os.path.exists(E.CLIPS + c + "/meta.json"):
    m = E.meta(c); rr = next(i for i, x in enumerate(m) if x and x[0] == "result")
    st0 = next(i for i, x in enumerate(m) if x and x[0] == "runup")
    segs.append((R_(c, st0, min(rr + 40, len(m) - 1), 78, 0.2, 0.35), "THEN BOWL THEM OUT", None, None))
segs.append((R_("kit_epic", 9, 228, 64, 0.06, 0.3), "OPEN KIT BAGS", None, None))
KL = "kit_leg2" if os.path.exists(E.CLIPS + "kit_leg2/meta.json") else "kit_L0"
segs.append((R_(KL, 0, 236, 74, 0.05, 0.32), "GO FOR LEGENDARY", None, None))
c = "space4"; r = E.result_frame(c)
segs.append((R_(c, first(c, "ball") - 18, r + 24, 74, 0.3, 0.2), "PLAY IN OUTER SPACE", (c, r, "+4"), None))
segs.append((R_("story1", 12, 196, 84, 0.35, 0.2), "LIVE THE STORY", None, None))

st = None
T = S.TRANSITIONS["pixel"]; end = S.ENDINGS["card"](cta=None)
fl = []
for si, (frames, cap, popd, z) in enumerate(segs):
    if si:
        for j in range(WP): fl.append(("w", segs[si - 1][0][-1], frames[0], j, si - 1, si))
    for j, x in enumerate(frames): fl.append(("v", x, si, j))
n_v = len(fl); last = fl[-1][1]
for j in range(end.n): fl.append(("e", j))
N = len(fl)

CAPS = [E.pill(s[1], 84) for s in segs]
POP = {"+6": E.ptxt("+6", 240, GOLD, 16), "+4": E.ptxt("+4", 240, BLUE, 16)}
TITLE = E.pill("PIXEL CRICKET CLUB", 62, bg=(250, 246, 232))

def base(x, si, j=None):
    im = E.fr(*x)
    z = segs[si][3]
    if z: im = E.zoom(im, z, E.W / 2, 1050)
    if j is not None:
        y = {"OPEN KIT BAGS": 1428, "GO FOR LEGENDARY": 1428, "LIVE THE STORY": 330}.get(segs[si][1], LOW)
        E.paste(im, CAPS[si], CX, y, E.pop(j))
        p = segs[si][2]
        if p and x[1] >= p[1]:
            d = int(x[1] - p[1])
            if d < 40: E.paste(im, POP[p[2]], CX, 1060, E.pop(d))
        if si == 0 and j < 66: E.paste(im, TITLE, CX, 560, 1.0)
    return im

cache = {}
def draw(i):
    f = fl[i]
    if f[0] == "v": return base(f[1], f[2], f[3])
    if f[0] == "w": return T(base(f[1], f[4]), base(f[2], f[5]), (f[3] + 1) / WP)
    if "l" not in cache: cache["l"] = base(last, len(segs) - 1)
    return end.frame(f[1], cache["l"])

def at(si, src):  # output index where segment si first reaches source frame src
    return next(i for i, f in enumerate(fl) if f[0] == "v" and f[2] == si and f[1][1] >= src)

sfx = []
names = [s[1] for s in segs]
for si, c in [(0, "six_ind"), (1, "wi4"), (names.index("PLAY IN OUTER SPACE"), "space4")]:
    sfx.append((at(si, first(c, "field")) - 1, "bat", 0.8))
    rr = E.result_frame(c); sfx.append((at(si, rr), "six" if c == "six_ind" else "cheer", 0.6))
if "THEN BOWL THEM OUT" in names:
    si = names.index("THEN BOWL THEM OUT"); m = E.meta("bowl_w")
    rr = next(i for i, x in enumerate(m) if x and x[0] == "result"); sfx.append((at(si, rr) - 4, "stumps", 0.8))
si = names.index("GO FOR LEGENDARY"); sfx.append((at(si, 215), "cheer", 0.5))

if __name__ == "__main__":
    if sys.argv[1:] == ["sheet"]:
        E.sheet(N, draw, list(range(0, N, max(1, N // 23)))[:23] + [N - 1], f"/home/claude/pcc-social/rig/days/2026-12-11-trailer/sheet.png")
        print("frames", N, [len(s[0]) for s in segs])
    else:
        st = {"transition": "pixel", "ending": "card"}; mix = E.Mix(N)
        track, info = M.pick(NAME, mood="fast")
        E.music_bed(mix, track, N, vol=0.55)
        for a, s, v in sfx: mix.put(E.load_wav(M.sfx(s)), a, v)
        E.render(OUT + NAME + ".mp4", N, draw, mix)
        print("STYLE", st, "TRACK", info["name"], "frames", N)
