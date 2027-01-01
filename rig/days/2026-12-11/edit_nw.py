# B: "Tailender. One job." Three consecutive real balls to N. Lyall (No.10, 347/8), programme m12d.b863-2.b864-2: block, block, early loft -> BOWLED.
import sys, os
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import edit as E, music as M, style as S
OUT = "/home/claude/pcc-social/videos/"; CX = E.W / 2
name = "2026-12-11-b-one-job"; fmt = "relatable fail"
PREV = os.environ.get("PREVIEW")
st = {"transition": os.environ.get("TR", "pixel"), "ending": os.environ.get("END", "none")} if PREV else {"transition": "pixel", "ending": "none"}   # QA round 1: ribbon repeated 10 Dec E; style-used.csv row fixed by hand
CREAM = (250, 246, 232)
def P(t, sz=80, bg=E.GOLD): return E.pill(t, sz, minw=640, bg=bg)
def ph(c): return [x[0] for x in E.meta(c)]
def block(c, a):
    p = ph(c); b = p.index("ball"); f = p.index("field"); r = E.result_frame(c)
    return S.ramp(c, a, b, 26, hold_start=0.0, hold_end=0.2) + E.seq(c, b, f) + S.ramp(c, f, r, 34, hold_start=0.05, hold_end=0.05) + E.seq(c, r, r + 16), b, r
A1, b1, r1 = block("nw_b1", 14)
A2, b2, r2 = block("nw_b2", 0)
c3 = "nw_b3"; p3 = ph(c3); b3 = p3.index("ball"); r3 = E.result_frame(c3)
A3 = S.ramp(c3, 0, b3, 24, hold_start=0.0, hold_end=0.2) + E.seq(c3, b3, r3) + E.seq(c3, r3, r3 + 66)
end = S.ENDINGS[st["ending"]](cta=None)
WP = 8; T = S.TRANSITIONS[st["transition"]] if st["transition"] in S.TRANSITIONS else S.TRANSITIONS["pixel"]
fl = []
for k, (A, b, r) in enumerate([(A1, b1, r1), (A2, b2, r2), (A3, b3, r3)]):
    if k: fl += [("w", fl[-1][1], A[0], j) for j in range(WP)]
    fl += [("v", x, k, j, b, r) for j, x in enumerate(A)]
n_v = len(fl); fl += [("e", None, j) for j in range(end.n)]
_w = max(E.pill("TAILENDER.", 92).width, E.pill("ONE JOB: SURVIVE.", 64).width) - 24
hook = [E.pill("TAILENDER.", 92, minw=_w), E.pill("ONE JOB: SURVIVE.", 64, minw=_w, bg=CREAM)]
lab = [[P("BALL 1: BLOCK.")], [P("BALL 2: BLOCK.")], [P("BALL 3:")]]
job = [P("ONE JOB.", 92)]
def stack(im, pills, j, y=None):
    y = y or 1320
    h = sum(p.height for p in pills) + 14 * (len(pills) - 1); yy = y - h / 2
    for p in pills: E.paste(im, p, CX, yy + p.height / 2, E.pop(j)); yy += p.height + 14
first = {}
def ov(im, i, f):
    _, x, k, j, b, r = f
    if k == 0 and j < 45: stack(im, hook, j); return
    if k == 2 and x[1] >= r + 22: stack(im, job, int(x[1] - r - 22)); return
    jj = j - 45 if k == 0 else j
    stack(im, lab[k], jj)
def draw(i):
    f = fl[i]
    if f[0] == "v":
        im = E.fr(*f[1]); ov(im, i, f)
        if st["ending"] == "ribbon" and i >= n_v - 50: end.overlay(im, i - (n_v - 50))
        return im
    if f[0] == "w": return T(E.fr(*f[1]), E.fr(*f[2]), (f[3] + 1) / WP)
    if "l" not in first: first["l"] = draw(n_v - 1)
    return end.frame(f[2], first["l"])
n = len(fl)
os.makedirs("/tmp/run", exist_ok=True)
E.sheet(n, draw, list(range(0, n, max(1, n // 23)))[:23] + [n - 1], f"/tmp/run/{name}-preview.png")
if PREV: print("preview", st, n, n / 30); sys.exit()
mix = E.Mix(n)
track, info = M.game_tracks()["game-03"]["path"], {"name": "game-03"}   # picked by music.pick() in render 2 (logged)
E.music_bed(mix, track, n, vol=0.55)
at = lambda k, src: next(i for i, f in enumerate(fl) if f[0] == "v" and f[2] == k and f[1][1] >= src)
for a_, s in [(at(0, b1 + 14), "bat"), (at(1, b2 + 12), "bat"), (at(2, b3 + 12), "swing"), (at(2, r3), "stumps"), (at(2, r3 + 6), "groan")]: mix.put(E.load_wav(M.sfx(s)), a_, 0.6)
E.render(OUT + name + ".mp4", n, draw, mix)
print("STYLE", st, "TRACK", info["name"], "frames", n, n / 30)
