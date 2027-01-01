# 13 Dec v6 (Michael 12:15: no border, keep the video full size, put text in empty space). Was v5: (Michael 12:07: transition too abrupt; put the text in empty space so it doesn't overlap the game).
# Layout: the game screen sits in a framed window (78%, cream pixel border, hard shadow) on the dark ink
# background, and the pixel panel lives in the empty band above it, so text never covers the game.
# Transition: an 8-frame soft blend whose middle is lightly pixelated (max 10 px blocks), not a hard dissolve.
import sys, os
sys.path.insert(0, "/home/claude/pcc-social/rig")
from PIL import Image, ImageDraw
from pcc_rig import edit as E, music as M, style as S
OUT = "/home/claude/pcc-social/videos/"; CX = E.W / 2
INK = E.INK; CREAM = E.PANEL_BG
URLL = ("PLAY FREE: PIXELCRICKETCLUB.COM", 40, INK)
which = sys.argv[1]
# Empty space, measured on the frames (rig/days/2026-12-13, /tmp/grid.png): batting view = grass between the end of
# the pitch (y 1305) and the shot buttons (y 1635), so panels centre at y 1400 and stay under 180 px tall.
# Title screen = between the Settings row (y 1260) and the coffee sign (y 1400): one-line panel at y 1330.
# Field view, pick screen, Tour screen and store have no empty space: no panel there (the game's own text reads).
GRASS = 1400
if which == "a":
    name = "2026-12-13-a6-indsl-tie"; seed = 214151
    IND = (22, 84, 170); SLG = (196, 140, 20)
    r1, r2 = 182 - 128, 180 - 128
    segs = [E.seq("indsl-tie-b1-b1", 128, 182 + 44), E.seq("indsl-tie-b2-b1", 128, 312) + [("indsl-tie-b2-b1", 311)] * 40]
    T = [[(0, 24, [("INDIA V SRI LANKA, 2024", 34, SLG), ("INDIA NEED 1", 80, IND)], GRASS),
          (24, r1 + 3, [("INDIA NEED 1", 80, IND), ("2 WICKETS LEFT", 46, INK)], GRASS),
          (r1 + 3, 999, [("DUBE'S GONE", 80, E.PRED), ("STILL NEED 1", 46, INK)], GRASS)],
         [(0, r2 + 3, [("LAST MAN IN", 80, IND), ("1 TO WIN", 46, INK)], GRASS),
          (r2 + 3, r2 + 32, [("ALL OUT FOR 230", 76, E.PRED)], GRASS),
          (r2 + 32, r2 + 62, [("IT'S A TIE", 100, SLG)], GRASS),
          (r2 + 62, r2 + 96, [("THEY PLAY AGAIN TONIGHT", 58, INK)], GRASS),
          (r2 + 96, 999, [("IT'S A TIE", 84, SLG), ("PLAY FREE: PIXELCRICKETCLUB.COM", 38, INK)], GRASS)]]
    SFX = [(0, r1, "stumps", 0.4), (0, r1 + 3, "ooh", 0.3), (1, r2, "stumps", 0.4), (1, r2 + 4, "cheer", 0.35)]
else:
    name = "2026-12-13-b6-tour-mode"; seed = 463765
    GRN = (31, 106, 58)
    b2 = S.ramp("tour-ball2", 85, 208, 72)
    segs = [E.seq("tour-title", 12, 118), E.seq("tour-title", 118, 171),
            E.seq("tour-ball2", 30, 85) + b2 + E.seq("tour-ball2", 208, 250), E.seq("tour-store", 0, 78),
            E.seq("tour-ball3", 0, 15) + [("tour-ball3", 14)] * 62]
    T = [[(0, 27, [("NEW: TOUR MODE", 76, GRN)], 1330)], [],
         [(0, 55, [("DAY 1 MISSION", 76, GRN), ("14 RUNS OFF 12 BALLS", 46, INK)], GRASS)], [],
         [(0, 999, [("TOUR 1 IS LIVE", 84, GRN), ("PLAY FREE: PIXELCRICKETCLUB.COM", 38, INK)], GRASS)]]
    SFX = [(2, 55 + 4, "bat", 0.45), (2, 55 + 72, "cheer", 0.3)]
starts = [0]
for s in segs[:-1]: starts.append(starts[-1] + len(s))
N = starts[-1] + len(segs[-1])
def game(si, k):
    k = max(0, min(k, len(segs[si]) - 1)); return E.fr(*segs[si][k]).convert("RGB")
def text(si, k):
    for a, b, spec, y in T[si]:
        if a <= k < b: return a, spec, y
    return None
cache = {}
def pan(spec):
    s = str(spec)
    if s not in cache: cache[s] = E.panel(spec)
    return cache[s]
TR = 8
def draw(i):
    si = max(j for j in range(len(segs)) if starts[j] <= i); k = i - starts[si]
    g = game(si, k)
    if si > 0 and k < TR // 2:                      # second half of a blend into this clip
        t = 0.5 + (k + 1) / TR; g = Image.blend(game(si - 1, len(segs[si - 1]) - 1), g, t)
        g = E.mosaic(g, [10, 6, 3, 1][k])
    elif si < len(segs) - 1 and k >= len(segs[si]) - TR // 2:   # first half: towards the next clip
        j = k - (len(segs[si]) - TR // 2); t = (j + 1) / TR; g = Image.blend(g, game(si + 1, 0), t)
        g = E.mosaic(g, [3, 6, 8, 10][j])
    im = g
    tx = text(si, k)
    if tx:
        a, spec, y = tx; o = pan(spec); E.paste_snap(im, o, CX, y, k - a)
    return im
if len(sys.argv) > 2:
    E.sheet(N, draw, sorted(set([2] + [s - 2 for s in starts[1:]] + [s + 1 for s in starts] + [s + 60 for s in starts] + [N - 2]))[:12], f"/tmp/{which}6_sheet.png"); print(N, N / 30)
else:
    path, info = M.chiptune(seed); print("music", info)
    mix = E.Mix(N); E.music_bed(mix, path, N, vol=0.7)
    for si, k, nm, g in SFX:
        p = M.sfx(nm)
        if os.path.exists(p): mix.put(E.load_wav(p), starts[si] + k, g)
    E.render(OUT + name + ".mp4", N, draw, mix)
