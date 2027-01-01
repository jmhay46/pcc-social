# 29 Dec (Michael's picks): python3 builds.py [s] <smith|cover|heat|bats>. Cutaways are drawn, balls are the game. What's staged: logs/2026-12-29-six-chat.md
import os, sys, math; from lib import *
from PIL import ImageFont
K, B, R, G = "ink", "blue", "red", "green"
F = lambda px: ImageFont.truetype(E.PX, px)
def board(txt, y=330, px=90, col=(250, 208, 80)):
    def f(g, k):
        t = txt(k) if callable(txt) else txt; d = ImageDraw.Draw(g); w = F(px).getlength(t); h = px + 50
        d.rectangle([540 - w / 2 - 40, y, 540 + w / 2 + 40, y + h], fill=(20, 20, 30)); d.rectangle([540 - w / 2 - 28, y + 12, 540 + w / 2 + 28, y + h - 12], fill=(38, 44, 62)); d.text((540 - w / 2, y + 14), t, font=F(px), fill=col)
    return f
def beard(x, feet, sc, n, col):
    """a beard that has got out of hand: n rows of pixels down from the chin of a sprite put at (x, feet)"""
    def f(g, k):
        d = ImageDraw.Draw(g); u = 6 * sc; y0 = feet - 505 * sc + 505 * sc - 42.4 * u; 
        for r in range(n):
            w = (4.6 if r < 2 else max(1.2, 4.2 - 3.0 * r / n)) * u; c = col if r % 3 else tuple(int(v * .86) for v in col)
            d.rectangle([x - w, y0 + r * u, x + w, y0 + (r + 1) * u], fill=c)
    return f
def vines(g, k):
    d = ImageDraw.Draw(g); r = random.Random(4)
    for _ in range(60): x = r.randint(690, 1010); y = r.randint(880, 1180); d.rectangle([x, y - r.randint(20, 70), x + 8, y], fill=r.choice([(60, 120, 50), (80, 146, 62), (96, 160, 70)]))
    for i in range(9): d.rectangle([744 + (i % 3) * 20, 756 + i * 6, 760 + (i % 3) * 20, 764 + i * 6], fill=(60, 130, 56))
def trim(V, c, pre, post, over=None):
    """only the batting view of a ball: a few frames before release to a few after contact"""
    m = [x[0] for x in E.meta(c)]; b = m.index("ball"); n = next(i for i in range(b, len(m)) if m[i] != "ball"); fr = E.seq(c, b - pre, n + post); a = V.game(fr, over=over); V.sfx.append((a + len(fr) - post - 2, "bat", .3)); V.last = lambda: E.fr(*fr[-1]).convert("RGB"); return a, a + len(fr)
def smith():
    V = Vid(); S = lambda p, sw=99: ("smith", p, 330, 2.1, sw); U_ = lambda j, p, x=830: (j, p, x, 1.6, 99, 0, 1200)
    V.cut(44, [U_("ump0", [0]), S([0, 2], 22)], field, front=board("DAY 4")); V.text(0, 44, [("BOXING DAY TEST, MCG", 50, B), ("SMITH IS STILL IN", 66, K)])
    trim(V, "d4-sm-a-b1", 10, 5)
    t = V.cut(44, [U_("ump1", [0]), S([0])], field, front=allof(board("DAY 31"), beard(830, 1200, 1.6, 5, (120, 96, 72)))); V.text(t, t + 44, [("\"HOW LONG IS HE STAYING?\"", 54, K)])
    t = V.cut(50, [U_("ump1", [1]), S([2])], field, front=allof(vines, board("DAY 200"), beard(830, 1200, 1.6, 14, (214, 214, 214)))); V.text(t, t + 50, [("\"MY KIDS HAVE GROWN UP\"", 58, K)])
    a, b = trim(V, "d4-sm-b-b1", 24, 8); V.text(a, b, [("DAY 412. HE'S ADDED ONE.", 60, K)])
    t = V.cut(70, [U_("ump2", [0]), S([2])], field, front=allof(vines, board("DAY 412"), beard(830, 1200, 1.6, 34, (240, 240, 240)))); V.text(t, t + 70, [("SMITH", 54, B), ("\"ONE MORE OVER?\"", 68, K)])
    return V, "2026-12-29-smith-forever"
def ballroll(x0, v, y=1235, r=20):
    def f(g, k):
        d = ImageDraw.Draw(g); x = x0 + v * k
        d.rectangle([x - r, y + r, x + r, y + r + 8], fill=(70, 110, 52)); d.rectangle([x - r, y - r + 6, x + r, y + r - 6], fill=(170, 30, 36)); d.rectangle([x - r + 6, y - r, x + r - 6, y + r], fill=(170, 30, 36)); d.rectangle([x - 4 + (k % 4) * 4 - 6, y - r, x + 2 + (k % 4) * 4 - 6, y + r], fill=(240, 220, 200))
    return f
def outer():
    if "outer" not in C._bg:
        g = field(); d = ImageDraw.Draw(g); y, h, i = 664, 26, 0
        while y < C.H: d.rectangle([0, y, C.W, y + h], fill=(134, 142, 74) if i % 2 else (124, 132, 68)); y += h; h = int(h * 1.24); i += 1
        d.rectangle([0, 1262, C.W, 1284], fill=(244, 244, 240)); d.rectangle([0, 1284, C.W, 1292], fill=(90, 96, 50)); C._bg["outer"] = g
    return C._bg["outer"].copy()
def chase(ps, x0, v, hop, sc=2.0, feet=1225):
    def f(g, k): C.put(g, C.spr("cover", ps[(k // 8) % len(ps)], k, sc), x0 + v * k, feet - int(hop * abs(math.sin(k * .5))), sc)
    return f
def chair(g, k):
    d = ImageDraw.Draw(g); d.rectangle([392, 830, 688, 1080], fill=(40, 80, 150)); d.rectangle([392, 830, 688, 850], fill=(70, 116, 190)); d.rectangle([372, 1060, 708, 1110], fill=(52, 96, 170))
    for x in (380, 684): d.rectangle([x, 850, x + 16, 1250], fill=(180, 184, 192))
def quick(V, c, n=26, hold=12):
    """just the ball racing away, then FOUR"""
    m = [x[0] for x in E.meta(c)]; b, f, r = m.index("ball"), m.index("field"), m.index("result"); fr = E.seq(c, f - 5, f) + short._ramp(c, f, r, n) + E.seq(c, r, r + hold); a = V.game(fr); V.sfx += [(a + 3, "bat", .28)]
def sat(g, k):
    chair(g, k); im = C.spr("cover", 4, k, 1.75); bb = im.getbbox(); up = im.crop((bb[0], bb[1], bb[2], bb[1] + int((bb[3] - bb[1]) * .74))); g.alpha_composite(up, (540 - up.width // 2, 1100 - up.height)); d = ImageDraw.Draw(g)
    for x in (478, 548): d.rectangle([x, 1070, x + 54, 1206], fill=(244, 244, 240)); d.rectangle([x + 42, 1070, x + 54, 1206], fill=(206, 206, 200)); d.rectangle([x - 8, 1206, x + 58, 1228], fill=(250, 250, 248)); d.rectangle([x - 8, 1224, x + 58, 1232], fill=(40, 40, 50))
    d.rectangle([474, 1058, 606, 1082], fill=(250, 250, 246))
def cover():
    V = Vid(); n4 = lambda n: board(f"FOURS: {n}")
    V.cut(48, [], outer, front=allof(chase([0, 3], 300, 9, 50), ballroll(420, 26), n4(1))); V.text(0, 48, [("ENGLAND'S COVER FIELDERS YESTERDAY", 44, B), ("\"UNLUCKY, LADS\"", 66, K)])
    V.ball("ce-four1-b1", 8, 14, flight=20)
    t = V.cut(38, [], outer, front=allof(chase([2], 380, 5, 24), ballroll(200, 34), n4(9))); V.text(t, t + 38, [("\"MINE AGAIN\"", 70, K)])
    quick(V, "ce-dir1-b1")
    t = V.cut(38, [], outer, front=allof(chase([4], 600, -2, 6), ballroll(980, -36), n4(17))); V.text(t, t + 38, [("\"ANYONE ELSE?\"", 70, K)])
    quick(V, "ce-dir2-b1")
    t = V.cut(44, [], outer, front=allof(sat, ballroll(-20, 34), n4(24))); V.text(t, t + 44, [("\"I LIVE HERE NOW\"", 66, K)])
    cl = [c for c in ("ce-four0-b1", "ce-dir1-b1", "ce-dir0-b1", "ce-dir2-b1", "ce-dir4-b1", "ce-four1-b1", "ce-dir3-b1", "ce-dir5-b1") if os.path.exists(f"/tmp/rig/clips/{c}/meta.json")]; fr = []
    for c in cl:
        m = [x[0] for x in E.meta(c)]; b = m.index("ball"); r = m.index("result"); fr.append([(c, i) for i in range(b, r + 34, 2)])
    def grid(k):
        g = Image.new("RGB", (C.W, C.H), (20, 18, 28))
        for i in range(30):
            if k < i * .5: continue
            q = fr[(i * 3 + i // 5 * 2) % len(fr)]; f = q[min(len(q) - 1, max(0, int(k - i * .5)))]; g.paste(cell(f), ((i % 5) * 216 + 3, (i // 5) * 320 + 3))
        return g
    memo = {}
    def cell(f):
        if f not in memo: memo[f] = E.fr(*f).convert("RGB").crop((0, 250, 1080, 1610)).resize((210, 314), Image.BILINEAR if 0 else Image.NEAREST)
        return memo[f]
    n = 68; t = V.add(n, grid); V.text(t, t + n, [("30 FOURS", 120, R)], 960); V.sfx += [(t + 6 * i, "bat", .22) for i in range(8)] + [(t + 50, "cheer", .3)]
    def flat(g, k):
        im = C.spr("cover", 4, 0, 2.0).rotate(90, expand=True); bb = im.getbbox(); im = im.crop(bb); g.alpha_composite(im, (540 - im.width // 2, 1262 - im.height))
    t = V.cut(76, [], outer, front=allof(flat, ballroll(-60, 22, 1240), n4(30))); V.text(t, t + 76, [("BEDINGHAM, 182", 60, B), ("COVER, RETIRED", 68, K)])
    return V, "2026-12-29-thirty-fours"
def melt(cid, x, m, sc=1.75, feet=1240):
    """a fielder m of the way to a puddle: his body sinks and spreads, his hat stays on top"""
    def f(g, k):
        im = C.spr(cid, 1 if m > .2 else 0, k, sc); bb = im.getbbox(); hat = im.crop((bb[0], bb[1], bb[2], bb[1] + int(21 * 6 * sc / 6 * 1.0 * 1.9))); body = im.crop((bb[0], bb[1] + hat.height, bb[2], bb[3]))
        h = max(26, int(body.height * (1 - m * .96))); w = int(body.width * (1 + m * .75)); wob = int(6 * math.sin(k * .4 + x)) if m else 0
        if m >= .95:
            d = ImageDraw.Draw(g)
            for i, (dw, col) in enumerate(((150, (226, 226, 220)), (120, (244, 244, 240)), (60, (238, 186, 160)))): d.rectangle([x - dw - wob, feet - 26 + i * 6, x + dw + wob, feet + 6 - i * 4], fill=col)
            hh = hat; g.alpha_composite(hh, (int(x - hh.width / 2), int(feet - 20 - hh.height + 6 * math.sin(k * .2)))); return
        g.alpha_composite(body.resize((w, h), Image.NEAREST), (int(x - w / 2 + wob), int(feet - h))); g.alpha_composite(hat, (int(x - hat.width / 2), int(feet - h - hat.height + 2)))
        d = ImageDraw.Draw(g)
        for i in range(int(2 + m * 8)): dy = (k * 9 + i * 70) % 260; d.rectangle([x - 70 + i * 37 % 150, feet - h - 40 + dy, x - 60 + i * 37 % 150, feet - h - 22 + dy], fill=(150, 210, 244)) if feet - h - 22 + dy < feet else None
        if m > .2: d.rectangle([x - w * .8, feet - 8, x + w * .8, feet + 6], fill=(236, 236, 230))
    return f
def hot(a):
    def f():
        g = field(); d = ImageDraw.Draw(g); s = 60 + a
        d.rectangle([860 - s, 130 - s + 30, 860 + s, 130 + s - 30], fill=(255, 214, 70)); d.rectangle([860 - s + 30, 130 - s, 860 + s - 30, 130 + s], fill=(255, 214, 70)); d.rectangle([860 - s + 34, 130 - s + 34, 860 + s - 34, 130 + s - 34], fill=(255, 240, 170))
        g.alpha_composite(Image.new("RGBA", g.size, (255, 120, 30, 26 + a))); return g
    return f
def heat():
    V = Vid(); T = lambda a, b, n: board(lambda k: f"{int(a + (b - a) * min(1, k / n))}C", 300, 90, (255, 150, 90))
    sl = lambda m1, m2, m3: allof(melt("slip1", 190, m1), melt("slip2", 460, m2), melt("slip3", 730, m3)); sk = lambda p, sw=99: chaseid("skip", p, 960, sw)
    V.cut(48, [], hot(0), front=allof(sl(0, 0, 0), sk([1]), T(40, 41, 48))); V.text(0, 48, [("DAY 4, NZ IN THE FIELD", 50, B), ("\"ONE MORE OVER, LADS\"", 60, K)])
    a, b = trim(V, "d4-sm-a-b1", 12, 5); V.text(a, b, [("SMITH BLOCKS IT", 62, K)])
    t = V.cut(44, [], hot(14), front=allof(sl(.35, .5, .3), sk([0]), T(46, 58, 40))); V.text(t, t + 44, [("\"ONE MORE OVER\"", 66, K)])
    c = "d4-sm-b-b1" if 0 else "d4-sm-a-b1"; z = lambda g: g.crop((130, 440, 740, 1524)).resize((C.W, C.H), Image.NEAREST); a, b = trim(V, c, 4, 5, over=lambda g, k: z(g)); V.text(a, b, [("SMITH BLOCKS IT AGAIN", 58, K)], 1450)
    t = V.cut(44, [], hot(30), front=allof(sl(.72, 1, .66), sk([1]), T(70, 88, 40))); V.text(t, t + 44, [("\"JUST ONE MORE\"", 66, K)])
    t = V.cut(74, [], hot(44), front=allof(sl(1, 1, 1), sk([2, 0], 14), T(99, 99, 1))); V.text(t, t + 74, [("\"GREAT ENERGY, BOYS\"", 62, K)])
    return V, "2026-12-29-heat"
def chaseid(cid, ps, x, sw, sc=1.75, feet=1240):
    return lambda g, k: C.put(g, C.spr(cid, ps[(k // sw) % len(ps)], k, sc), x, feet, sc)
def bats():
    V = Vid(); S = lambda p, sw=99, x=250, hop=0: ("smith", p, x, 2.1, sw, hop)
    V.cut(46, [S([3, 0], 23, 330)], field); V.text(0, 46, [("SMITH WANTS A NEW BAT", 54, B), ("\"JUST MY USUAL ONE\"", 62, K)])
    def run(g, k):
        for i, c in enumerate(("kid3", "kid2", "kid1")):
            x = 1180 + i * 190 - min(k, 40) * 15.5 + 0; C.put(g, C.spr(c, 0, k, 1.7), x + (0 if k < 40 else 0), 1250 - i % 2 * 26 - int(46 * abs(math.sin(k * .55 + i))), 1.7)
    t = V.cut(48, [S([3], 99, 210)], field, front=run); V.text(t, t + 48, [("THREE UNDER 19s RUN OUT", 52, B), ("\"WHICH ONE'S HIS USUAL?\"", 58, K)])
    row = lambda p, hop=0, sw=99: [("kid1", p, 940, 1.7, sw, hop, 1250), ("kid2", p, 750, 1.7, sw, hop, 1224), ("kid3", p, 560, 1.7, sw, hop, 1250)]
    t = V.cut(54, row([1]) + [S([3], 99, 210)], field); V.text(t, t + 54, [("\"WE DIDN'T KNOW,", 56, K), ("SO WE BROUGHT THEM ALL\"", 56, K)])
    z = lambda g: g.crop((130, 440, 740, 1524)).resize((C.W, C.H), Image.NEAREST)
    a, b = trim(V, "d4-sm-four-b1", 14, 9, over=lambda g, k: z(g)); V.text(a, b, [("HE PICKED ONE", 64, K)], 1450)
    t = V.cut(80, row([2, 3], 60, 12) + [S([5], 99, 210)], field); V.sfx += [(t, "cheer", .32), (t + 6, "applause", .28)]; V.text(t, t + 80, [("50 FOR SMITH", 62, B), ("\"KNEW IT WAS THAT ONE\"", 60, K)])
    return V, "2026-12-29-three-bats"
if __name__ == "__main__":
    import os
    a = [x for x in sys.argv[1:] if x != "s"]; sys.argv = [sys.argv[0]] + (["s"] if "s" in sys.argv else [])
    for n in a: V, name = globals()[n](); go(V, name)
