# 1 Jan 2027 morning run: python3 build.py [s] <ind|yard|eng>. Cutaways are the game's own drawChar characters (chars.py)
# on drawn backgrounds; every ball is real dev-build gameplay (scene.py / yard.py; only the swing timing is automated).
import sys, math; sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-30-day5")
from lib import *
from PIL import ImageFont
K, B, R, G = "ink", "blue", "red", "green"
F = lambda px: ImageFont.truetype(E.PX, px)
close = lambda g, k: g.crop((130, 440, 740, 1524)).resize((C.W, C.H), Image.NEAREST)
def put(cid, p, x, sc=1.75, feet=1250, hop=0, still=False, alt=None, every=8):
    def f(g, k):
        q = p if alt is None else (p, alt)[(k // every) % 2]
        C.put(g, C.spr(cid, q, 0 if still else k, sc), x, feet - int(hop * abs(math.sin(k * .33))), sc)
    return f
def ctext(d, txt, cx, y, px, col):
    d.text((cx - F(px).getlength(txt) / 2, y), txt, font=F(px), fill=col)
# ---------------- A: India
def calendar(g, k):
    d = ImageDraw.Draw(g); x0, y0, x1, y1 = 470, 190, 880, 930
    d.rectangle([x0 - 8, y0 - 8, x1 + 8, y1 + 8], fill=(60, 50, 44)); d.rectangle([x0, y0, x1, y1], fill=(250, 248, 240)); d.rectangle([x0, y0, x1, y0 + 96], fill=(200, 50, 50))
    ctext(d, "JANUARY", (x0 + x1) / 2, y0 + 8, 76, (250, 248, 240))
    cw = (x1 - x0 - 30) / 7
    for i in range(14):
        n = i - 3; cx = x0 + 15 + cw * (i % 7) + cw / 2; y = y0 + 120 + (i // 7) * 82
        if 1 <= n <= 10: ctext(d, str(n), cx, y, 60, (40, 40, 50))
        if n == 3:
            for r in range(4): d.ellipse([cx - 40 - r, y - 4 - r, cx + 40 + r, y + 70 + r], outline=(210, 40, 40))
    ctext(d, "INDIA v ZIM", (x0 + x1) / 2, y0 + 330, 80, (35, 80, 168)); ctext(d, "SUN 3 JAN", (x0 + x1) / 2, y0 + 440, 80, (210, 40, 40))
    d.rectangle([x0 + 40, y0 + 580, x1 - 40, y0 + 590], fill=(220, 214, 200)); d.rectangle([x0 + 40, y0 + 630, x1 - 140, y0 + 640], fill=(220, 214, 200))
def room():
    g = C.room(None); d = ImageDraw.Draw(g); d.rectangle([90, 200, 530, 600], fill=(232, 214, 176)); return g     # no TV: the calendar is the one thing to read
def ind():
    V = Vid(minw=640); c = "ny-ind-six-b1"
    V.cut(50, [], room, front=allof(calendar, put("infan", 4, 250, 2.0, 1330, alt=0, every=9, hop=24)))
    t = V.cut(48, [], room, front=allof(calendar, put("infan", 1, 330, 2.0, 1330), lambda g, k: put("inmum", 0, -100 + min(k, 12) * 16, 1.9, 1330)(g, k)))
    V.text(t, t + 48, [("MUM:", 52, B), ("\"IT'S ONLY ZIMBABWE\"", 64, K)], 1400)
    m = [x[0] for x in E.meta(c)]; bb = m.index("ball"); ff = m.index("field")
    a, z = V.ball(c, pre=16, hold=40, flight=24); V.text(a, a + 16 + (ff - bb), [("IN HIS HEAD, SUNDAY:", 60, B)], 1400)
    t = V.cut(80, [], room, front=allof(calendar, put("infan", 2, 330, 2.0, 1330, hop=60), put("inmum", 2, 100, 1.9, 1330))); V.sfx.append((t, "cheer", .28))
    V.text(t, t + 80, [("HIM:", 52, B), ("\"A SIX IS A SIX, MUM.\"", 64, K)], 1400)
    return V, "2027-01-01-a-india-back"
# ---------------- B: backyard
def yardbg():
    if "yardny" not in C._bg:
        g = Image.new("RGBA", (C.W, C.H), (150, 200, 236, 255)); d = ImageDraw.Draw(g)
        d.rectangle([0, 160, 640, 420], fill=(240, 228, 196)); d.polygon([(-20, 160), (660, 160), (600, 90), (20, 90)], fill=(176, 64, 52))
        d.rectangle([90, 230, 250, 360], fill=(250, 250, 250)); d.rectangle([104, 244, 236, 346], fill=(140, 196, 232)); d.rectangle([380, 250, 470, 420], fill=(120, 80, 50))
        for x in range(0, C.W, 54): d.rectangle([x, 380, x + 48, 760], fill=(150, 110, 72)); d.rectangle([x, 380, x + 8, 760], fill=(128, 92, 60))
        d.rectangle([0, 420, C.W, 436], fill=(116, 84, 54)); d.rectangle([0, 700, C.W, 716], fill=(116, 84, 54))
        d.rectangle([0, 760, C.W, C.H], fill=(110, 170, 80))
        for y in range(760, C.H, 70): d.rectangle([0, y, C.W, y + 34], fill=(118, 178, 86))
        d.polygon([(420, 900), (660, 900), (900, 1700), (180, 1700)], fill=(214, 172, 122))
        ctext(d, "FIRST BALL", 540, 440, 120, (250, 250, 246)); ctext(d, "OF 2027", 540, 560, 120, (250, 250, 246))
        C._bg["yardny"] = g
    return C._bg["yardny"].copy()
def stumps(g, k, down=False):
    d = ImageDraw.Draw(g)
    for sx in (370, 396, 422): d.rectangle([sx, 1130, sx + 14, 1290], fill=(236, 214, 160))
    d.rectangle([366, 1122, 440, 1130], fill=(236, 214, 160))
def nobar(g):
    g = g.convert("RGB"); col = g.crop((0, 0, 24, 128)).resize((1, 128)); g.paste(col.resize((C.W, 128)), (0, 0)); return g
def yard():
    V = Vid(minw=640); c = "ny-yard-0"
    scene = lambda bat, batx, lach, nan, hb=0, hl=0, hn=0, alt=None, lalt=None, nalt=None: allof(stumps, put("nan", nan, 150, 1.6, 1200, hop=hn, alt=nalt, every=5), put("batkid", bat, batx, 1.6, 1290, hop=hb, alt=alt, every=6), put("lachy", lach, 880, 1.5, 1320, hop=hl, alt=lalt, every=6))
    V.cut(40, [], yardbg, front=scene(0, 520, 3, 0, alt=1))
    m = [x[0] for x in E.meta(c)]; b = m.index("ball"); r = m.index("result"); fr = E.seq(c, b - 14, r + 52)
    a = V.game(fr, over=lambda g, k: nobar(g)); V.sfx += [(a + 14 + (r - b), "stumps", .35), (a + 14 + (r - b) + 8, "ooh", .25)]; V.last = lambda: nobar(E.fr(*fr[-1]))
    t = V.cut(60, [], yardbg, front=scene(2, 520, 3, 1)); V.text(t, t + 60, [("HIM:", 52, B), ("\"CAN'T GET OUT", 64, K), ("FIRST BALL.\"", 64, K)], 1384)
    t = V.cut(72, [], yardbg, front=scene(0, 520, 1, 2, hl=70, lalt=2, nalt=1)); V.sfx.append((t, "groan", .22))
    V.text(t, t + 72, [("LACHY:", 52, B), ("\"WHO MADE THAT RULE?!\"", 64, R)], 1410)
    return V, "2027-01-01-b-first-ball"
# ---------------- C: England
def placard(l1, l2, cx=540, y=330, flip=None):
    def f(g, k):
        im = Image.new("RGBA", (740, 250), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rectangle([0, 0, 739, 249], fill=(60, 40, 20)); d.rectangle([10, 10, 729, 239], fill=(244, 238, 220))
        ctext(d, l1, 370, 28, 62, (28, 42, 90)); ctext(d, l2, 370, 124, 76, (200, 40, 40))
        s = 1.0 if flip is None else abs(math.cos(min(1, k / flip) * math.pi)) if k < flip else 1.0
        w = max(8, int(740 * s)); im = im.resize((w, 250), Image.NEAREST)
        dd = ImageDraw.Draw(g); dd.rectangle([cx - 9, y + 240, cx + 9, 1300], fill=(110, 76, 44)); g.alpha_composite(im, (int(cx - w / 2), y))
    return f
def eng():
    V = Vid(minw=640); c1, c2 = "ny-brook11-b1", "ny-brook11-b2"
    V.cut(50, [], nye, front=allof(fireworks, placard("ENGLAND'S 2027 RESOLUTION:", "LEAVE THE SHORT BALL"), put("engfan", 0, 300, 1.6, 1300, hop=20), put("engmate", 2, 790, 1.6, 1300)))
    TAG = "HIGHLIGHTS: 2ND TEST, CENTURION, 29 DEC 2026"
    fs = lambda c: (lambda m: 14 + m.index("field") - m.index("ball"))([x[0] for x in E.meta(c)])
    a, z = V.ball(c1, pre=14, hold=34, flight=22); V.text(a, a + fs(c1), [("BROOK v RABADA", 66, K)], 1410)
    a2, z2 = V.ball(c2, pre=14, hold=50, flight=22); V.text(a2, a2 + fs(c2), [("NEXT BALL", 66, R)], 1410)
    V.tag = [(a, a + fs(c1)), (a2, a2 + fs(c2)), TAG]
    t = V.cut(84, [], nye, front=allof(fireworks, lambda g, k: placard("ENGLAND'S 2027 RESOLUTION:" if k < 7 else "AMENDED: HIT THE FIRST ONE.", "LEAVE THE SHORT BALL" if k < 7 else "LEAVE THE SECOND ONE.", flip=14)(g, k),
              put("engfan", 1, 300, 1.6, 1300, alt=4, every=12), put("engmate", 0, 790, 1.6, 1300, hop=40)))
    V.sfx.append((t + 10, "cheer", .2))
    return V, "2027-01-01-c-england-resolution"
class TagVid(Vid):
    pass
def addtag(V):
    if not getattr(V, "tag", None): return
    spans, txt = V.tag[:-1], V.tag[-1]; base = V.overlay
    tagim = E.panel([(txt, 34, short.COL["gold"])], bg=E.INK, pad=14)
    def ov(g, i):
        g = base(g, i)
        if any(p <= i < q for p, q in spans):
            g = g.convert("RGBA"); im = tagim; E.paste(g, im, C.W / 2, 1410 - 62 - im.height / 2 + 8); g = g.convert("RGB")
        return g
    V.overlay = ov
if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if x != "s"]; sys.argv = [sys.argv[0]] + (["s"] if "s" in sys.argv else [])
    for n in a: V, name = globals()[n](); addtag(V); go(V, name)
