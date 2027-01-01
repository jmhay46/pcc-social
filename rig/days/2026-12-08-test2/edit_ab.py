# Test run 2 edits. a: survive one over (t2a_b0..b5, the real first over in order). b: early / late / on time (t2c_b0..b2, consecutive balls).
import sys, os
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import edit as E
from pcc_rig import music as M
from pcc_rig.endcard import EndCard
from PIL import ImageEnhance
which = sys.argv[1]; OUT = "/home/claude/pcc-social/videos/"
CX = E.W / 2; LOW = 1385; WP = 10; END = 90

def timeline(parts):
    """parts: ('v', [(clip,f)...], tag) clips; a wipe of WP frames is put between consecutive parts."""
    fl = []
    for pi, p in enumerate(parts):
        if pi:
            prev_last = parts[pi - 1][1][-1]
            for j in range(WP): fl.append(("w", prev_last, p[1][0], j))
        for j, x in enumerate(p[1]): fl.append(("v", x, p[2], j))
    return fl

def endcard_frames(fl, last, cta):
    card = EndCard(cta=cta)
    for j in range(END): fl.append(("e", last, j))
    return card

def make_a():
    # t2f: the first over of a fresh Test (the over before, t2a, was six quiet dots; cold read said "no danger, so what?").
    # Out on ball 3, so the video ends there: "GONE".
    P = "t2f"; NB = 3
    parts = []
    for k in range(NB):
        c = f"{P}_b{k}"; m = E.meta(c); ph = [x[0] for x in m]
        b0 = ph.index("ball"); r = E.result_frame(c); f0 = ph.index("field") if "field" in ph else r
        if r - f0 <= 40: s = E.seq(c, b0 - 12, r + 30)
        else: s = E.seq(c, b0 - 12, f0 + 34) + E.seq(c, r, r + 24)
        parts.append(("v", s, k))
    fl = timeline(parts)
    lastclip = parts[-1][1][-1]
    for j in range(50): fl.append(("hold", lastclip, j))
    card = endcard_frames(fl, lastclip, "How many balls would you last?")
    hook = E.caption("Perth Test tomorrow.\nSurvive one over?", 62)
    balls = [E.pill(f"BALL {k + 1} OF 6", 84) for k in range(6)]
    surv = E.pill("GONE!", 140); maiden = E.caption("Out on ball 3.", 62)
    dim = {}
    def draw(i):
        f = fl[i]
        if f[0] == "v":
            im = E.fr(*f[1]); k, j = f[2], f[3]
            if k == 0 and j < 50: E.paste(im, hook, CX, 1160, 1.0 if j == 0 else E.pop(j))
            E.paste(im, balls[k], CX, LOW, E.pop(j) if k else 1.0)
            return im
        if f[0] == "w": return E.wipe(E.fr(*f[1]), E.fr(*f[2]), (f[3] + 1) / WP)
        if f[0] == "hold":
            if "d" not in dim: dim["d"] = ImageEnhance.Brightness(E.fr(*f[1])).enhance(0.45)
            im = dim["d"].copy(); E.paste(im, surv, CX, 1120, E.pop(f[2])); E.paste(im, maiden, CX, 1290, E.pop(f[2]))
            return im
        k = f[2]; base = dim.get("d") or E.fr(*f[1])
        return E.wipe(base, card.frame(k), (k + 1) / 12) if k < 12 else card.frame(k)
    sfx = []
    for k in range(NB):
        i0 = next(i for i, f in enumerate(fl) if f[0] == "v" and f[2] == k)
        c = f"{P}_b{k}"; ph = [x[0] for x in E.meta(c)]; first = fl[i0][1][1]
        if "field" in ph: sfx.append((i0 + int(ph.index("field") - first) - 1, "bat"))
        else: sfx.append((i0 + int(E.result_frame(c) - first), "ooh"))
    i2 = next(i for i, f in enumerate(fl) if f[0] == "v" and f[2] == 2)
    sfx.append((i2 + int(E.result_frame(f"{P}_b2") - fl[i2][1][1]), "groan"))
    return len(fl), draw, sfx, "test2-a-survive-one-over", "fast"

def make_b():
    e, l, p = "t2c_b0", "t2c_b1", "t2c_b2"
    rp = E.result_frame(p)
    parts = [("v", E.seq(e, 70, 140) + E.seq(e, 262, 292), "early"),
             ("v", E.seq(l, 26, 104), "late"),
             ("v", E.seq(p, 54, rp + 34), "perfect")]
    fl = timeline(parts)
    lastclip = parts[-1][1][-1]
    card = endcard_frames(fl, lastclip, "Which one are you?")
    hook = E.caption("Same over.\nThree timings.", 62)
    lab = {"early": E.pill("1. SWING EARLY", 88, minw=560), "late": E.pill("2. SWING LATE", 88, minw=560),
           "perfect": E.pill("3. ON TIME", 88, minw=560)}
    which1 = E.caption("Which one are you?", 58)
    def draw(i):
        f = fl[i]
        if f[0] == "v":
            im = E.fr(*f[1]); tag, j = f[2], f[3]
            if tag == "early" and j < 60: E.paste(im, hook, CX, 1160, 1.0 if j == 0 else E.pop(j))
            E.paste(im, lab[tag], CX, LOW, 1.0 if (tag == "early" and j == 0) else E.pop(j))
            if tag == "perfect" and f[1][1] >= rp + 8: E.paste(im, which1, CX, 1040 + 0, E.pop(int(f[1][1] - rp - 8)))
            return im
        if f[0] == "w": return E.wipe(E.fr(*f[1]), E.fr(*f[2]), (f[3] + 1) / WP)
        k = f[2]
        return E.wipe(E.fr(*f[1]), card.frame(k), (k + 1) / 12) if k < 12 else card.frame(k)
    sfx = []
    for tag, c in (("early", e), ("perfect", p)):
        i0 = next(i for i, f in enumerate(fl) if f[0] == "v" and f[2] == tag)
        ph = [x[0] for x in E.meta(c)]; sfx.append((i0 + int(ph.index("field") - fl[i0][1][1]) - 1, "bat"))
    il = next(i for i, f in enumerate(fl) if f[0] == "v" and f[2] == "late")
    sfx.append((il + E.result_frame(l) - 26 - 1, "stumps"))
    sfx.append((next(i for i, f in enumerate(fl) if f[0] == "v" and f[2] == "perfect") + rp - 54, "six"))
    return len(fl), draw, sfx, "test2-b-three-timings", "fast"

n, draw, sfx, name, mood = make_a() if which == "a" else make_b()
mix = E.Mix(n)
path = OUT + f"2026-12-08-{name}.mp4"
os.makedirs("/tmp/run", exist_ok=True)
E.sheet(n, draw, list(range(0, n, max(1, n // 17)))[:17] + [n - 1], f"/tmp/run/{name}-preview.png")
if len(sys.argv) > 2 and sys.argv[2] == "preview": print("n", n, n / 30); sys.exit()
track, info = M.pick(f"2026-12-08-{name}", mood=mood)
E.music_bed(mix, track, n, vol=0.55)
for at, s in sfx: mix.put(E.load_wav(M.sfx(s)), at, 0.7)
E.render(path, n, draw, mix)
print("TRACK", info, "frames", n)
