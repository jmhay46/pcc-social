# Script 1 "Fifty. Then out next ball." Two consecutive real balls from one innings (args: clip_boundary clip_next score_before).
import sys, os
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import edit as E, music as M, style as S
OUT = "/home/claude/pcc-social/videos/"; CX = E.W / 2
name = "2026-12-10-test3-a-fifty-then-out"; fmt = "topical parallel (news vs me)"
c1, c2, before = sys.argv[1], sys.argv[2], sys.argv[3]
force = dict(kv.split("=") for kv in sys.argv[4].split(",")) if len(sys.argv) > 4 else {}
st = force if (os.environ.get("PREVIEW") or os.environ.get("TRACK")) else S.pick(name, fmt, **force)
CREAM = (250, 246, 232)
def P(t, sz=72, bg=E.GOLD): return E.pill(t, sz, minw=700, bg=bg)
def ph(c): return [x[0] for x in E.meta(c)]
def deliv(c, pre, hold, n_fl):
    p = ph(c); b = p.index("ball"); r = E.result_frame(c)
    if "field" in p:
        f = p.index("field"); fr = E.seq(c, b - pre, f + 6) + S.ramp(c, f + 6, r, n_fl, hold_start=0.1, hold_end=0.15)
    else: fr = E.seq(c, b - pre, r)
    return fr + E.seq(c, r, min(len(p) - 1, r + hold)), r, b
A, rA, bA = deliv(c1, 14, 58, 56)
B, rB, bB = deliv(c2, 16, 45, 56)
end = S.ENDINGS[st["ending"]](cta="Tag the mate who does this")
WP = 0 if st["transition"] == "cut" else 8; T = S.TRANSITIONS[st["transition"]]
fl = [("v", x, 0, j, rA, bA) for j, x in enumerate(A)] + [("w", A[-1], B[0], j) for j in range(WP)] + [("v", x, 1, j, rB, bB) for j, x in enumerate(B)]
n_v = len(fl); fl += [("e", None, j) for j in range(end.n)]
news = [P("PERTH TODAY: FIFTY,"), P("THEN OUT NEXT BALL.", bg=CREAM)]
me = [P(f"MY TURN, ON {before}:")]; fifty = [P("FIFTY.")]; nxt = [P("NEXT BALL.")]; gone = [P("GONE.", 96)]
def stack(im, pills, j, y=1260):
    h = sum(p.height for p in pills) + 14 * (len(pills) - 1); yy = y - h / 2
    for p in pills: E.paste(im, p, CX, yy + p.height / 2, 1.0 if j == 0 else E.pop(j)); yy += p.height + 14
def ov(im, k, j, src, r, b, final=False):
    if k == 0:
        if src < b + 10: stack(im, news, j)
        elif src < r: stack(im, me, int(src - b - 10))
        elif src < r + 22: stack(im, fifty, int(src - r), 1420)   # over the FOUR!, gone before the celebration
    else:
        if src < r: stack(im, nxt, j)
        else: stack(im, gone, 1 if final else int(src - r))
cache = {}
def last():
    if "l" not in cache:
        f = fl[n_v - 1]; im = E.fr(*f[1]); ov(im, f[2], f[3], f[1][1], f[4], f[5], True); cache["l"] = im
    return cache["l"]
def draw(i):
    f = fl[i]
    if f[0] == "v":
        im = E.fr(*f[1]); ov(im, f[2], f[3], f[1][1], f[4], f[5]); return im
    if f[0] == "w": return T(E.fr(*f[1]), E.fr(*f[2]), (f[3] + 1) / WP)
    return end.frame(f[2], last())
n = len(fl)
os.makedirs("/tmp/run", exist_ok=True)
E.sheet(n, draw, list(range(0, n, max(1, n // 17)))[:17] + [n - 1], f"/tmp/run/{name}-preview.png")
if os.environ.get("PREVIEW"): print("preview", st, n, n / 30); sys.exit()
mix = E.Mix(n)
if os.environ.get("TRACK"):
    info = dict(name=os.environ["TRACK"]); track = M.chiptune(int(info["name"][5:]))[0] if info["name"].startswith("chip-") else M.game_tracks()[info["name"]]["path"]
else: track, info = M.pick(name, mood="fast")
E.music_bed(mix, track, n, vol=0.55)
at = lambda k, src: next(i for i, f in enumerate(fl) if f[0] == "v" and f[2] == k and f[1][1] >= src)
for a_, s in [(at(0, bA + 14), "bat"), (at(0, rA), "cheer"), (at(1, bB + 14), "bat"), (at(1, rB), "groan")]: mix.put(E.load_wav(M.sfx(s)), a_, 0.6)
E.render(OUT + name + ".mp4", n, draw, mix)
print("STYLE", st, "TRACK", info["name"], "frames", n, n / 30)
