# usage: edit.py yard|lane [s]   (s = contact sheet only). One text box, no end card.
import sys, os; sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import edit as E, music as M
mode = sys.argv[1]; INK = E.INK; RED = (194, 74, 62); CX = E.W / 2
def ph(c):
    p = [x[0] for x in E.meta(c)]; return p.index("ball"), p.index("result"), len(p)
F = []; starts = []; hits = []
if mode == "yard":
    name = "2026-12-23-grandma-travis-head"; CY = 1370
    for i in range(5):
        c = f"yg-yard-{i}"; b, r, n = ph(c); starts.append(len(F)); a = b - (24 if i == 0 else 10); z = r + (46 if i < 4 else 72)
        hits.append(len(F) + r - a); F += E.seq(c, a, min(z, n - 1))
    def lines(i): return E.panel([("GRANDMA ISN'T READY FOR", 58, INK), ("MY PRIME TRAVIS HEAD INNINGS", 52, RED)], pad=22)
    SFX = ["cheer", "six", "cheer", "six", "six"]
else:
    name = "2026-12-23-you-hit-it"; CY = 1270
    c = "yg-lane-0"; b, r, n = ph(c); a = 34; starts = [0]; hits = [r - a]; F = E.seq(c, a, n - 1); 
    T = hits[0] + 26
    def lines(i):
        k = 0 if i < T else i - T + 1
        return E.panel([("YOU HIT IT", 78, INK), ("YOU GET IT", 78, RED)], pad=22, chars=10 + k) if k else E.panel([("YOU HIT IT", 78, INK)], pad=22)
    SFX = ["six"]
N = len(F)
def draw(i):
    g = E.fr(*F[i]).convert("RGB")
    k = max(j for j, s in enumerate(starts) if s <= i)
    if k and i - starts[k] < 4: g = E.Image.blend(E.fr(*F[starts[k] - 1]).convert("RGB"), g, 0.5 + (i - starts[k] + 1) / 10)
    if k + 1 < len(starts) and starts[k + 1] - i <= 4: g = E.Image.blend(g, E.fr(*F[starts[k + 1]]).convert("RGB"), (5 - (starts[k + 1] - i)) / 10)
    E.paste(g, lines(i), CX, CY); return g
print(name, N, N / 30, "hits", hits)
if len(sys.argv) > 2:
    E.sheet(N, draw, [0, N // 6] + [h + d for h in hits for d in (3, 30, 50)][:12] + [N - 1], f"/tmp/{mode}_sheet.png"); sys.exit()
path, info = M.pick(name, "fast", prefer="chip"); print("music", info)
mix = E.Mix(N); E.music_bed(mix, path, N, vol=0.7)
for h, s in zip(hits, SFX):
    for nm, at, g in (("bat", h - 1, 0.5), (s, h + 18, 0.3)):
        p = M.sfx(nm)
        if os.path.exists(p): mix.put(E.load_wav(p), at, g)
E.render(f"/home/claude/pcc-social/videos/{name}.mp4", N, draw, mix)
