# 13 Dec v5 (Michael 12:07: transition too abrupt; put the text in empty space so it doesn't overlap the game).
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
SC = 0.76; GW, GH = int(E.W * SC), int(E.H * SC); GX, GY = (E.W - GW) // 2, E.H - GH - 40
BAND = (E.SAFE["top"] + GY - 24) / 2        # centre of the empty band above the game window
which = sys.argv[1]
if which == "a":
    name = "2026-12-13-a5-indsl-tie"; seed = 214151; BGC = (16, 30, 62)     # deep India blue
    IND = (22, 84, 170); SLG = (196, 140, 20)
    r1, r2 = 182 - 128, 180 - 128
    segs = [E.seq("indsl-tie-b1-b1", 128, 182 + 44), E.seq("indsl-tie-b2-b1", 128, 312) + [("indsl-tie-b2-b1", 311)] * 33]
    T = [[(0, r1 + 3, [("INDIA V SRI LANKA, 2024", 36, SLG), ("INDIA NEED 1", 82, IND), ("2 WICKETS LEFT", 50, INK)]),
          (r1 + 3, 999, [("DUBE'S GONE", 88, E.PRED), ("STILL NEED 1", 56, INK)])],
         [(0, r2 + 3, [("LAST MAN IN", 88, IND), ("1 TO WIN", 56, INK)]),
          (r2 + 3, r2 + 34, [("ALL OUT FOR 230", 84, E.PRED)]),
          (r2 + 34, r2 + 70, [("IT'S A TIE", 104, SLG)]),
          (r2 + 70, 999, [("IT'S A TIE", 84, SLG), ("THEY PLAY AGAIN TONIGHT", 42, INK), URLL])]]
    SFX = [(0, r1, "stumps", 0.4), (0, r1 + 3, "ooh", 0.3), (1, r2, "stumps", 0.4), (1, r2 + 4, "cheer", 0.35)]
else:
    name = "2026-12-13-b5-tour-mode"; seed = 463765; BGC = (18, 52, 34)     # deep Tour green
    GRN = (31, 106, 58)
    b2 = S.ramp("tour-ball2", 85, 208, 72)
    segs = [E.seq("tour-title", 12, 118), E.seq("tour-title", 118, 171),
            E.seq("tour-ball2", 30, 85) + b2 + E.seq("tour-ball2", 208, 250), E.seq("tour-store", 0, 78) + [("tour-store", 77)] * 24]
    T = [[(0, 30, [("NEW IN PIXEL CRICKET CLUB", 40, GRN), ("TOUR MODE", 104, INK)]),
          (30, 999, [("PICK YOUR SIDE", 88, INK), ("AUSTRALIA OR NEW ZEALAND", 46, GRN)])],
         [(0, 999, [("15 DAYS", 96, INK), ("A NEW MISSION EVERY DAY", 50, GRN)])],
         [(0, 55 + 72, [("DAY 1", 88, GRN), ("14 RUNS OFF 12 BALLS", 52, INK)]), (55 + 72, 999, [("PASS IT", 88, GRN), ("EARN A TOUR TOKEN", 52, INK)])],
         [(0, 40, [("SPEND TOKENS", 88, INK), ("ON TOUR-ONLY GEAR", 52, GRN)]), (40, 999, [("TOUR 1 IS LIVE", 96, GRN), URLL])]]
    SFX = [(2, 55 + 4, "bat", 0.45), (2, 55 + 72, "cheer", 0.3)]
starts = [0]
for s in segs[:-1]: starts.append(starts[-1] + len(s))
N = starts[-1] + len(segs[-1])
# background + window frame, drawn once
BASE = Image.new("RGB", (E.W, E.H), BGC); d = ImageDraw.Draw(BASE)
for yy in range(0, E.H, 8):          # faint pixel scanlines so the background isn't flat
    if (yy // 8) % 2: d.rectangle([0, yy, E.W, yy + 3], fill=tuple(min(255, v + 6) for v in BGC))
B = 8
d.rectangle([GX - B + 14, GY - B + 14, GX + GW + B + 13, GY + GH + B + 13], fill=INK)        # shadow
d.rectangle([GX - B, GY - B, GX + GW + B - 1, GY + GH + B - 1], fill=CREAM)                    # cream frame
d.rectangle([GX - 2, GY - 2, GX + GW + 1, GY + GH + 1], fill=INK)                              # ink inner line
def game(si, k):
    k = max(0, min(k, len(segs[si]) - 1)); return E.fr(*segs[si][k]).convert("RGB").resize((GW, GH), Image.LANCZOS)
def text(si, k):
    for a, b, spec in T[si]:
        if a <= k < b: return a, spec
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
    im = BASE.copy(); im.paste(g, (GX, GY))
    tx = text(si, k)
    if tx:
        a, spec = tx; o = pan(spec); E.paste_snap(im, o, CX, BAND, k - a)
    return im
if len(sys.argv) > 2:
    E.sheet(N, draw, sorted(set([2] + [s - 2 for s in starts[1:]] + [s + 1 for s in starts] + [s + 60 for s in starts] + [N - 2]))[:12], f"/tmp/{which}5_sheet.png"); print(N, N / 30, BAND)
else:
    path, info = M.chiptune(seed); print("music", info)
    mix = E.Mix(N); E.music_bed(mix, path, N, vol=0.7)
    for si, k, nm, g in SFX:
        p = M.sfx(nm)
        if os.path.exists(p): mix.put(E.load_wav(p), starts[si] + k, g)
    E.render(OUT + name + ".mp4", N, draw, mix)
