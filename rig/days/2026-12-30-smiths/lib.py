# 28 Dec 2026: shared pieces for the six blended shorts (Michael: "a blend of memes/relatable/reference to real events").
import sys, random, math; sys.path.insert(0, "/home/claude/pcc-social/rig"); sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-26")
import comp as C
from comp import E, short
from PIL import Image, ImageDraw
W2 = E.W / 2
class Vid(C.Video):
    def __init__(s, minw=620): super().__init__(minw); s.sfx = []; s.last = None
    def cut(s, n, who, bg=None, extra=None, cheer=False, front=None):
        """a character cutaway: who = [(id, [poses], x, scale, swap)]"""
        bg = bg or C.stand
        def fn(k):
            g = bg()
            if extra: extra(g, k)
            for w in who:
                cid, ps, x, sc, sw = w[:5]; hop = w[5] if len(w) > 5 else 0; ft = w[6] if len(w) > 6 else 1262
                C.put(g, C.spr(cid, ps[(k // sw) % len(ps)], k, sc), x, ft - int(hop * abs(math.sin(k * .33))), sc)
            if front: front(g, k)
            return g.convert("RGB")
        t = s.add(n, fn)
        if cheer: s.sfx.append((t, "cheer", 0.3))
        s.last = lambda: fn(n - 1)
        return t
    def ball(s, c, pre=16, hold=34, flight=26, over=None):
        m = [x[0] for x in E.meta(c)]
        if "ball" not in m:      # a bowling clip (you bowl): run-up to result, no field view split
            r = m.index("result"); n = len(m); fr = E.seq(c, max(0, r - pre), r); res = len(fr); fr += E.seq(c, r, min(r + hold, n - 1))
            z = lambda g: g.crop((285, 420, 748, 1244)).resize((C.W, C.H), Image.NEAREST)      # close in on the pitch: no scoreboard or bowling buttons in the junior game
            t = s.game(fr, over=lambda g, k: z(g))
            s.sfx += [(t + res, "stumps", 0.35), (t + res + 10, "groan", 0.22)]; s.last = lambda: z(E.fr(*fr[-1]).convert("RGB")); return t, t + res
        b, f, r, n, run = short._phases(c); fr = E.seq(c, max(run, b - pre), f if f else r); hit = len(fr) - 1
        if f: fr += short._ramp(c, f, r, flight)
        res = len(fr); fr += E.seq(c, r, min(r + hold, n - 1)); t = s.game(fr, over=over)
        if "BOWLED" not in (E.meta(c)[min(r + 10, n - 1)][1] or "").upper(): s.sfx.append((t + hit, "bat", 0.28))
        for nm, dt, g in short._sfx_for(c, r): s.sfx.append((t + res + dt, nm, g))
        s.last = lambda: E.fr(*fr[-1]).convert("RGB")
        return t, t + res
    def close(s, lines, n=54, cy=1400):
        L = s.last().convert("RGB"); D = Image.blend(L, Image.new("RGB", L.size, (10, 10, 16)), 0.5)
        t = s.add(n, lambda k: D if k >= 6 else Image.blend(L, D, (k + 1) / 7)); s.text(t, t + n, lines, cy); return t
def snake(y0, x0=60, x1=1020, amp=34):
    """a beer snake: a long stack of plastic cups held over the crowd, waving"""
    def f(g, k):
        d = ImageDraw.Draw(g)
        for i, x in enumerate(range(x0, x1, 22)):
            y = y0 + math.sin(i * .32 + k * .22) * amp; h = 30
            d.rectangle([x, y - h, x + 20, y + h], fill=(236, 240, 244)); d.rectangle([x, y - h, x + 5, y + h], fill=(178, 190, 204)); d.rectangle([x + 7, y - h + 12, x + 18, y + h - 14], fill=(240, 196, 84))
    return f
def beachball(g, k, ph=0, x0=-60):
    d = ImageDraw.Draw(g); x = x0 + (k * 15 + ph) % 1240; y = 470 - abs(math.sin((k + ph) * .11)) * 300; r = 62
    cols = [(214, 60, 60), (250, 250, 245), (240, 190, 60), (60, 120, 200)]; s = 12
    for a in range(-r, r, s):
        for b in range(-r, r, s):
            if (a + 6) ** 2 + (b + 6) ** 2 < r * r: d.rectangle([x + a, y + b, x + a + s - 1, y + b + s - 1], fill=cols[int((math.atan2(b + 6, a + 6) + k * .12) / (math.pi / 2)) % 4])
def cups(g, k, n=9, seed=4):
    """plastic cups flying"""
    d = ImageDraw.Draw(g); r = random.Random(seed)
    for _ in range(n):
        x0, v, h, p = r.randint(0, 1080), r.randint(-9, 9), r.randint(300, 620), r.randint(0, 40); a = ((k + p) % 40) / 40
        x = x0 + v * a * 40; y = 900 - 4 * h * a * (1 - a); d.rectangle([x, y, x + 24, y + 34], fill=(240, 242, 246)); d.rectangle([x, y, x + 24, y + 7], fill=(190, 200, 212))
def board(text, x, y, px=90):
    im = C.sign(text, px)
    return lambda g, k: g.alpha_composite(im, (int(x - im.width / 2), y + (k // 6 % 2) * 14))
def allof(*fs):
    def f(g, k):
        for q in fs: q(g, k)
    return f
def crew(level):
    """the beige lot behind him, louder each level: (who list, front)"""
    back = [("kiwi2", [1, 0], 170, 1.35, 7, 46, 1120), ("kiwi3", [0, 1], 910, 1.35, 7, 46, 1120), ("kiwi5", [1, 0], 380, 1.25, 8, 52, 1070), ("kiwi4", [0, 1], 720, 1.25, 8, 52, 1070)]
    side = [("kiwi4", [1, 0], 90, 1.75, 6, 60, 1262), ("kiwi5", [0, 1], 990, 1.75, 6, 60, 1262)]
    return back[:2] if level == 1 else back if level == 2 else back + side
def field():
    """out in the middle: sky, the far stand, the fence, mown grass, the square and stumps"""
    if "field" not in C._bg:
        g = Image.new("RGBA", (C.W, C.H), (150, 200, 236, 255)); d = ImageDraw.Draw(g); r = random.Random(12)
        d.rectangle([0, 250, C.W, 620], fill=(118, 124, 142)); d.rectangle([0, 236, C.W, 262], fill=(226, 228, 232))
        for row in range(12):
            y = 276 + row * 28
            for x in range(-r.randint(0, 14), C.W, 18):
                if r.random() < .9: d.rectangle([x, y, x + 11, y + 15], fill=r.choice([(201, 180, 138), (242, 194, 0), (200, 80, 70), (70, 110, 170), (230, 230, 226), (40, 90, 60)]))
        for x, c in zip(range(0, C.W, 180), [(40, 96, 170), (244, 244, 240), (194, 74, 62), (244, 244, 240), (232, 182, 40), (38, 122, 70)]): d.rectangle([x, 618, x + 178, 664], fill=c)
        for i, y in enumerate(range(664, C.H, 1)):
            pass
        y, h, i = 664, 26, 0
        while y < C.H: d.rectangle([0, y, C.W, y + h], fill=(112, 164, 78) if i % 2 else (102, 154, 70)); y += h; h = int(h * 1.24); i += 1
        d.rectangle([0, 684, C.W, 690], fill=(244, 244, 240))                                                          # the rope
        d.polygon([(700, 800), (860, 800), (1010, 1180), (720, 1180)], fill=(212, 168, 130))                           # the pitch, off to one side
        for sx in (756, 774, 792): d.rectangle([sx, 752, sx + 6, 812], fill=(240, 226, 180))
        d.rectangle([752, 748, 802, 754], fill=(240, 226, 180))
        C._bg["field"] = g
    return C._bg["field"].copy()
def park():
    if "park" not in C._bg:
        g = Image.new("RGBA", (C.W, C.H), (150, 200, 236, 255)); d = ImageDraw.Draw(g); r = random.Random(3)
        for i in range(9): x = i * 140 - 40; h = r.randint(120, 260); d.rectangle([x, 900 - h, x + 130, 960], fill=(58, 112, 62)); d.rectangle([x + 20, 870 - h, x + 100, 910 - h], fill=(70, 128, 72))
        for x in range(0, C.W, 60): d.rectangle([x, 930, x + 8, 1040], fill=(244, 244, 240))
        d.rectangle([0, 950, C.W, 962], fill=(244, 244, 240)); d.rectangle([0, 1040, C.W, C.H], fill=(100, 160, 74))
        for y in range(1040, C.H, 76): d.rectangle([0, y, C.W, y + 36], fill=(108, 170, 80))
        d.rectangle([90, 640, 400, 960], fill=(222, 206, 170)); d.rectangle([60, 590, 430, 650], fill=(150, 60, 50))      # club shed
        d.rectangle([200, 760, 290, 960], fill=(90, 60, 40)); d.rectangle([310, 740, 380, 820], fill=(120, 170, 200))
        C._bg["park"] = g
    return C._bg["park"].copy()
def nye():
    if "nye" not in C._bg:
        g = Image.new("RGBA", (C.W, C.H), (18, 18, 46, 255)); d = ImageDraw.Draw(g); r = random.Random(9)
        for _ in range(70): x, y = r.randint(0, C.W), r.randint(0, 900); d.rectangle([x, y, x + 5, y + 5], fill=(200, 200, 230))
        x = 0
        while x < C.W:
            w = r.randint(90, 170); h = r.randint(180, 460); d.rectangle([x, 1180 - h, x + w, 1180], fill=(34, 36, 66))
            for a in range(x + 14, x + w - 20, 34):
                for b in range(1200 - h, 1150, 44):
                    if r.random() < .55: d.rectangle([a, b, a + 14, b + 20], fill=(240, 200, 100))
            x += w
        d.rectangle([0, 1180, C.W, C.H], fill=(70, 60, 66))
        for y in range(1180, C.H, 60): d.rectangle([0, y, C.W, y + 5], fill=(56, 48, 54))
        C._bg["nye"] = g
    return C._bg["nye"].copy()
def fireworks(g, k):
    import math
    d = ImageDraw.Draw(g)
    for i, (x, y, c, off) in enumerate(((220, 330, (255, 200, 70), 0), (840, 260, (255, 90, 110), 12), (560, 200, (110, 210, 255), 24), (930, 560, (150, 240, 130), 6), (130, 620, (230, 140, 255), 18))):
        a = (k + off) % 36; rad = 20 + a * 7
        if a < 28:
            for j in range(16):
                for q in (1, .7, .42):
                    px = x + math.cos(j * math.pi / 8) * rad * q; py = y + math.sin(j * math.pi / 8) * rad * q + a * a * .06; z = max(4, 12 - a // 4)
                    d.rectangle([px, py, px + z, py + z], fill=tuple(int(v * (1 - a / 44)) for v in c))
def go(V, name, seed=None):
    print(name, V.N, round(V.N / 30, 1), "s"); print(V.render(name, sfx=V.sfx, seed=seed, sheet="s" in sys.argv[1:2]))
