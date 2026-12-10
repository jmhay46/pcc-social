# Clayton-debut video 1: "Me on 89" (POV text). Exhibition Test AUS v NZ; the game's own "Sim over" took the innings to
# the point where S. Smitherson was 89*, then every ball he faced was played live (swing timing automated, lofts at 0.12 s).
# Shown: his next four legal balls in order (the wide before them is left out): three dots, then caught at deep cover on 89.
# Each delivery is continuous to its result; the long overhead ball-flight is sped up with style.ramp; cuts only between balls.
import sys, os
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import edit as E, music as M, style as S
OUT = "/home/claude/pcc-social/videos/"; CX = E.W / 2
name = "2026-12-10-d-me-on-89"; fmt = "POV text over one play"
force = dict(kv.split("=") for kv in sys.argv[1].split(",")) if len(sys.argv) > 1 else {}
st = force if (os.environ.get("PREVIEW") or os.environ.get("TRACK")) else S.pick(name, fmt, **force)
def ph(c): return [x[0] for x in E.meta(c)]
def deliv(c, hold):
    p = ph(c); b = p.index("ball"); f = p.index("field"); r = E.result_frame(c)
    fr = E.seq(c, b - 22, f + 10)
    span = r - (f + 10); n = max(24, int(span / 2.3))
    fr += S.ramp(c, f + 10, r, n, hold_start=0.15, hold_end=0.2)
    fr += E.seq(c, r, min(len(p) - 1, r + hold))
    return fr, r
clips = ["n3_n1", "n3_n2", "n3_n3", "n3_n4"]
parts = [deliv(c, 20 if k < 3 else 55) for k, c in enumerate(clips)]
end = S.ENDINGS[st["ending"]](cta="Go get your hundred")
T = S.TRANSITIONS[st["transition"]]; WP = 0 if st["transition"] == "cut" else 8
fl = []
for k, (frames, r) in enumerate(parts):
    if k and WP:
        for j in range(WP): fl.append(("w", parts[k - 1][0][-1], frames[0], j))
    for j, x in enumerate(frames): fl.append(("v", x, k, j, r))
for j in range(end.n): fl.append(("e", None, j))
n_v = sum(1 for f in fl if f[0] != "e")
ton = E.pill("PERTH DEBUTANT: A TON.", 64, minw=680)
nin = E.pill("41 BALLS IN THE 90s.", 64, minw=680, bg=(250, 246, 232))
me = E.pill("ME ON 89:", 64, minw=680, bg=(250, 246, 232))
cnt = [None, E.pill("BALL 2. STILL 89.", 72, minw=640, bg=(250, 246, 232)), E.pill("BALL 3. STILL 89.", 72, minw=640, bg=(250, 246, 232)),
       E.pill("BALL 4. STILL 89.", 72, minw=640, bg=(250, 246, 232))]
dot = E.pill("DOT.", 80); gone = E.pill("CAUGHT ON 89.", 84)
Y = 1290
def ov(im, k, j, src, r, final=False):
    if k == 0:
        E.paste(im, ton, CX, Y - 60, 1.0 if j == 0 else E.pop(j))
        if j < 48: E.paste(im, nin, CX, Y + 50, 1.0 if j == 0 else E.pop(j))
        else: E.paste(im, me, CX, Y + 50, E.pop(j - 48))
    elif k < 3: E.paste(im, cnt[k], CX, Y, E.pop(j))
    if k == 3 and src < r: E.paste(im, cnt[3], CX, Y, E.pop(j))
    if k == 3 and src >= r: E.paste(im, gone, CX, Y, 1.0 if final else E.pop(int(src - r)))
cache = {}
def last():
    if "l" not in cache:
        f = fl[n_v - 1]; im = E.fr(*f[1]); ov(im, f[2], f[3], f[1][1], f[4], final=True); cache["l"] = im
    return cache["l"]
def draw(i):
    f = fl[i]
    if f[0] == "v":
        im = E.fr(*f[1]); ov(im, f[2], f[3], f[1][1], f[4])
        if st["ending"] == "ribbon" and i >= n_v - 60: end.overlay(im, i - (n_v - 60))
        return im
    if f[0] == "w": return T(E.fr(*f[1]), E.fr(*f[2]), (f[3] + 1) / WP)
    return end.frame(f[2], last())
n = len(fl)
os.makedirs("/tmp/run", exist_ok=True)
E.sheet(n, draw, list(range(0, n, max(1, n // 17)))[:17] + [n - 1], f"/tmp/run/{name}-preview.png")
if os.environ.get("PREVIEW"): print("preview", st, n, n / 30); sys.exit()
mix = E.Mix(n)
if os.environ.get("TRACK"):
    info = dict(name=os.environ["TRACK"]); track = M.chiptune(int(info["name"][5:]))[0] if info["name"].startswith("chip-") else M.game_tracks()[info["name"]]["path"]
else:
    track, info = M.pick(name, mood="fast")
E.music_bed(mix, track, n, vol=0.55)
def at(k, src): return next(i for i, f in enumerate(fl) if f[0] == "v" and f[2] == k and f[1][1] >= src)
sfx = []
for k, c in enumerate(clips):
    p = ph(c); sfx.append((at(k, p.index("field")) - 1, "bat"))
sfx.append((at(3, parts[3][1]), "groan"))
for a_, s in sfx: mix.put(E.load_wav(M.sfx(s)), a_, 0.6)
E.render(OUT + name + ".mp4", n, draw, mix)
print("STYLE", st, "TRACK", info["name"], "frames", n, n / 30)
