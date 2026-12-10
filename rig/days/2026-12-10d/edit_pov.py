# "POV: you're Jack Clayton" (Michael asked for the real name, 10 Dec). Part 1: the game's own Road to Glory cap
# presentation with the story player named Jack Clayton, steady close crop (the game's dialogue box is cropped out
# because its cap number is the game's, not his); our captions tell the real story (No. 474, "Huss presented me with my
# cap and I was crying"). Part 2: exhibition Test AUS v NZ, No.3 renamed Jack Clayton; live balls in the game innings,
# each continuous; plain cuts only between deliveries. Clips/labels listed in MONTAGE below (set after recording).
import sys, os, json
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import edit as E, music as M, style as S
OUT = "/home/claude/pcc-social/videos/"; CX = E.W / 2
name = "2026-12-10-e-pov-jack-clayton"; fmt = "POV text over one play"
force = dict(kv.split("=") for kv in sys.argv[1].split(",")) if len(sys.argv) > 1 else {}
st = force if (os.environ.get("PREVIEW") or os.environ.get("TRACK")) else S.pick(name, fmt, **force)
MONTAGE = json.load(open(os.path.join(os.path.dirname(__file__), "montage.json")))
ZC = (1.75, 420, 690)
GOLD, CREAM = E.GOLD, (250, 246, 232)
def P(t, sz=70, bg=GOLD): return E.pill(t, sz, minw=700 if sz <= 70 else 0, bg=bg)
Y = 1250
cap = [(552, 600, [P("JACK CLAYTON: 144 ON\nTEST DEBUT IN PERTH."), P("POV: YOU'RE HIM.", bg=CREAM)]),
       (600, 690, [P("BAGGY GREEN NO. 474.")])]
fl = []
for a, b, pills in cap:
    for j, s in enumerate(range(a, b)): fl.append(("c", ("stj", s), pills, j))
T = S.TRANSITIONS[st["transition"]] if st["transition"] != "cut" else None
for mi, m in enumerate(MONTAGE):
    c = m["clip"]; ph = [x[0] for x in E.meta(c)]; bl = ph.index("ball"); r = E.result_frame(c)
    frames = E.seq(c, bl - m.get("pre", 14), bl) + (E.seq(c, bl, ph.index("field") + 8) + S.ramp(c, ph.index("field") + 8, r, max(20, int((r - ph.index("field") - 8) / 2.0))) if "field" in ph else E.seq(c, bl, r)) + E.seq(c, r, r + m.get("hold", 16))
    pills = [P(t, m.get("size", 70), bg=GOLD if k == 0 else CREAM) for k, t in enumerate(m["text"])]
    after = [P(t, m.get("asize", 80), bg=GOLD if k == 0 else CREAM) for k, t in enumerate(m.get("after", []))]
    if mi == 0 and T:
        for j in range(10): fl.append(("w", ("stj", 689), frames[0], j))
    for j, x in enumerate(frames): fl.append(("m", x, pills, j, r, after, m.get("ay", Y), m.get("clear", False)))
end = S.ENDINGS[st["ending"]](cta=None)
n_v = len(fl)
for j in range(end.n): fl.append(("e", None, j))
Y = 1250
def stack(im, pills, j, y=Y):
    h = sum(p.height for p in pills) + 14 * (len(pills) - 1); yy = y - h / 2
    for p in pills: E.paste(im, p, CX, yy + p.height / 2, 1.0 if j == 0 else E.pop(j)); yy += p.height + 14
def draw(i):
    f = fl[i]
    if f[0] == "c":
        im = E.zoom(E.fr(*f[1]), *ZC); stack(im, f[2], f[3], 340); return im
    if f[0] == "m":
        im = E.fr(*f[1]); src = f[1][1]
        if src >= f[4] and f[7]: pass   # leave the game's own result/celebration clear
        elif f[5] and src >= f[4]: stack(im, f[5], int(src - f[4]), f[6])
        else: stack(im, f[2], f[3])
        if st["ending"] == "ribbon" and i >= n_v - 60: end.overlay(im, i - (n_v - 60))
        return im
    if f[0] == "w": return T(E.zoom(E.fr(*f[1]), *ZC), E.fr(*f[2]), (f[3] + 1) / 10)
    return end.frame(f[2], draw(n_v - 1))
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
for i, f in enumerate(fl):
    if f[0] == "m" and f[3] == 0:
        pass
E.render(OUT + name + ".mp4", n, draw, mix)
print("STYLE", st, "TRACK", info["name"], "frames", n, n / 30)
