# Take 2 (Michael: "too similar to the other trailers"; Madden-style: one moment everyone knows, told as a story).
# West Indies need 6 off 2 v England (live build 390, programme m1f44.b128-11.b129-11): no run, then SIX off the last
# ball, the game's own Full time screen, three quick flashes of what else is in the game, end card.
import os, sys; os.environ.setdefault("PCC_PUBLIC", "/home/claude/pcc-main/public/")
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import edit as E, music as M, style as S
NAME = "2026-12-11-last-ball-six"; OUT = "/home/claude/pcc-social/videos/"; CX = E.W / 2; CY = 1385
def R_(c, a, b, n, h0=0.25, h1=0.25):
    while True:
        try: return S.ramp(c, a, b, n, h0, h1)
        except ValueError: n += 2
A = R_("ch_b5", 63, 286, 70, 0.3, 0.3)          # ball 5: need 6 off 2, no run
B = R_("ch_b6", 44, 232, 128, 0.42, 0.34)        # ball 6: run-up at real speed, flight sped up, SIX at real speed
C = E.seq("ch_b6", 236, 272)                     # Full time: West Indies won
FL = [("kit_leg2", 218, 240, "LEGENDARY KIT"), ("space4", 186, 208, "OUTER SPACE"), ("story1", 150, 172, "A STORY MODE")]
fl = [("v", x, "A", j) for j, x in enumerate(A)] + [("v", x, "B", j) for j, x in enumerate(B)] + [("v", x, "C", j) for j, x in enumerate(C)]
PW = 6
for fi, (c, a, b, lab) in enumerate(FL):
    fr = E.seq(c, a, b); prev = fl[-1]
    for j in range(PW): fl.append(("w", prev[1], fr[0], j, prev[2], "F%d" % fi))
    fl += [("v", x, "F%d" % fi, j) for j, x in enumerate(fr)]
n_v = len(fl); end = S.ENDINGS["card"](cta=None)
fl += [("e", j) for j in range(end.n)]; N = len(fl)
T1 = E.caption("6 to win. 2 balls left.", 60); T2 = E.caption("No run.", 60)
T3 = E.caption("6 to win. Last ball.", 60); T4 = E.pill("SIX! THEY'VE WON IT!", 84)
AND = E.caption("And there's more:", 56); LAB = [E.pill(x[3], 84) for x in FL]
rA = E.result_frame("ch_b5"); rB = E.result_frame("ch_b6")
def base(x, tag, j=None):
    im = E.fr(*x)
    if j is None: return im
    if tag == "A": E.paste(im, T2 if x[1] >= rA else T1, CX, CY, E.pop(j if x[1] < rA else int(x[1] - rA)))
    elif tag == "B": E.paste(im, T4 if x[1] >= rB else T3, CX, CY, E.pop(j if x[1] < rB else int(x[1] - rB)))
    elif tag.startswith("F"):
        k = int(tag[1]); E.paste(im, LAB[k], CX, CY if k != 2 else 330, E.pop(j))
        if k == 0: E.paste(im, AND, CX, 320, 1.0)
    return im
cache = {}
def draw(i):
    f = fl[i]
    if f[0] == "v": return base(f[1], f[2], f[3])
    if f[0] == "w": return S.push(base(f[1], f[4]), base(f[2], f[5], 0), (f[3] + 1) / PW)
    if "l" not in cache: cache["l"] = base(fl[n_v - 1][1], "X")
    return end.frame(f[1], cache["l"])
def at(tag, src): return next(i for i, f in enumerate(fl) if f[0] == "v" and f[2] == tag and f[1][1] >= src)
sfx = [(at("A", 85) - 1, "bat", .6), (at("A", rA), "groan", .5), (at("B", 86) - 1, "bat", .9), (at("B", rB), "six", .8),
       (at("C", 236), "cheer", .6), (at("F0", 218), "applause", .35)]
if __name__ == "__main__":
    if sys.argv[1:] == ["sheet"]:
        E.sheet(N, draw, list(range(0, N, max(1, N // 23)))[:23] + [N - 1], "sheet2.png"); print("frames", N, len(A), len(B))
    else:
        S.pick(NAME, "one moment, told as a story (last-ball six), then flashes", transition="push", ending="card")
        mix = E.Mix(N); track, info = M.pick(NAME, mood="fast"); E.music_bed(mix, track, N, vol=0.5)
        for a, s, v in sfx: mix.put(E.load_wav(M.sfx(s)), a, v)
        E.render(OUT + NAME + ".mp4", N, draw, mix); print("TRACK", info["name"], "frames", N)
