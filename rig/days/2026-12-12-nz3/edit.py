# 12 Dec (Michael): NZ batting on and on in Perth; Australia take the third new ball (over 161, day four).
# "Who's the little brother now?" Scene: rig/scenes/nz-third-new-ball.json (two sixes off the new ball).
import sys, os, json
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import edit as E, music as M, style as S
OUT = "/home/claude/pcc-social/videos/"; CX = E.W / 2; name = "2026-12-12-e-nz-third-new-ball"
CREAM = (250, 246, 232); NZB = (24, 24, 28); WHITE = (255, 255, 255)
def ph(c): return [x[0] for x in E.meta(c)]
def fit(c, a, b, n, **kw):
    while True:
        try: return S.ramp(c, a, b, n, **kw)
        except ValueError: n += 1
def ball(c, runup, field, hold):
    p = ph(c); a = p.index("runup"); b = p.index("ball"); r = E.result_frame(c); f = p.index("field")
    a = max(a, b - runup)
    fs = E.seq(c, a, b) + E.seq(c, b, f) + fit(c, f, r, field, hold_start=0.15, hold_end=0.1)
    k = len(fs); fs += E.seq(c, r, min(r + hold, len(p)))
    return fs, k, (b - a)
def same(ps):
    w = max(E.pill(t, s, **kw).width for t, s, kw in ps) - 24
    return [E.pill(t, s, minw=w, **kw) for t, s, kw in ps]
def stack(im, pills, j, y):
    h = sum(p.height for p in pills) + 14 * (len(pills) - 1); yy = y - h / 2
    for p in pills: E.paste(im, p, CX, yy + p.height / 2, E.pop(j)); yy += p.height + 14
f1, k1, c1 = ball("nz-third-new-ball-b1", 30, 36, 44)
f2, k2, c2 = ball("nz-third-new-ball-b2", 46, 34, 78)
Q = same([("WHO'S THE LITTLE", 92, {}), ("BROTHER NOW?", 92, {})])
NB = same([("OVER 161", 64, dict(bg=CREAM)), ("AUSTRALIA TAKE THE", 70, {}), ("3RD NEW BALL", 104, {})])
F = [E.pill("FIRST TIME AT HOME IN THE 2020s", 50, bg=CREAM)]
R = same([("3RD NEW BALL?", 92, dict(fg=WHITE, bg=NZB)), ("SAME RESULT.", 92, dict(fg=WHITE, bg=NZB))])
segs = [(f1, [(0, len(f1), Q, 1240)], [(c1 + 14, "bat", 0.5), (k1, "six", 0.3), (k1 + 3, "cheer", 0.35)]),
        (f2, [(0, k2 - 6, NB, 1180), (10, k2 - 6, F, 1432), (k2 + 3, len(f2), R, 1200)], [(c2 + 16, "bat", 0.5), (k2, "six", 0.3), (k2 + 3, "cheer", 0.35)])]
TR = 8; starts = [0, len(f1)]; N = len(f1) + len(f2); rib = S.Ribbon()
def seg(si, k):
    fs, tx, _ = segs[si]; k = max(0, min(k, len(fs) - 1)); im = E.fr(*fs[k])
    for a, b, pl, y in tx:
        if a <= k < b: stack(im, pl, k - a, y)
    return im
def draw(i):
    si = 1 if i >= starts[1] else 0; k = i - starts[si]; im = seg(si, k)
    if si == 1 and k < TR: im = S.push(seg(0, len(f1) - 1), im, (k + 1) / TR)
    if i >= N - 60: rib.overlay(im, i - (N - 60))
    return im
if len(sys.argv) > 1:
    E.sheet(N, draw, [2, 40, k1 + 6, len(f1) - 3, starts[1] + 12, starts[1] + 40, starts[1] + k2 - 10, starts[1] + k2 + 10, N - 30, N - 2], "/tmp/v22/out/nz_sheet.png"); print(N, N / 30)
else:
    path = M.game_tracks()["game-10"]["path"]   # 138 bpm, soft (pick() first chose it; kept on the re-render)
    mix = E.Mix(N); E.music_bed(mix, path, N, vol=0.6)
    for si, (fs, tx, sf) in enumerate(segs):
        for k, nm, g in sf:
            p = M.sfx(nm)
            if os.path.exists(p): mix.put(E.load_wav(p), starts[si] + k, g)
    E.render(OUT + name + ".mp4", N, draw, mix)
