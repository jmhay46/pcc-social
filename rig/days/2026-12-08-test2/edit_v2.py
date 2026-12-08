# Re-cut of tonight's two after Michael's feedback: no smash cuts inside a play (each delivery runs on continuously
# to its result, sped up in the middle with style.ramp), and transitions/endings chosen by style.pick so the two differ.
import sys, os
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import edit as E, music as M, style as S
which = sys.argv[1]; OUT = "/home/claude/pcc-social/videos/"
CX = E.W / 2; LOW = 1385; WP = 10

def assemble(parts, st, cta):
    """parts: list of (frames, tag). Transition from style between parts, then the ending."""
    T = S.TRANSITIONS[st["transition"]]; end = S.ENDINGS[st["ending"]](cta=cta)
    fl = []
    for pi, (frames, tag) in enumerate(parts):
        if pi and st["transition"] != "cut":
            for j in range(WP): fl.append(("w", parts[pi - 1][0][-1], frames[0], j, T))
        for j, x in enumerate(frames): fl.append(("v", x, tag, j))
    last = parts[-1][0][-1]
    for j in range(end.n): fl.append(("e", last, j))
    return fl, end

def make_a(st):
    P = "t2f"; parts = []
    for k, n_out in ((0, 84), (1, None), (2, 96)):
        c = f"{P}_b{k}"; ph = [x[0] for x in E.meta(c)]; b0 = ph.index("ball"); r = E.result_frame(c)
        tail = 70 if k == 2 else 22
        fr = S.ramp(c, b0 - 12, r + tail, n_out) if n_out else E.seq(c, b0 - 12, r + tail)
        parts.append((fr, k))
    fl, end = assemble(parts, st, "How many balls would you last?")
    hook = E.caption("Perth Test tomorrow.\nSurvive one over?", 62)
    balls = [E.pill(f"BALL {k + 1} OF 6", 84) for k in range(6)]
    gone = E.pill("GONE ON BALL 3", 90)
    r2 = E.result_frame(f"{P}_b2")
    n_v = sum(1 for f in fl if f[0] != "e")
    def draw(i):
        f = fl[i]
        if f[0] == "v":
            im = E.fr(*f[1]); k, j = f[2], f[3]
            if k == 0 and j < 50: E.paste(im, hook, CX, 1160, 1.0 if j == 0 else E.pop(j))
            if k == 2 and f[1][1] >= r2 + 18: E.paste(im, gone, CX, LOW, E.pop(int(f[1][1] - r2 - 18)))
            else: E.paste(im, balls[k], CX, LOW, E.pop(j) if k else 1.0)
            if st["ending"] == "ribbon" and i >= n_v - 60: end.overlay(im, i - (n_v - 60))
            return im
        if f[0] == "w": return f[4](E.fr(*f[1]), E.fr(*f[2]), (f[3] + 1) / WP)
        return end.frame(f[2], draw_last())
    cache = {}
    def draw_last():
        if "l" not in cache: cache["l"] = E.fr(*fl[n_v - 1][1])
        return cache["l"]
    sfx = []
    for k in range(3):
        i0 = next(i for i, f in enumerate(fl) if f[0] == "v" and f[2] == k)
        c = f"{P}_b{k}"; ph = [x[0] for x in E.meta(c)]
        tgt = ph.index("field") if "field" in ph else E.result_frame(c)
        j = next(i for i in range(i0, len(fl)) if fl[i][0] == "v" and fl[i][1][1] >= tgt)
        sfx.append((j - 1, "bat" if "field" in ph else "ooh"))
    j = next(i for i, f in enumerate(fl) if f[0] == "v" and f[2] == 2 and f[1][1] >= r2)
    sfx.append((j, "groan"))
    return len(fl), draw, sfx, "test2-a-survive-one-over-v2"

def make_b(st):
    e, l, p = "t2c_b0", "t2c_b1", "t2c_b2"; rp = E.result_frame(p)
    parts = [(S.ramp(e, 70, 292, 104), "early"), (E.seq(l, 26, 104), "late"), (S.ramp(p, 54, rp + 40, 104), "perfect")]
    fl, end = assemble(parts, st, "Which one are you?")
    hook = E.caption("Same over.\nThree timings.", 62)
    lab = {"early": E.pill("1. SWING EARLY", 88, minw=560), "late": E.pill("2. SWING LATE", 88, minw=560),
           "perfect": E.pill("3. ON TIME", 88, minw=560)}
    which1 = E.caption("Which one are you?", 58)
    n_v = sum(1 for f in fl if f[0] != "e")
    def draw(i):
        f = fl[i]
        if f[0] == "v":
            im = E.fr(*f[1]); tag, j = f[2], f[3]
            if tag == "early" and j < 60: E.paste(im, hook, CX, 1160, 1.0 if j == 0 else E.pop(j))
            E.paste(im, lab[tag], CX, LOW, 1.0 if (tag == "early" and j == 0) else E.pop(j))
            if tag == "perfect" and f[1][1] >= rp + 8: E.paste(im, which1, CX, 1110, E.pop(int(f[1][1] - rp - 8)))
            if st["ending"] == "ribbon" and i >= n_v - 60: end.overlay(im, i - (n_v - 60))
            return im
        if f[0] == "w": return f[4](E.fr(*f[1]), E.fr(*f[2]), (f[3] + 1) / WP)
        return end.frame(f[2], draw_last())
    cache = {}
    def draw_last():
        if "l" not in cache: cache["l"] = E.fr(*fl[n_v - 1][1])
        return cache["l"]
    sfx = []
    for tag, c in (("early", e), ("perfect", p)):
        ph = [x[0] for x in E.meta(c)]; tgt = ph.index("field")
        sfx.append((next(i for i, f in enumerate(fl) if f[0] == "v" and f[2] == tag and f[1][1] >= tgt) - 1, "bat"))
    sfx.append((next(i for i, f in enumerate(fl) if f[0] == "v" and f[2] == "late" and f[1][1] >= E.result_frame(l)) - 1, "stumps"))
    sfx.append((next(i for i, f in enumerate(fl) if f[0] == "v" and f[2] == "perfect" and f[1][1] >= rp), "six"))
    return len(fl), draw, sfx, "test2-b-three-timings-v2"

name = f"2026-12-08-test2-{'a-survive-one-over' if which == 'a' else 'b-three-timings'}-v2"
fmt = "challenge / can you" if which == "a" else "explainer / how it works"
st = S.pick(name, fmt, **({"transition": "push", "ending": "stamp"} if which == "a" else {}))
n, draw, sfx, nm = (make_a if which == "a" else make_b)(st)
E.sheet(n, draw, list(range(0, n, max(1, n // 17)))[:17] + [n - 1], f"/tmp/run/{nm}-preview.png")
mix = E.Mix(n)
track, info = M.pick(name, mood="fast")
E.music_bed(mix, track, n, vol=0.55)
for at, s in sfx: mix.put(E.load_wav(M.sfx(s)), at, 0.7)
E.render(OUT + name + ".mp4", n, draw, mix)
print("STYLE", st, "TRACK", info["name"], "frames", n)
