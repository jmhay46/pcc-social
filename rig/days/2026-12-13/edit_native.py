# 13 Dec, v2 (Michael: "looks very AI created based on the text boxes and transitions").
# Same footage as edit.py, cut like a person would in the TikTok editor: hard cuts between deliveries, plain
# outlined text (edit.native), no pop-ins, no stacked boxes, no end card. Ends on the payoff.
import sys, os
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import edit as E, music as M
OUT = "/home/claude/pcc-social/videos/"; CX = E.W / 2; Y = 520
which = sys.argv[1]
if which == "a":
    name = "2026-12-13-a2-indsl-tie"; mus = "game-18"
    f1 = E.seq("indsl-tie-b1-b1", 133, 240); f2 = E.seq("indsl-tie-b2-b1", 128, 312)
    r1, r2 = 182 - 133, 180 - 128
    T = [(f1, [(0, r1 + 3, "India v Sri Lanka, 2024\\nIndia need 1. Two wickets left."), (r1 + 3, len(f1), "Dube's gone.\\nStill need 1.")]),
         (f2, [(0, r2 + 3, "Last man in."), (r2 + 3, r2 + 50, "All out for 230."), (r2 + 50, len(f2), "All out for 230.\\nTied. They play again tonight.")])]
    SFX = [(0, r1, "stumps", 0.4), (0, r1 + 3, "ooh", 0.3), (1, r2, "stumps", 0.4), (1, r2 + 4, "cheer", 0.3)]
else:
    name = "2026-12-13-b2-pick-a-side"; mus = "game-17"
    f1 = E.seq("perth-d5-wicket-b1", 140, 262); f2 = E.seq("tour-pick", 0, 186)
    r1 = 187 - 140
    T = [(f1, [(0, len(f1), "Day 5 in Perth.\\nCan NZ beat Australia for the first time since 2011?")]),
         (f2, [(0, 96, "Our game picked sides too.\\nAustralia 35, New Zealand 10."), (96, len(f2), "Which side are you on?")])]
    SFX = [(0, r1, "stumps", 0.4), (0, r1 + 4, "cheer", 0.3)]
fa, fb = T[0][0], T[1][0]; N = len(fa) + len(fb)
cache = {}
def txt(t):
    if t not in cache: cache[t] = E.native(t.replace("\\\\n", "\\n"))
    return cache[t]
def draw(i):
    si = 1 if i >= len(fa) else 0; k = i - (len(fa) if si else 0); fs, tx = T[si]
    im = E.fr(*fs[min(k, len(fs) - 1)])
    for a, b, t in tx:
        if a <= k < b: o = txt(t); E.paste(im, o, CX, Y + o.height / 2)
    return im
if len(sys.argv) > 2:
    E.sheet(N, draw, [2, 40, r1 + 6, len(fa) - 2, len(fa) + 10, len(fa) + 60, len(fa) + 110, N - 2], f"/tmp/{which}2_sheet.png"); print(N, N / 30)
else:
    path = M.game_tracks()[mus]["path"]
    mix = E.Mix(N); E.music_bed(mix, path, N, vol=0.6)
    for si, k, nm, g in SFX:
        p = M.sfx(nm)
        if os.path.exists(p): mix.put(E.load_wav(p), (len(fa) if si else 0) + k, g)
    E.render(OUT + name + ".mp4", N, draw, mix)
