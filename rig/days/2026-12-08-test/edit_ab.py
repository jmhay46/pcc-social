import sys
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import edit as E
from pcc_rig import music as M
from PIL import Image, ImageEnhance
which = sys.argv[1]; OUT = "/home/claude/pcc-social/videos/"
SY = E.SAFE["top"] + 230
CX = (E.SAFE["left"] + E.SAFE["right"]) / 2   # centre of the TikTok-safe column   # caption y inside safe area (below the scoreboard)

def build(segs):
    """segs: list of ('clip', [(clip,f)...]) or ('card', fn(k)->img, n). Wipes of 12 frames between."""
    out = []
    for s in segs: out.append(s)
    return out

def make_a():
    s1 = E.seq("a_b0", 58, 179)            # first ball: beaten
    s2 = E.seq("a_b4", 50, 169)            # fourth ball: bowled
    WP, END = 12, 80
    n1, n2 = len(s1), len(s2); n = n1 + WP + n2 + END
    r1 = E.result_frame("a_b0") - 58; r2 = n1 + WP + E.result_frame("a_b4") - 50
    hook = E.caption("Your Test debut. First ball.", 72, maxw=600)
    beat = E.pill("PLAYED AND MISSED", 92, maxw=780)
    b4 = E.caption("Ball four...", 66)
    duck = E.pill("DEBUT DUCK", 130)
    been = E.caption("We've all been there", 62)
    tag = E.caption("Tag a mate who'd do this", 64)
    cta = E.pill("PLAY FREE", 120); url = E.ptxt("pixelcricketclub.com", 70, E.GOLD)
    last = E.fr(*s2[-1]); ink = Image.new("RGB", (E.W, E.H), E.INK)
    def draw(i):
        if i < n1:
            im = E.fr(*s1[i])
            if i < r1 + 5: E.paste(im, hook, CX, SY, E.pop(i))
            else: E.paste(im, beat, CX, 1180, E.pop(i - r1 - 5))
            return im
        if i < n1 + WP:
            return E.wipe(E.fr(*s1[-1]), E.fr(*s2[0]), (i - n1 + 1) / WP)
        k = i - n1 - WP
        if k < n2:
            im = E.fr(*s2[k])
            if i < r2: E.paste(im, b4, CX, SY, E.pop(k))
            else:
                E.paste(im, duck, CX, 1180, E.pop(i - r2))
                if i >= r2 + 25: E.paste(im, been, CX, SY, E.pop(i - r2 - 25))
            return im
        k -= n2
        bg = E.wipe(last, ink, min(1, (k + 1) / 12))
        if k >= 12:
            E.paste(bg, tag, CX, 640, E.pop(k - 12))
            E.paste(bg, cta, CX, 860, E.pop(k - 12)); E.paste(bg, url, CX, 1030)
        return bg
    return n, draw, [(r1, "ooh"), (r2 - 1, "stumps"), (r2 + 3, "groan")], "test-a-debut-duck", "fast"

def make_b():
    c = "bx_b0"; r = E.result_frame(c)
    hk = E.seq(c, 106, 156); dl = E.seq(c, 40, 140); rv = E.seq(c, 140, 292)
    WP, Q, END = 12, 66, 75
    parts = [("v", hk), ("w",), ("v", dl), ("w",), ("q", Q), ("w",), ("v", rv), ("w",), ("e", END)]
    # flatten to frame list of callables
    fl = []
    def vid(seq_, tag):
        for j, x in enumerate(seq_): fl.append(("v", x, tag, j))
    vid(hk, "hook"); a_end = hk[-1]
    for j in range(WP): fl.append(("w", hk[-1], dl[0], j))
    vid(dl, "del")
    qbg = ImageEnhance.Brightness(E.fr(*dl[-1])).enhance(0.35)
    for j in range(WP): fl.append(("wi", dl[-1], qbg, j))
    for j in range(Q): fl.append(("q", j))
    for j in range(WP): fl.append(("wo", qbg, rv[0], j))
    vid(rv, "rev")
    last = E.fr(*rv[-1]); ink = Image.new("RGB", (E.W, E.H), E.INK)
    for j in range(END): fl.append(("e", j))
    n = len(fl)
    hookt = E.caption("BBL starts Saturday. Rope or catch?", 66)
    again = E.caption("Watch it again", 60)
    qp = E.pill("ROPE OR CATCH?", 110); qc = E.caption("Comment before the reveal", 60)
    four = E.pill("FOUR! IT FOUND THE ROPE", 92, maxw=780)
    cta = E.pill("PLAY FREE", 120); url = E.ptxt("pixelcricketclub.com", 70, E.GOLD)
    call = E.caption("Would you have caught it?", 62)
    rv_res = r - 140
    def draw(i):
        f = fl[i]
        if f[0] == "v":
            im = E.fr(*f[1]); tag, j = f[2], f[3]
            if tag == "hook": E.paste(im, hookt, CX, SY + 860, E.pop(j))
            if tag == "del" and j < 50: E.paste(im, again, CX, SY + 860, E.pop(j))
            if tag == "rev" and j >= rv_res: E.paste(im, four, CX, SY + 860, E.pop(j - rv_res))
            return im
        if f[0] == "w": return E.wipe(E.fr(*f[1]), E.fr(*f[2]), (f[3] + 1) / WP)
        if f[0] == "wi": return E.wipe(E.fr(*f[1]), f[2], (f[3] + 1) / WP)
        if f[0] == "wo": return E.wipe(f[1], E.fr(*f[2]), (f[3] + 1) / WP)
        if f[0] == "q":
            im = qbg.copy(); E.paste(im, qp, CX, 820, E.pop(f[1])); E.paste(im, qc, CX, 1010, E.pop(f[1])); return im
        k = f[1]; bg = E.wipe(last, ink, min(1, (k + 1) / 12))
        if k >= 12:
            E.paste(bg, call, CX, 640, E.pop(k - 12)); E.paste(bg, cta, CX, 860, E.pop(k - 12)); E.paste(bg, url, CX, 1030)
        return bg
    contact = next(i for i, f in enumerate(fl) if f[0] == "v" and f[2] == "del" and E.meta(c)[int(f[1][1])][0] == "field")
    rv0 = next(i for i, f in enumerate(fl) if f[0] == "v" and f[2] == "rev")
    return n, draw, [(contact - 2, "bat"), (rv0 + rv_res, "six")], "test-b-rope-or-catch", "fast"

n, draw, sfx, name, mood = make_a() if which == "a" else make_b()
mix = E.Mix(n)
import os, json
KEEP = {"test-a-debut-duck": ("/tmp/rig/music/chip-752243.wav", {"name": "chip-752243"}), "test-b-rope-or-catch": ("/tmp/rig/music/game-08.wav", {"name": "game-08"})}
track, info = KEEP[name] if os.path.exists(KEEP[name][0]) else M.pick(f"2026-12-08-{name}", mood=mood)
E.music_bed(mix, track, n, vol=0.55)
for at, s in sfx: mix.put(E.load_wav(M.sfx(s)), at, 0.7)
path = OUT + f"2026-12-08-{name}.mp4"
E.sheet(n, draw, list(range(0, n, max(1, n // 17)))[:17] + [n - 1], f"/tmp/run/{name}-preview.png")
E.render(path, n, draw, mix)
print("TRACK", info)
