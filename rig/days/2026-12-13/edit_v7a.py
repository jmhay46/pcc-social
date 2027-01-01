# 13 Dec v7 (Michael 13:58: still not happy with the text rectangle's transitions/animation on the India video).
# The panel is now one dialog box that stays up for the whole video: it opens once, then steps to each new size
# and the text types on (edit.dialog), like a retro game's dialog box. Same footage, grass placement (y 1400),
# soft blend between the two balls and 155 bpm chiptune as v6.
import sys, os
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import edit as E, music as M
OUT = "/home/claude/pcc-social/videos/"; CX = E.W / 2; GRASS = 1400
INK = E.INK; IND = (22, 84, 170); SLG = (196, 140, 20)
name = "2026-12-13-a7-indsl-tie"; seed = 214151
r1, r2 = 182 - 128, 180 - 128
segs = [E.seq("indsl-tie-b1-b1", 128, 182 + 44), E.seq("indsl-tie-b2-b1", 128, 312) + [("indsl-tie-b2-b1", 311)] * 46]
L1 = len(segs[0]); N = L1 + len(segs[1])
# text timeline in whole-video frames
TL = [(0, [("INDIA V SRI LANKA, 2024", 34, SLG), ("INDIA NEED 1", 80, IND)]),
      (26, [("INDIA NEED 1", 80, IND), ("2 WICKETS LEFT", 46, INK)]),
      (r1 + 3, [("DUBE'S GONE", 80, E.PRED), ("STILL NEED 1", 46, INK)]),
      (L1 + 2, [("LAST MAN IN", 80, IND), ("1 TO WIN", 46, INK)]),
      (L1 + r2 + 3, [("ALL OUT FOR 230", 76, E.PRED)]),
      (L1 + r2 + 32, [("IT'S A TIE", 100, SLG)]),
      (L1 + r2 + 62, [("THEY PLAY AGAIN TONIGHT", 58, INK)]),
      (L1 + r2 + 96, [("IT'S A TIE", 84, SLG), ("PLAY FREE: PIXELCRICKETCLUB.COM", 38, INK)])]
def game(si, k):
    k = max(0, min(k, len(segs[si]) - 1)); return E.fr(*segs[si][k]).convert("RGB")
TR = 8
def draw(i):
    si = 1 if i >= L1 else 0; k = i - (L1 if si else 0); g = game(si, k)
    if si == 1 and k < TR // 2:
        g = E.mosaic(E.Image.blend(game(0, L1 - 1), g, 0.5 + (k + 1) / TR), [10, 6, 3, 1][k])
    elif si == 0 and k >= L1 - TR // 2:
        j = k - (L1 - TR // 2); g = E.mosaic(E.Image.blend(g, game(1, 0), (j + 1) / TR), [3, 6, 8, 10][j])
    n = max(j for j, (a, _) in enumerate(TL) if a <= i); a, spec = TL[n]
    o = E.dialog(TL[n - 1][1] if n else None, spec, i - a)
    E.paste(g, o, CX, GRASS)
    return g
if len(sys.argv) > 1:
    E.sheet(N, draw, [0, 1, 2, 3, 5, 8, 26, 27, 29, 33, r1 + 4, r1 + 9], "/tmp/a7_sheet.png"); print(N, N / 30)
else:
    path, info = M.chiptune(seed); print("music", info)
    mix = E.Mix(N); E.music_bed(mix, path, N, vol=0.7)
    for f, nm, g in [(r1, "stumps", 0.4), (r1 + 3, "ooh", 0.3), (L1 + r2, "stumps", 0.4), (L1 + r2 + 4, "cheer", 0.35)]:
        p = M.sfx(nm)
        if os.path.exists(p): mix.put(E.load_wav(p), f, g)
    E.render(OUT + name + ".mp4", N, draw, mix)
