# 13 Dec. a: India v Sri Lanka 2024 tie (1 to win, 2 wickets in 2 balls) before tonight's 1st ODI in Vizag.
#          b: Perth day 5 wicket, then Tour 1 pick-a-side with the real side counts (AUS 35, NZ 10 at 11:50 Sydney).
# Scenes: indsl-tie-b1/b2, perth-d5-wicket; tour screens: days/2026-12-13/rec_tour.py.
import sys, os
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import edit as E, music as M, style as S
OUT = "/home/claude/pcc-social/videos/"; CX = E.W / 2
CREAM = (250, 246, 232); DARK = (24, 24, 28); WHITE = (255, 255, 255)
def same(ps):
    w = max(E.pill(t, s, **kw).width for t, s, kw in ps) - 24
    return [E.pill(t, s, minw=w, **kw) for t, s, kw in ps]
def stack(im, pills, j, y):
    h = sum(p.height for p in pills) + 14 * (len(pills) - 1); yy = y - h / 2
    for p in pills: E.paste(im, p, CX, yy + p.height / 2, E.pop(j)); yy += p.height + 14
which = sys.argv[1]
if which == "a":
    name = "2026-12-13-a-indsl-tie"
    c1, c2 = "indsl-tie-b1-b1", "indsl-tie-b2-b1"
    f1 = E.seq(c1, 133, 262); f2 = E.seq(c2, 128, 312)
    r1, r2 = 182 - 133, 180 - 128
    T = [ (f1, [(0, r1 + 4, [E.pill("COLOMBO, 2024", 54, bg=CREAM)], 1000), (0, r1 + 4, same([("INDIA NEED 1", 100, {}), ("2 WICKETS LEFT", 80, {})]), 1260),
                (r1 + 4, len(f1), same([("DUBE GONE", 100, dict(fg=WHITE, bg=DARK)), ("1 WICKET LEFT", 80, dict(fg=WHITE, bg=DARK))]), 1260)]),
          (f2, [(0, r2 + 4, same([("LAST MAN IN", 100, {}), ("STILL 1 TO WIN", 80, {})]), 1260),
                (r2 + 4, r2 + 70, same([("ALL OUT", 100, dict(fg=WHITE, bg=DARK)), ("FOR 230", 100, dict(fg=WHITE, bg=DARK))]), 1260),
                (r2 + 70, len(f2), same([("MATCH TIED", 120, dict(fg=WHITE, bg=DARK))]), 1260),
                (r2 + 100, len(f2), [E.pill("THEY PLAY AGAIN TONIGHT", 54, bg=CREAM)], 1420)]) ]
    SFX = [(0, r1 - 6, "bat", 0.0), (0, r1, "stumps", 0.4), (0, r1 + 3, "ooh", 0.35), (1, r2, "stumps", 0.4), (1, r2 + 4, "cheer", 0.35)]
    cta = "THEY PLAY AGAIN TONIGHT"
    fmt = "story moment (recreation)"; mood = "fast"
else:
    name = "2026-12-13-b-pick-a-side"
    c1, c2 = "perth-d5-wicket-b1", "tour-pick"
    f1 = E.seq(c1, 140, 285); f2 = E.seq(c2, 0, 186)
    r1 = 187 - 140
    T = [ (f1, [(0, len(f1), [E.pill("DAY 5, PERTH", 54, bg=CREAM)], 1000),
                (0, len(f1), same([("NZ'S FIRST TEST WIN", 76, {}), ("OVER AUSTRALIA", 76, {}), ("SINCE 2011?", 76, {})]), 1290)]),
          (f2, [(6, 96, same([("IN OUR GAME", 64, dict(bg=CREAM)), ("AUSTRALIA 35", 96, dict(fg=(31, 106, 58), bg=(242, 205, 85))), ("NEW ZEALAND 10", 96, dict(fg=WHITE, bg=DARK))]), 520),
                (96, len(f2), same([("WHICH SIDE", 100, {}), ("ARE YOU ON?", 100, {})]), 1230)]) ]
    SFX = [(0, r1, "stumps", 0.4), (0, r1 + 4, "cheer", 0.3)]
    cta = "PICK YOUR SIDE"
    fmt = "question (genuinely open)"; mood = "fast"
st = S.pick(name, fmt, ending=("none" if which == "a" else "stamp"))
TR = 10; tr = S.TRANSITIONS[st["transition"]]
end = S.ENDINGS[st["ending"]](cta=cta)
fa, fb = T[0][0], T[1][0]; N0 = len(fa) + len(fb); N = N0 + end.n
def seg(si, k):
    fs, tx = T[si]; k = max(0, min(k, len(fs) - 1)); im = E.fr(*fs[k])
    for a, b, pl, y in tx:
        if a <= k < b: stack(im, pl, k - a, y)
    return im
last = [None]
def draw(i):
    if i >= N0:
        if last[0] is None: last[0] = seg(1, len(fb) - 1)
        return end.frame(i - N0, last[0])
    si = 1 if i >= len(fa) else 0; k = i - (len(fa) if si else 0); im = seg(si, k)
    if si == 1 and k < TR: im = tr(seg(0, len(fa) - 1), im, (k + 1) / TR)
    return im
if len(sys.argv) > 2:
    E.sheet(N, draw, [2, 30, r1 + 8, len(fa) - 2, len(fa) + 12, len(fa) + 60, len(fa) + 110, N0 - 4, N - 30, N - 2], f"/tmp/{which}_sheet.png"); print(N, N / 30)
else:
    path, info = M.pick(name, mood)
    print("music", info)
    mix = E.Mix(N); E.music_bed(mix, path, N, vol=0.6)
    for si, k, nm, g in SFX:
        p = M.sfx(nm)
        if g and os.path.exists(p): mix.put(E.load_wav(p), (len(fa) if si else 0) + k, g)
    E.render(OUT + name + ".mp4", N, draw, mix)
