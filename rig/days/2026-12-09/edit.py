# 2026-12-09 edits. A: "First ball nerves" (relatable fail, one continuous delivery). B: "Four or caught?" (question, two
# consecutive real balls from one T20 innings, each continuous from run-up to result; cut only between deliveries).
import sys, os
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import edit as E, music as M, style as S
which = sys.argv[1]; OUT = "/home/claude/pcc-social/videos/"
CX = E.W / 2; WP = 10

def phases(c):
    ph = [x[0] for x in E.meta(c)]
    return ph, ph.index("ball"), (ph.index("field") if "field" in ph else None), E.result_frame(c)

def assemble(parts, st, cta):
    T = S.TRANSITIONS[st["transition"]]; end = S.ENDINGS[st["ending"]](cta=cta)
    fl = []
    for pi, (frames, tag) in enumerate(parts):
        if pi and st["transition"] != "cut":
            for j in range(WP): fl.append(("w", parts[pi - 1][0][-1], frames[0], j, T))
        for j, x in enumerate(frames): fl.append(("v", x, tag, j))
    last = parts[-1][0][-1]
    for j in range(end.n): fl.append(("e", last, j))
    return fl, end

def finish(fl, end, st, overlay):
    n_v = sum(1 for f in fl if f[0] != "e"); cache = {}
    def last():
        if "l" not in cache: cache["l"] = E.fr(*fl[n_v - 1][1])
        return cache["l"]
    def draw(i):
        f = fl[i]
        if f[0] == "v":
            im = E.fr(*f[1]); overlay(im, f[2], f[3], f[1][1])
            if st["ending"] == "ribbon" and i >= n_v - 60: end.overlay(im, i - (n_v - 60))
            return im
        if f[0] == "w": return f[4](E.fr(*f[1]), E.fr(*f[2]), (f[3] + 1) / WP)
        return end.frame(f[2], last())
    return draw

def at(fl, tag, src):
    return next(i for i, f in enumerate(fl) if f[0] == "v" and f[2] == tag and f[1][1] >= src)

def make_b(st):
    c1, c2 = "d9b_b7", "d9b_b8"
    _, b1, f1, r1 = phases(c1); _, b2, f2, r2 = phases(c2)
    parts = [(E.seq(c1, b1 - 24, r1 + 24), 1), (E.seq(c2, b2 - 24, r2 + 75), 2)]
    fl, end = assemble(parts, st, "Called it?")
    q1 = E.caption("Big shot coming.\nFour or caught?", 62)
    q2 = E.caption("Next ball.\nFour or caught?", 62)
    called = E.caption("Did you call it?", 62)
    def ov(im, tag, j, src):
        if tag == 1 and src < r1: E.paste(im, q1, CX, 1160, 1.0 if j == 0 else E.pop(j))
        if tag == 2 and src < r2: E.paste(im, q2, CX, 1160, E.pop(j))
        if tag == 2 and src >= r2 + 20: E.paste(im, called, CX, 1160, E.pop(int(src - r2 - 20)))
    draw = finish(fl, end, st, ov)
    sfx = [(at(fl, 1, f1) - 1, "bat"), (at(fl, 1, r1), "cheer"), (at(fl, 2, f2) - 1, "bat"), (at(fl, 2, r2), "groan")]
    return len(fl), draw, sfx

def make_a(st):
    c = sys.argv[2]
    ph, b, _, r = phases(c)
    start = b - 44
    # the delivery, continuous at real speed from run-up to the stumps on the ground; then the replay of the same
    # ball at half speed (labelled REPLAY: the dismissal is the point), then the ending.
    live = E.seq(c, start, r + 76)
    rep = [(c, b - 12 + k * 0.5) for k in range(2 * (r + 14 - (b - 12)))]
    fl, end = assemble([(live, 1), (rep, 2)], st, "Tag the mate who does this")
    hook = E.caption("Me on the first ball\nof the Test", 62)
    duck = E.pill("GOLDEN DUCK", 96)
    replay = E.pill("REPLAY", 72)
    late = E.caption("Swung way too late", 58)
    def ov(im, tag, j, src):
        if tag == 1 and src < r + 24: E.paste(im, hook, CX, 1160, 1.0 if j == 0 else E.pop(j))
        if tag == 1 and src >= r + 24: E.paste(im, duck, CX, 1160, E.pop(int(src - r - 24)))
        if tag == 2: E.paste(im, replay, CX, 1160, E.pop(j))
        if tag == 2 and j >= 8: E.paste(im, late, CX, 1290, E.pop(j - 8))
    draw = finish(fl, end, st, ov)
    sfx = [(at(fl, 1, r) - 1, "stumps"), (at(fl, 1, r) + 6, "groan"), (at(fl, 2, r) - 1, "stumps")]
    return len(fl), draw, sfx

name = {"a": "2026-12-09-a-first-ball-nerves", "b": "2026-12-09-b-four-or-caught"}[which]
fmt = {"a": "relatable fail", "b": "question (genuinely open)"}[which]
force = {}
if len(sys.argv) > 3: force = dict(kv.split("=") for kv in sys.argv[3].split(","))
st = force if os.environ.get("TRACK") else S.pick(name, fmt, **force)
n, draw, sfx = (make_a if which == "a" else make_b)(st)
import os; os.makedirs("/tmp/run", exist_ok=True)
E.sheet(n, draw, list(range(0, n, max(1, n // 17)))[:17] + [n - 1], f"/tmp/run/{name}-preview.png")
if os.environ.get("PREVIEW"): print("preview only", st, n); sys.exit()
mix = E.Mix(n)
if os.environ.get("TRACK"):
    info = dict(name=os.environ["TRACK"])
    track = M.chiptune(int(info["name"][5:]))[0] if info["name"].startswith("chip-") else M.game_tracks()[info["name"]]["path"]
else:
    track, info = M.pick(name, mood="fast")
E.music_bed(mix, track, n, vol=0.55)
for a_, s in sfx: mix.put(E.load_wav(M.sfx(s)), a_, 0.7)
E.render(OUT + name + ".mp4", n, draw, mix)
print("STYLE", st, "TRACK", info["name"], "frames", n)
