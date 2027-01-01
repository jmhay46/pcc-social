# 12 Dec ad (Michael): "The cricket game you play between overs". AUS v NZ: stumps fly (bowling), then three
# batting moments (Heed four, Rachin six, Claytun six), end stamp with the web address. No dot/dash separators.
import sys, os
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import edit as E, music as M, style as S
NAME = "2026-12-12-ad-between-overs"; OUT = "/tmp/run/"; CX = E.W / 2
CREAM = (250, 246, 232); PREV = len(sys.argv) > 1
def ph(c): return [x[0] if x else None for x in E.meta(c)]
def fit(c, a, b, n, **kw):
    while True:
        try: return S.ramp(c, a, b, n, **kw)
        except ValueError: n += 1
def ball(c, runup=20, field=28, hold=26):
    p = ph(c); b = p.index("ball"); a = b - runup; f = p.index("field"); r = E.result_frame(c)
    fs = E.seq(c, a, b) + E.seq(c, b, f); hit = len(fs)
    fs += fit(c, f, r, field, hold_start=0.15, hold_end=0.1); k = len(fs)
    fs += E.seq(c, r, min(r + hold, len(p))); return fs, hit, k
HEAD = E.pill("THE CRICKET GAME YOU PLAY BETWEEN OVERS", 66)
segs = []
rb = E.result_frame("ad-bowl-6"); fb = E.seq("ad-bowl-6", 50, rb + 40); kb = rb - 50
segs.append((fb, [(0, len(fb))], [(kb, "stumps", 0.6), (kb + 3, "cheer", 0.35)]))
for c, hold, ru in (("ad-four-heed-b1", 20, 16), ("ad-six-rachin-b1", 20, 6), ("ad-six-claytun-b1", 40, 16)):
    f, hit, k = ball(c, runup=ru, hold=hold)
    segs.append((f, [(0, len(f))], [(hit - 1, "bat", 0.6), (k, "six" if "six" in c else "cheer", 0.35 if "six" in c else 0.4)]))
end = S.Stamp(cta="Free in your browser\nNo download")
WP = 6; T = S.TRANSITIONS["push"]
fl = []; sounds = []
for si, (frs, ov, sfx) in enumerate(segs):
    if si: fl += [("w", fl[-1][1], frs[0], j, si) for j in range(WP)]
    base = len(fl); fl += [("v", x, si, j) for j, x in enumerate(frs)]
    sounds += [(base + k, s_, v) for k, s_, v in sfx]
n_v = len(fl); fl += [("e", None, j) for j in range(end.n)]
G = {}
def head(im, j): E.paste(im, HEAD, CX, 1250, E.pop(j)); return im
def draw(i):
    f = fl[i]
    if f[0] == "v":
        _, x, si, j = f; im = E.fr(*x)
        for a, b in segs[si][1]:
            if a <= j < b: head(im, 99)
        return im
    if f[0] == "w":
        im = T(E.fr(*f[1]), E.fr(*f[2]), (f[3] + 1) / WP); return head(im, 99)
    if "l" not in G: G["l"] = draw(n_v - 1)
    return end.frame(f[2], G["l"])
n = len(fl); os.makedirs(OUT, exist_ok=True)
E.sheet(n, draw, list(range(0, n, max(1, n // 23)))[:23] + [n - 1], f"{OUT}{NAME}-preview.png")
print("frames", n, round(n / 30, 1))
if PREV: sys.exit()
track, info = M.pick(NAME, "fast", prefer="chip")
mix = E.Mix(n); E.music_bed(mix, track, n, vol=0.6)
for k, s_, v in sounds: mix.put(E.load_wav(M.sfx(s_)), k, v)
E.render(OUT + NAME + ".mp4", n, draw, mix); print("TRACK", info.get("name"))
