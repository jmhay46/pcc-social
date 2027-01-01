# A: "53 overs of this". 10 real consecutive-innings deliveries (no swing: the game's own forward defence / leave),
# exhibition Test NZ (spoofed XI) v AUS, with real Sim overs between them (rec_block.py base 700). Over counter = scoreboard.
import sys, os, json
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import edit as E, music as M, style as S
OUT = "/home/claude/pcc-social/videos/"; CX = E.W / 2
name = "2026-12-11-d-53-overs"; fmt = "countdown or list (sped-up montage)"
PREV = os.environ.get("PREVIEW")
LOG = json.load(open("block_700.json"))["log"]
CREAM = (250, 246, 232)
def ph(c): return [x[0] for x in E.meta(c)]
def fit(c, a, b, n, **kw):
    while True:
        try: return S.ramp(c, a, b, n, **kw)
        except ValueError: n += 1
clips = []
for i_, e in enumerate(LOG):
    c = f"bk_{e['k']}"; p = ph(c); a = p.index("runup"); b = p.index("ball"); r = E.result_frame(c)
    fs = fit(c, a, b, 14, hold_start=0.0, hold_end=0.08)            # run-up, sped up
    last = i_ == len(LOG) - 1
    if "field" in p:
        f = p.index("field")
        fs += E.seq(c, b, f) + (fit(c, f, r, 22, hold_start=0.1, hold_end=0.05) + E.seq(c, r, r + 34) if last else E.seq(c, f, f + 10))
    else:
        fs += E.seq(c, b, r) + E.seq(c, r, r + (34 if last else 8))
    clips.append((fs, e["before"]["balls"] // 6 + 1, e["msg"][1]))
if PREV or not os.environ.get("ST"):
    st = {"transition": os.environ.get("TR", "push"), "ending": os.environ.get("END", "stamp")}
else:
    st = S.pick(name, fmt)
end = S.ENDINGS[st["ending"]](cta=None)
WP = 5; T = S.TRANSITIONS[st["transition"]]
fl = []
for k, (A, ov, _) in enumerate(clips):
    if k: fl += [("w", fl[-1][1], A[0], j) for j in range(WP)]
    fl += [("v", x, k, j, ov) for j, x in enumerate(A)]
n_v = len(fl); fl += [("e", None, j) for j in range(end.n)]
w0 = max(E.pill("NZ IN PERTH:", 70).width, E.pill("53 OVERS OF THIS", 92).width) - 24
hook = [E.pill("NZ IN PERTH:", 70, minw=w0, bg=CREAM), E.pill("53 OVERS OF THIS", 92, minw=w0)]
OV = {ov: E.pill(f"OVER {ov}", 96) for _, ov, _ in clips}
fin = [E.pill("OVER 53", 96), E.pill("STILL NOT OUT.", 80, bg=CREAM)]
def stack(im, pills, j, y=1400):
    y = min(y, 1488 - (sum(p.height for p in pills) + 14 * (len(pills) - 1)) / 2)
    h = sum(p.height for p in pills) + 14 * (len(pills) - 1); yy = y - h / 2
    for p in pills: E.paste(im, p, CX, yy + p.height / 2, E.pop(j)); yy += p.height + 14
def draw(i):
    f = fl[i]
    if f[0] == "v":
        _, x, k, j, ov = f; im = E.fr(*x)
        if k == 0 and j < 45: stack(im, hook, j)          # hook over the first ball
        elif k == len(clips) - 1 and j >= len(clips[k][0]) - 22: stack(im, fin, j - (len(clips[k][0]) - 22))
        else: stack(im, [OV[ov]], j - 45 if k == 0 else j)
        if st["ending"] == "ribbon" and i >= n_v - 50: end.overlay(im, i - (n_v - 50))
        return im
    if f[0] == "w": return T(E.fr(*f[1]), E.fr(*f[2]), (f[3] + 1) / WP)
    if "l" not in G: G["l"] = draw(n_v - 1)
    return end.frame(f[2], G["l"])
G = {}
n = len(fl)
os.makedirs("/tmp/run", exist_ok=True)
E.sheet(n, draw, list(range(0, n, max(1, n // 23)))[:23] + [n - 1], f"/tmp/run/{name}-preview.png")
print("frames", n, n / 30, st, [c[1:] for c in clips])
if PREV: sys.exit()
if os.environ.get("TRACK"): track, info = M.game_tracks()[os.environ["TRACK"]]["path"], {"name": os.environ["TRACK"]}   # already logged by pick()
else: track, info = M.pick(name, "fast")
mix = E.Mix(n); E.music_bed(mix, track, n, vol=0.6)
for i, f in enumerate(fl):   # bat knock on each block (the frame the ball phase ends and the field/result starts)
    if f[0] == "v" and f[3] > 0 and fl[i - 1][0] == "v" and E.meta(f[1][0])[int(f[1][1])][0] != "ball" and E.meta(fl[i-1][1][0])[int(fl[i-1][1][1])][0] == "ball" and clips[f[2]][2] == "NO RUN":
        mix.put(E.load_wav(M.sfx("bat")), i, 0.35)
E.render(OUT + name + ".mp4", n, draw, mix)
print("STYLE", st, "TRACK", info["name"])
