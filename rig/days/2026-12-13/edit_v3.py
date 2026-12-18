# 13 Dec v3 (Michael 11:54: music too chill, more call to action, Tour video shows Tour mode off with no standings,
# India v Sri Lanka more upbeat). Native look kept from v2: TikTok Sans outlined text, hard cuts, no boxes or wipes.
import sys, os, random
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import edit as E, music as M, style as S
OUT = "/home/claude/pcc-social/videos/"; CX = E.W / 2; Y = 330
URL = "Play free at pixelcricketclub.com"
which = sys.argv[1]
if which == "a":
    name = "2026-12-13-a3-indsl-tie"
    r1, r2 = 182 - 128, 180 - 128
    segs = [E.seq("indsl-tie-b1-b1", 128, 182 + 44), E.seq("indsl-tie-b2-b1", 128, 312) + [("indsl-tie-b2-b1", 311)] * 33]
    T = [[(0, r1 + 3, "India v Sri Lanka, 2024\nIndia need 1. Two wickets left."), (r1 + 3, 999, "Dube's gone.\nStill need 1.")],
         [(0, r2 + 3, "Last man in..."), (r2 + 3, r2 + 34, "All out for 230."), (r2 + 34, r2 + 64, "It's a TIE."), (r2 + 64, 999, "They play again tonight.\n" + URL)]]
    YS = [330, 330]; BG = [False, False]
    SFX = [(0, r1, "stumps", 0.4), (0, r1 + 3, "ooh", 0.3), (1, r2, "stumps", 0.4), (1, r2 + 4, "cheer", 0.35)]
else:
    name = "2026-12-13-b3-tour-mode"
    b2 = S.ramp("tour-ball2", 85, 208, 72)          # ball in the field: continuous, sped up in the middle
    segs = [E.seq("tour-title", 12, 118), E.seq("tour-title", 118, 171),
            E.seq("tour-ball2", 30, 85) + b2 + E.seq("tour-ball2", 208, 250), E.seq("tour-store", 0, 78) + [("tour-store", 77)] * 24]
    T = [[(0, 30, "New in Pixel Cricket Club:\nTOUR MODE"), (30, 999, "Pick your side.\nAustralia or New Zealand.")],
         [(0, 999, "15 days. A new mission every day.")],
         [(0, 55 + 72, "Day 1: 14 runs off 12 balls."), (55 + 72, 999, "Every pass earns a token.")],
         [(0, 40, "Spend tokens on Tour-only gear."), (40, 999, "Tour 1 is live now.\n" + URL)]]
    YS = [1180, 1200, 330, 1000]; BG = [True, True, False, True]
    SFX = [(2, 55 + 4, "bat", 0.45), (2, 55 + 72, "cheer", 0.3)]
starts = [0];
for s in segs[:-1]: starts.append(starts[-1] + len(s))
N = starts[-1] + len(segs[-1])
cache = {}
def txt(t, bg):
    if (t, bg) not in cache: cache[(t, bg)] = E.native(t, size=60, bg=bg)
    return cache[(t, bg)]
def draw(i):
    si = max(j for j in range(len(segs)) if starts[j] <= i); k = i - starts[si]
    im = E.fr(*segs[si][min(k, len(segs[si]) - 1)])
    for a, b, t in T[si]:
        if a <= k < b: o = txt(t, BG[si]); E.paste(im, o, CX, YS[si] + o.height / 2)
    return im
if len(sys.argv) > 2:
    E.sheet(N, draw, sorted(set([2] + [s + 8 for s in starts] + [s + 50 for s in starts] + [N - 2]))[:12], f"/tmp/{which}3_sheet.png"); print(N, N / 30)
else:
    # upbeat: a new soft chiptune at 150 bpm or more (game tracks soft enough for phones are all slower)
    seed = {'a': 214151, 'b': 463765}.get(which) if len(sys.argv) < 3 else random.randint(1000, 999999)
    while True:
        path, info = M.chiptune(seed)
        if info["bpm"] >= 150: break
        os.remove(path); seed += 1
    if False: f.write(f"2026-12-13,{name},{info['name']},{info['bpm']},{info.get('mode','')}\n")
    print("music", info)
    mix = E.Mix(N); E.music_bed(mix, path, N, vol=0.7)
    for si, k, nm, g in SFX:
        p = M.sfx(nm)
        if os.path.exists(p): mix.put(E.load_wav(p), starts[si] + k, g)
    E.render(OUT + name + ".mp4", N, draw, mix)
