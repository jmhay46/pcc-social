# Clayton-debut video 2: "The green cap" (story-mode moment). Road to Glory level 25, the Test debut at the Gabba:
# the cap presentation (dialogue cut between lines; segments use alias clip names because the cuts are between lines of a
# cutscene, not inside a play), "Open. I'll bat time.", then the real first ball, continuous (beaten). Full end card.
import sys, os
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import edit as E, music as M, style as S
OUT = "/home/claude/pcc-social/videos/"; CX = E.W / 2; WP = 10
name = "2026-12-10-c-the-green-cap"; fmt = "story-mode moment"
force = dict(kv.split("=") for kv in sys.argv[1].split(",")) if len(sys.argv) > 1 else {}
st = force if (os.environ.get("PREVIEW") or os.environ.get("TRACK")) else S.pick(name, fmt, **force)
segs = [(E.seq("st25_c", 520, 600), "c"), (E.seq("st25_b", 598, 672), "b"),
        (E.seq("st25_o", 990, 1040), "o"), (E.seq("st25_m", 1238, 1336), "m")]
T = S.TRANSITIONS[st["transition"]]; end = S.ENDINGS[st["ending"]](cta="Play the story free")
fl = []
for pi, (frames, tag) in enumerate(segs):
    if pi:
        for j in range(WP): fl.append(("w", segs[pi - 1][0][-1], frames[0], j))
    for j, x in enumerate(frames): fl.append(("v", x, tag, j))
for j in range(end.n): fl.append(("e", None, j))
n_v = sum(1 for f in fl if f[0] != "e")
hook = E.pill("PERTH DEBUTANT: A TON.", 64, minw=680)
hook2 = E.pill("YOUR DEBUT STARTS HERE.", 64, minw=680, bg=(250, 246, 232))
big = E.pill("\"IT'S TOO BIG.\"", 84, bg=(250, 246, 232), minw=640)
grow = E.pill("YOU GROW INTO IT.", 84, bg=(250, 246, 232), minw=640)
bat = E.pill("\"I'LL BAT TIME.\"", 84, bg=(250, 246, 232))
ball1 = E.pill("BALL ONE", 84)
cap463 = E.pill("\"NO. 463. PUT IT ON.\"", 76, bg=(250, 246, 232))
still = E.pill("STILL THERE.", 84)
Y = 330
def ov(im, tag, j, src):
    if tag == "c":
        if j < 46: E.paste(im, hook, CX, Y - 50, 1.0 if j == 0 else E.pop(j)); E.paste(im, hook2, CX, Y + 55, 1.0 if j == 0 else E.pop(j))
        else: E.paste(im, cap463, CX, Y, E.pop(j - 46))
    if tag == "b":
        E.paste(im, big, CX, Y - 20, E.pop(j))
        if src >= 640: E.paste(im, grow, CX, Y + 100, E.pop(int(src - 640)))
    if tag == "o" and src >= 1016: E.paste(im, bat, CX, Y, E.pop(int(src - 1016)))
    if tag == "m":
        if src < 1290: E.paste(im, ball1, CX, Y, E.pop(j))
        else: E.paste(im, still, CX, 1300, E.pop(int(src - 1290)))
cache = {}
def last():
    if "l" not in cache:
        f = fl[n_v - 1]; im = E.fr(*f[1]); ov(im, f[2], f[3], f[1][1]); cache["l"] = im
    return cache["l"]
def draw(i):
    f = fl[i]
    if f[0] == "v":
        im = E.fr(*f[1]); ov(im, f[2], f[3], f[1][1]); return im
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
    track, info = M.pick(name, mood="calm")
E.music_bed(mix, track, n, vol=0.55)
at = lambda tag, src: next(i for i, f in enumerate(fl) if f[0] == "v" and f[2] == tag and f[1][1] >= src)
for a_, s in [(at("m", 1290), "ooh"), (n_v, "applause")]: mix.put(E.load_wav(M.sfx(s)), a_, 0.6)
E.render(OUT + name + ".mp4", n, draw, mix)
print("STYLE", st, "TRACK", info["name"], "frames", n, n / 30)
