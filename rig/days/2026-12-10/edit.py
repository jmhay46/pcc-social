# 2026-12-10 edits.
# A "You can bowl too" (feature reveal): one real bowled delivery. Cold open on the stumps going (about 1.7 s, real
#   speed), a transition, then the SAME delivery from the first tap, continuous to the stumps, each of the game's three
#   taps labelled as it happens (BOWL, PACE, RELEASE), then a stamp ending.
# B "Boundary first ball" (challenge): the real first ball of a fresh exhibition Test, continuous from guard to the
#   result, no cuts; ends on the payoff (ending "none").
import sys, os, json
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import edit as E, music as M, style as S
which, clip = sys.argv[1], sys.argv[2]; OUT = "/home/claude/pcc-social/videos/"
CX = E.W / 2; WP = 10; ZOOM = None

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
        if "l" not in cache:
            im = E.fr(*fl[n_v - 1][1]); overlay(im, fl[n_v - 1][2], fl[n_v - 1][3], fl[n_v - 1][1][1], final=True); cache["l"] = im
        return cache["l"]
    def draw(i):
        f = fl[i]
        if f[0] == "v":
            im = E.fr(*f[1])
            if ZOOM and f[2] in (1, 3): im = E.zoom(im, *zf(f[2], f[1][1]))   # cold open: steady close crop; 2nd ball: one slow eased push-in
            overlay(im, f[2], f[3], f[1][1])
            if st["ending"] == "ribbon" and i >= n_v - 60: end.overlay(im, i - (n_v - 60))
            return im
        if f[0] == "w" and ZOOM:
            ta, tb = fl[i - 1 - f[3]][2], fl[i + WP - f[3]][2]
            a = E.fr(*f[1]); a = E.zoom(a, *zf(ta, f[1][1])) if ZOOM and ta in (1, 3) else a
            b = E.fr(*f[2]); b = E.zoom(b, *zf(tb, f[2][1])) if ZOOM and tb in (1, 3) else b
            return f[4](a, b, (f[3] + 1) / WP)
        if f[0] == "w": return f[4](E.fr(*f[1]), E.fr(*f[2]), (f[3] + 1) / WP)
        return end.frame(f[2], last())
    return draw

ZR = {}
def zf(tag, src):
    if tag != 3 or not ZR: return ZOOM
    z, cx, cy = ZOOM; a, b = ZR["a"], ZR["b"]
    t = E.ease(min(1, max(0, (src - a) / (b - a))))
    return (1 + (z - 1) * t, E.W / 2 + (cx - E.W / 2) * t, E.H / 2 + (cy - E.H / 2) * t)

def at(fl, tag, src):
    return next(i for i, f in enumerate(fl) if f[0] == "v" and f[2] == tag and f[1][1] >= src)

def make_a(st):
    global ZOOM; ZOOM = (3.0, 510, 800)
    m = E.meta(clip); ph = [x[0] if x else None for x in m]
    run = ph.index("runup"); gat = ph.index("gather"); flt = ph.index("flight"); res = ph.index("result")
    hit = int(sys.argv[3])            # frame where the ball hits the stumps (checked by eye)
    c2, hit2 = sys.argv[4], int(sys.argv[5])   # a second real bowled, from a second exhibition match
    m2 = E.meta(c2); ph2 = [x[0] if x else None for x in m2]
    run2 = ph2.index("runup"); res2 = ph2.index("result"); flt2 = ph2.index("flight")
    ZR.update(a=flt2 - 30, b=flt2 + 12)   # push in slowly from the bowler's last strides to the ball nearing the batter
    cold = E.seq(clip, hit - 14, hit + 38)
    full = E.seq(clip, max(0, run - 6), res + 30)
    again = E.seq(c2, max(0, run2 + 6), min(len(m2) - 2, res2 + 60))
    fl, end = assemble([(cold, 1), (full, 2), (again, 3)], st, None)
    you = E.pill("YOU CAN BOWL TOO", 92)
    how = E.pill("HOW?", 80)
    tw = 520
    t1 = E.pill("TAP 1: BOWL", 64, minw=tw, bg=(250, 246, 232)); t2 = E.pill("TAP 2: PACE", 64, minw=tw, bg=(250, 246, 232)); t3 = E.pill("TAP 3: RELEASE", 64, minw=tw, bg=(250, 246, 232))
    gone = E.pill("STUMPS GONE", 84)
    agn = E.pill("NEXT MATCH. AGAIN.", 80)
    taps = E.pill("3 TAPS. STUMPS GONE.", 80)
    Y = 1160
    def ov(im, tag, j, src, final=False):
        if tag == 1: E.paste(im, you, CX, 1420, 1.0 if j == 0 else E.pop(j))
        if tag == 2:
            if src < hit - 2: E.paste(im, how, CX, 335, E.pop(j))
            if run <= src < hit + 4:   # the taps build up as a list, so each stays readable
                E.paste(im, t1, CX, Y - 125, E.pop(int(src - run)))
                if src >= gat: E.paste(im, t2, CX, Y, E.pop(int(src - gat)))
                if src >= flt: E.paste(im, t3, CX, Y + 125, E.pop(int(src - flt)))
            elif src >= hit + 4: E.paste(im, gone, CX, Y, E.pop(int(src - hit - 4)))
        if tag == 3:
            if src < hit2 + 4: E.paste(im, agn, CX, 1250, E.pop(j))
            else: E.paste(im, taps, CX, 1250, E.pop(int(src - hit2 - 4)))
    draw = finish(fl, end, st, ov)
    sfx = [(at(fl, 1, hit) - 1, "stumps"), (at(fl, 2, hit) - 1, "stumps"), (at(fl, 3, hit2) - 1, "stumps"), (at(fl, 3, hit2) + 5, "cheer")]
    return len(fl), draw, sfx

def make_b(st):
    m = E.meta(clip); ph = [x[0] for x in m]
    run = ph.index("runup"); ball = ph.index("ball"); fld = ph.index("field"); r = E.result_frame(clip)
    nxt = next((i for i in range(r, len(ph)) if ph[i] == "runup"), len(ph))
    frames = E.seq(clip, max(4, ball - 22), nxt - 2)   # from the batter at guard (frame 4: the field graphic has gone) (0/0, 0.0 ov) to back at the crease (4/0)
    fl, end = assemble([(frames, 1)], st, "Your turn.")
    hook = E.caption("CHALLENGE:\nhit a boundary off\nthe FIRST ball", 64)
    did = E.pill("FIRST BALL. FOUR.", 86)
    turn = E.caption("Your turn.", 66)
    Y = 1330
    def ov(im, tag, j, src, final=False):
        if src < r: E.paste(im, hook, CX, Y, 1.0 if j == 0 else E.pop(j))
        elif not final: E.paste(im, did, CX, Y - 40, E.pop(int(src - r)))
    draw = finish(fl, end, st, ov)
    sfx = [(at(fl, 1, fld) - 1, "bat"), (at(fl, 1, r), "cheer")]
    return len(fl), draw, sfx


def make_b2(st):
    # v2 after QA: New Zealand batting (not yesterday's set-up), two fresh exhibition Tests, the real first ball of each.
    # Try 1 is beaten; try 2 is a lofted straight drive for four, the ball's long flight sped up with style.ramp.
    c1, c2 = clip, sys.argv[3]
    ph1 = [x[0] for x in E.meta(c1)]; ph2 = [x[0] for x in E.meta(c2)]
    b1 = ph1.index("ball"); r1 = E.result_frame(c1)
    b2 = ph2.index("ball"); f2 = ph2.index("field"); r2 = E.result_frame(c2)
    p1 = E.seq(c1, b1 - 22, r1 + 40)
    p2 = E.seq(c2, b2 - 22, f2 + 8) + S.ramp(c2, f2 + 8, r2, 60) + E.seq(c2, r2, r2 + 58)
    fl, end = assemble([(p1, 1), (p2, 2)], st, "Your turn.")
    hook = E.pill("CHALLENGE:\nFOUR OFF BALL ONE", 84)
    nope = E.pill("NOPE.", 96, bg=(250, 246, 232))
    again = E.pill("NEW MATCH.\nBALL ONE AGAIN.", 84)
    four = E.pill("FOUR. DONE.", 96)
    Y = 1300
    def ov(im, tag, j, src, final=False):
        if final: return
        if tag == 1:
            if src < r1 + 4: E.paste(im, hook, CX, Y, 1.0 if j == 0 else E.pop(j))
            else: E.paste(im, nope, CX, Y, E.pop(int(src - r1 - 4)))
        if tag == 2:
            if src < r2: E.paste(im, again, CX, Y, E.pop(j))
            else: E.paste(im, four, CX, Y, E.pop(int(src - r2)))
    draw = finish(fl, end, st, ov)
    sfx = [(at(fl, 1, r1) + 2, "groan"), (at(fl, 2, f2) - 1, "bat"), (at(fl, 2, r2), "cheer")]
    return len(fl), draw, sfx

name = {"a": "2026-12-10-a-you-can-bowl-too", "b": "2026-12-10-b-boundary-first-ball"}[which]
fmt = {"a": "feature reveal (kit bag, bowling, career)", "b": "challenge / can you"}[which]
force = {}
if "=" in sys.argv[-1]: force = dict(kv.split("=") for kv in sys.argv[-1].split(","))
if os.environ.get("PREVIEW") or os.environ.get("TRACK"): st = force
else: st = S.pick(name, fmt, **force)
n, draw, sfx = (make_a if which == "a" else make_b2)(st)
os.makedirs("/tmp/run", exist_ok=True)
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
print("STYLE", st, "TRACK", info["name"], "frames", n, "secs", n / 30)
