# 2 Jan 2027 morning run: python3 build.py [s] <nz|yard|eden>. Cutaways are the game's own drawChar characters (chars.py)
# on drawn backgrounds; every ball is real dev-build gameplay (scene.py / yard.py; only the swing timing is automated).
import sys, math, random; sys.path.insert(0, "/home/claude/pcc-social/rig/days/2027-01-01-three")
from lib import *
from PIL import ImageFont
K, B, R, G = "ink", "blue", "red", "green"
F = lambda px: ImageFont.truetype(E.PX, px)
def put(cid, p, x, sc=1.75, feet=1250, hop=0, still=False, alt=None, every=8, flip=False, rot=0):
    def f(g, k):
        q = p if alt is None else (p, alt)[(k // every) % 2]
        im = C.spr(cid, q, 0 if still else k, sc)
        if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
        if rot: im = im.rotate(rot, expand=True); im = im.crop(im.getbbox())
        if rot: g.alpha_composite(im, (int(x - im.width / 2), int(feet - im.height))); return
        C.put(g, im, x, feet - int(hop * abs(math.sin(k * .33))), sc)
    return f
def at(k0, f1, f2):
    """f1 before frame k0 of the segment, f2 from it"""
    return lambda g, k: (f1 if k < k0 else f2)(g, k)
def ctext(d, txt, cx, y, px, col):
    d.text((cx - F(px).getlength(txt) / 2, y), txt, font=F(px), fill=col)
# ---------------- A: NZ lead 1-0
def shed():
    if "shed" not in C._bg:
        g = Image.new("RGBA", (C.W, C.H), (150, 200, 236, 255)); d = ImageDraw.Draw(g)
        for x in range(0, C.W, 54): d.rectangle([x, 520, x + 48, 900], fill=(150, 110, 72)); d.rectangle([x, 520, x + 8, 900], fill=(128, 92, 60))
        d.rectangle([0, 560, C.W, 574], fill=(116, 84, 54))
        d.rectangle([560, 300, 1080, 1120], fill=(150, 158, 166))                                          # the shed, corrugated
        for x in range(560, 1080, 26): d.rectangle([x, 300, x + 8, 1120], fill=(128, 136, 146))
        d.polygon([(530, 300), (1080, 240), (1080, 300)], fill=(110, 118, 128)); d.rectangle([530, 290, 1080, 312], fill=(104, 112, 122))
        d.rectangle([680, 600, 940, 1120], fill=(96, 70, 48)); d.rectangle([690, 610, 930, 1120], fill=(120, 86, 58)); d.rectangle([895, 850, 915, 870], fill=(230, 200, 90))
        d.rectangle([0, 900, C.W, C.H], fill=(110, 170, 80))
        for y in range(900, C.H, 70): d.rectangle([0, y, C.W, y + 34], fill=(118, 178, 86))
        for r in range(12):                                                                                  # brick path to the door
            y = 1120 + r * 40; x0 = 560 - r * 40; x1 = 1080
            for i, x in enumerate(range(x0 + (r % 2) * 40, x1, 80)): d.rectangle([x, y, x + 74, y + 34], fill=(176, 92, 70) if (i + r) % 3 else (160, 80, 60))
        C._bg["shed"] = g
    return C._bg["shed"].copy()
def book(x, y):                      # the album in dad's hands
    def f(g, k):
        d = ImageDraw.Draw(g); d.rectangle([x, y, x + 110, y + 80], fill=(110, 66, 40)); d.rectangle([x + 6, y + 6, x + 104, y + 74], fill=(134, 84, 52)); d.rectangle([x + 20, y + 30, x + 90, y + 44], fill=(212, 180, 110))
    return f
def album(cx=780, cy=1090, fall=0, w=560, h=380):
    """the album open on the path at 1985-86: a faded pixel photo of a ground, no players, no score"""
    def f(g, k):
        a = min(1, k / fall) if fall else 1
        y = cy - h / 2 - (1 - a) * 260; d = ImageDraw.Draw(g)
        d.rectangle([cx - w / 2 - 10, y - 10, cx + w / 2 + 10, y + h + 10], fill=(96, 56, 34))
        d.rectangle([cx - w / 2, y, cx - 4, y + h], fill=(236, 226, 196)); d.rectangle([cx + 4, y, cx + w / 2, y + h], fill=(232, 222, 190))
        ctext(d, "1985-86", cx - w / 4 - 2, y + h / 2 - 40, 56 if w < 500 else 86, (140, 60, 40))
        px0, py0 = cx + 34, y + 60; pw, ph = w / 2 - 68, h - 120
        d.rectangle([px0 - 8, py0 - 8, px0 + pw + 8, py0 + ph + 8], fill=(248, 244, 232))
        d.rectangle([px0, py0, px0 + pw, py0 + ph * .45], fill=(196, 206, 190)); d.rectangle([px0, py0 + ph * .45, px0 + pw, py0 + ph], fill=(168, 178, 122))
        d.rectangle([px0, py0 + ph * .3, px0 + pw, py0 + ph * .45], fill=(170, 160, 150)); d.rectangle([px0 + pw * .4, py0 + ph * .6, px0 + pw * .6, py0 + ph * .9], fill=(206, 184, 140))
    return f
def nz():
    V = Vid(minw=660); c = "d2-scg-bowled-b1"
    dad = lambda p, alt=None, ev=9, hop=0: put("audad", p, 330, 2.0, 1330, alt=alt, every=ev, hop=hop)
    kid = lambda p, alt=None, ev=9, hop=0, x=120: put("aukid", p, x, 1.6, 1330, alt=alt, every=ev, hop=hop)
    def scene(g, k):
        if k < 45: allof(dad(0, alt=1, ev=10), book(370, 960), kid(3, alt=1, ev=13))(g, k)
        elif k < 105: allof(dad(1), book(370, 960), kid(0, hop=16))(g, k - 45)
        else:
            j = k - 105
            if j < 10: book(370 + j * 30, 960 + j * j * 2)(g, k)          # he shoves it away: it drops to the path
            else: album(cx=690, cy=1120, w=400, h=260)(g, k)
            allof(dad(2 if j < 18 else 5), kid(1 if j < 12 else 2))(g, j)
    t = V.cut(150, [], shed, front=scene)
    V.text(t, t + 45, [("NZ LEAD THE SERIES 1-0.", 64, K), ("SCG TEST, MONDAY.", 64, R)], 1390)
    V.text(t + 45, t + 105, [("KID:", 50, B), ("\"WHEN DID NZ LAST", 60, K), ("WIN A SERIES HERE?\"", 60, K)], 1380)
    V.text(t + 105, t + 150, [("DAD:", 50, B), ("\"NEXT QUESTION.\"", 64, K)], 1390)
    a, z = V.ball(c, pre=10, hold=34, flight=20)
    V.text(a, z + 34, [("DAD:", 50, B), ("\"NOT MONDAY. PLEASE.\"", 64, R)], 1390)
    def hand(g, k):                  # his hand flat across his eyes (drawn over the raised arm of the game's "shade" pose)
        d = ImageDraw.Draw(g); d.rectangle([272, 712, 500, 768], fill=(232, 176, 144))
        for x in (304, 336, 368): d.rectangle([x, 716, x + 4, 764], fill=(204, 146, 116))
    t = V.cut(64, [], shed, front=allof(album(cx=690, cy=1120, w=400, h=260), kid(2), lambda g, k: dad(3 if k < 20 or k >= 46 else 4)(g, k), lambda g, k: hand(g, k) if (k < 20 or k >= 46) else None))
    V.text(t, t + 64, [("KID:", 50, B), ("\"SO WE MIGHT LOSE?\"", 64, K)], 1390)
    V.sfx.append((t + 20, "groan", .2))
    return V, "2027-01-02-a-nz-lead"
# ---------------- B: his bat
def yardbg(tint=None):
    key = "yard-" + str(tint)
    if key not in C._bg:
        g = Image.new("RGBA", (C.W, C.H), (150, 200, 236, 255)); d = ImageDraw.Draw(g)
        d.rectangle([0, 160, 640, 420], fill=(240, 228, 196)); d.polygon([(-20, 160), (660, 160), (600, 90), (20, 90)], fill=(176, 64, 52))
        d.rectangle([90, 230, 250, 360], fill=(250, 250, 250)); d.rectangle([104, 244, 236, 346], fill=(140, 196, 232)); d.rectangle([380, 250, 470, 420], fill=(120, 80, 50))
        for x in range(0, C.W, 54): d.rectangle([x, 380, x + 48, 760], fill=(150, 110, 72)); d.rectangle([x, 380, x + 8, 760], fill=(128, 92, 60))
        d.rectangle([0, 420, C.W, 436], fill=(116, 84, 54)); d.rectangle([0, 700, C.W, 716], fill=(116, 84, 54))
        for i, (x, col) in enumerate(((700, (40, 110, 60)), (800, (230, 190, 40)), (900, (50, 90, 170)))): d.rectangle([x, 600, x + 84, 760], fill=col); d.rectangle([x - 4, 590, x + 88, 612], fill=tuple(int(v * .8) for v in col))
        d.rectangle([0, 760, C.W, C.H], fill=(110, 170, 80))
        for y in range(760, C.H, 70): d.rectangle([0, y, C.W, y + 34], fill=(118, 178, 86))
        d.polygon([(420, 900), (660, 900), (900, 1700), (180, 1700)], fill=(214, 172, 122))
        if tint:
            if tint == "dusk":
                sky = Image.new("RGBA", g.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sky)
                for y in range(0, 380, 10): sd.rectangle([0, y, C.W, y + 10], fill=(255, int(120 + y * .25), int(70 + y * .1), 255))
                m = Image.new("L", g.size, 0); ImageDraw.Draw(m).rectangle([0, 0, C.W, 380], fill=255)
                bg0 = g.copy(); g.paste(sky, (0, 0), m); g.alpha_composite(bg0.crop((0, 0, 700, 430)), (0, 0)) if False else None
                house = bg0.crop((0, 80, 680, 430)); hm = Image.new("L", house.size, 0); hd = ImageDraw.Draw(hm); hd.rectangle([0, 80, 640, 350], fill=255); hd.polygon([(-20, 80), (660, 80), (600, 10), (20, 10)], fill=255)
                g.paste(house, (0, 80), hm)
                g = Image.blend(g, Image.new("RGBA", g.size, (255, 150, 80, 255)), .14); d = ImageDraw.Draw(g)
            else:
                g = Image.blend(g, Image.new("RGBA", g.size, (14, 18, 52, 255)), .66); d = ImageDraw.Draw(g)
            if tint == "night":
                r = random.Random(5)
                for _ in range(60): x, y = r.randint(0, C.W), r.randint(0, 300); d.rectangle([x, y, x + 5, y + 5], fill=(230, 230, 250))
                d.rectangle([104, 244, 236, 346], fill=(250, 214, 120)); d.rectangle([470, 180, 500, 210], fill=(255, 236, 160))
        C._bg[key] = g
    return C._bg[key].copy()
def stumps(g, k):
    d = ImageDraw.Draw(g)
    for sx in (370, 396, 422): d.rectangle([sx, 1130, sx + 14, 1290], fill=(236, 214, 160))
    d.rectangle([366, 1122, 440, 1130], fill=(236, 214, 160))
def zz(x, y):
    def f(g, k):
        d = ImageDraw.Draw(g)
        for j in range(4):
            a = ((k + j * 24) % 96) / 96
            ctext(d, "Z", x + a * 70 + j * 6, y - a * 260, int(44 + a * 40), (240, 240, 250))
    return f
def nobar(g):
    g = g.convert("RGB"); col = g.crop((0, 0, 24, 150)).resize((1, 150)); g.paste(col.resize((C.W, 150)), (0, 0)); return g
def yard():
    V = Vid(minw=660)
    kid = lambda p, alt=None, ev=7: put("batkid", p, 540, 1.6, 1290, alt=alt, every=ev, flip=True)
    lach = lambda p, alt=None, ev=6, hop=0: put("lachy", p, 800, 1.5, 1320, alt=alt, every=ev, hop=hop, flip=True)
    t = V.cut(45, [], yardbg, front=allof(stumps, kid(1, alt=2), lach(1, alt=3)))
    def clip(c, pre, hold):
        m = [x[0] for x in E.meta(c)]; b = m.index("ball"); r = m.index("result")
        fr = E.seq(c, b - pre, r + hold); a = V.game(fr, over=lambda g, k: nobar(g))
        V.sfx += [(a + pre + (r - b), "bat", .28), (a + pre + (r - b) + 6, "cheer", .16)]; V.last = lambda: nobar(E.fr(*fr[-1])); return a, a + pre + (r - b)
    a1, h1 = clip("d2-yard-0", 14, 28)
    V.text(0, h1, [("LACHY: \"MY BAT YET?\"", 60, K), ("KID: \"ONE MORE BALL.\"", 60, R)], 1400)
    a2, h2 = clip("d2-yard-1", 14, 36)
    t = V.cut(45, [], lambda: yardbg("dusk"), front=allof(stumps, kid(1, alt=2), lach(2)))
    V.text(a2, t + 45, [("LACHY: \"NOW?\"", 60, K), ("KID: \"ONE MORE.\"", 60, R)], 1400)
    t = V.cut(80, [], lambda: yardbg("night"), front=allof(stumps, lambda g, k: kid(2 if k < 30 else 1)(g, k), put("lachy", 3, 212, 0.85, 1300, still=True, rot=90), zz(90, 1170)))
    V.text(t, t + 80, [("KID: \"LAST ONE.\"", 64, R)], 1400)
    return V, "2027-01-02-b-his-bat"
# ---------------- C: 264 at Eden
TAG = ["HIGHLIGHTS:", "EDEN GARDENS, 13 NOV 2014"]
def eden():
    V = Vid(minw=660); c = "d2-eden-264-b1"
    fan = lambda p, alt=None, ev=9, hop=0: put("infan", p, 540, 1.9, 1300, alt=alt, every=ev, hop=hop)
    t = V.cut(75, [], C.stand, front=lambda g, k: (fan(0, alt=2) if k < 39 else fan(0, hop=50))(g, k))
    V.text(t, t + 75, [("ROHIT'S 300TH ODI:", 64, K), ("EDEN GARDENS, TOMORROW.", 60, B)], 1390)
    b, f, r, n, run = short._phases(c)
    fr = E.seq(c, b - 10, f); hit = len(fr); fr += short._ramp(c, f, r, 24); fr += E.seq(c, r, min(r + 30, n - 1))
    cropB, cropF = (230, 460, 770, 1420), (270, 266, 810, 1226)
    z = lambda g, k: g.crop(cropB if k < hit else cropF).resize((C.W, C.H), Image.NEAREST)
    a = V.game(fr, over=z); V.sfx += [(a + hit - 1, "bat", .28), (a + hit + 24, "cheer", .25)]
    V.last = lambda: z(E.fr(*fr[-1]).convert("RGB"), len(fr) - 1)
    V.tag = [(a + hit, a + len(fr)), TAG]
    t = V.close([("HIS ODI BEST: 264 OFF 173.", 62, K), ("33 FOURS, 9 SIXES.", 66, B)], n=106)
    V.texts[-1] = (t, t + 70) + V.texts[-1][2:]
    V.text(t + 70, t + 106, [("DROPPED ON 4.", 70, R)], 1400)
    t = V.cut(70, [], C.stand, front=lambda g, k: (fan(2, alt=0, ev=7) if k < 39 else fan(4))(g, k))
    V.text(t, t + 70, [("FAN:", 50, B), ("\"THANKS, THISARA.\"", 64, K)], 1390); V.sfx.append((t, "applause", .2))
    return V, "2027-01-02-c-eden-264"
def addtag(V):
    if not getattr(V, "tag", None): return
    spans, txt = V.tag[:-1], V.tag[-1]; base = V.overlay
    tagim = E.panel([(x, 52, short.COL["gold"]) for x in txt], bg=E.INK, pad=16)
    def ov(g, i):
        g = base(g, i)
        if any(p <= i < q for p, q in spans):
            g = g.convert("RGBA"); E.paste(g, tagim, C.W / 2, 300 + tagim.height / 2); g = g.convert("RGB")
        return g
    V.overlay = ov
if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if x != "s"]; sys.argv = [sys.argv[0]] + (["s"] if "s" in sys.argv else [])
    for n in a: V, name = globals()[n](); addtag(V); go(V, name)
