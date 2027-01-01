# 13 Dec v4 (Michael 12:04: "pixel text in pixel rectangle with pixel shadow... just not separate boxes... think about
# colour/transition animations"). One pixel panel per message (edit.panel), stepped snap-in (edit.snap), a quick
# pixel-dissolve between clips (edit.mosaic). Colour: cream panel, ink text, one accent per video
# (a: India blue / Sri Lanka gold; b: Australia green-gold and NZ black from the Tour's own colours).
import sys, os
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import edit as E, music as M, style as S
OUT = "/home/claude/pcc-social/videos/"; CX = E.W / 2
INK = E.INK; CREAM = E.PANEL_BG
URLL = ("PLAY FREE: PIXELCRICKETCLUB.COM", 44, INK)
which = sys.argv[1]
if which == "a":
    name = "2026-12-13-a4-indsl-tie"; seed = 214151
    IND = (22, 84, 170); SLG = (196, 140, 20)
    r1, r2 = 182 - 128, 180 - 128
    segs = [E.seq("indsl-tie-b1-b1", 128, 182 + 44), E.seq("indsl-tie-b2-b1", 128, 312) + [("indsl-tie-b2-b1", 311)] * 33]
    T = [[(0, r1 + 3, [("INDIA V SRI LANKA, 2024", 42, SLG), ("INDIA NEED 1", 92, IND), ("2 WICKETS LEFT", 60, INK)]),
          (r1 + 3, 999, [("DUBE'S GONE", 92, E.PRED), ("STILL NEED 1", 60, INK)])],
         [(0, r2 + 3, [("LAST MAN IN", 92, IND), ("1 TO WIN", 60, INK)]),
          (r2 + 3, r2 + 34, [("ALL OUT FOR 230", 84, E.PRED)]),
          (r2 + 34, r2 + 70, [("IT'S A TIE", 110, SLG)]),
          (r2 + 70, 999, [("IT'S A TIE", 110, SLG), ("THEY PLAY AGAIN TONIGHT", 50, INK), URLL])]]
    YS = [420, 420]
    SFX = [(0, r1, "stumps", 0.4), (0, r1 + 3, "ooh", 0.3), (1, r2, "stumps", 0.4), (1, r2 + 4, "cheer", 0.35)]
else:
    name = "2026-12-13-b4-tour-mode"; seed = 463765
    GRN = (31, 106, 58); GLD = (214, 160, 20)
    b2 = S.ramp("tour-ball2", 85, 208, 72)
    segs = [E.seq("tour-title", 12, 118), E.seq("tour-title", 118, 171),
            E.seq("tour-ball2", 30, 85) + b2 + E.seq("tour-ball2", 208, 250), E.seq("tour-store", 0, 78) + [("tour-store", 77)] * 24]
    T = [[(0, 30, [("NEW IN PIXEL CRICKET CLUB", 44, GRN), ("TOUR MODE", 110, INK)]),
          (30, 999, [("PICK YOUR SIDE", 92, INK), ("AUSTRALIA OR NEW ZEALAND", 50, GRN)], 600)],
         [(0, 999, [("15 DAYS", 100, INK), ("A NEW MISSION EVERY DAY", 52, GRN)])],
         [(0, 55 + 72, [("DAY 1", 92, GRN), ("14 RUNS OFF 12 BALLS", 56, INK)]), (55 + 72, 999, [("PASS IT", 92, GRN), ("EARN A TOUR TOKEN", 56, INK)])],
         [(0, 40, [("SPEND TOKENS", 92, INK), ("ON TOUR-ONLY GEAR", 56, GRN)]), (40, 999, [("TOUR 1 IS LIVE", 100, GRN), URLL])]]
    YS = [1210, 1220, 420, 1000]
    SFX = [(2, 55 + 4, "bat", 0.45), (2, 55 + 72, "cheer", 0.3)]
starts = [0]
for s in segs[:-1]: starts.append(starts[-1] + len(s))
N = starts[-1] + len(segs[-1])
cache = {}
def pan(spec):
    k = str(spec)
    if k not in cache: cache[k] = E.panel(spec)
    return cache[k]
def seg(si, k):
    k = max(0, min(k, len(segs[si]) - 1)); im = E.fr(*segs[si][k])
    for t in T[si]:
        a, b, spec = t[:3]; y = t[3] if len(t) > 3 else YS[si]
        if a <= k < b: o = pan(spec); E.paste_snap(im, o, CX, y, k - a)
    return im
D = 3  # pixel dissolve: 3 frames out, 3 in
def draw(i):
    si = max(j for j in range(len(segs)) if starts[j] <= i); k = i - starts[si]
    if si > 0 and k < D:   # first frames of a clip: blocks shrinking 48 -> 24 -> 12
        return E.mosaic(seg(si, k), [48, 24, 12][k])
    if si < len(segs) - 1 and k >= len(segs[si]) - D:   # last frames: blocks growing 12 -> 24 -> 48
        return E.mosaic(seg(si, k), [12, 24, 48][k - (len(segs[si]) - D)])
    return seg(si, k)
if len(sys.argv) > 2:
    E.sheet(N, draw, sorted(set([2] + [s + 1 for s in starts] + [s + 12 for s in starts] + [s + 60 for s in starts] + [N - 2]))[:12], f"/tmp/{which}4_sheet.png"); print(N, N / 30)
else:
    path, info = M.chiptune(seed); print("music", info)
    mix = E.Mix(N); E.music_bed(mix, path, N, vol=0.7)
    for si, k, nm, g in SFX:
        p = M.sfx(nm)
        if os.path.exists(p): mix.put(E.load_wav(p), starts[si] + k, g)
    E.render(OUT + name + ".mp4", N, draw, mix)
