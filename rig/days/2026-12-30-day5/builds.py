# 30 Dec 2026 (Sydney), day 5 at the MCG: python3 builds.py [s] <hope|pat|sickie>. Cutaways are drawn, balls are the game. Staged: logs/2026-12-30-day5-chat.md
import sys, math; from lib import *
from PIL import ImageFont
K, B, R, G = "ink", "blue", "red", "green"
F = lambda px: ImageFont.truetype(E.PX, px)
def board(txt, y=330, px=90, col=(250, 208, 80), cx=540):
    def f(g, k):
        d = ImageDraw.Draw(g); w = F(px).getlength(txt); h = px + 50
        d.rectangle([cx - w / 2 - 40, y, cx + w / 2 + 40, y + h], fill=(20, 20, 30)); d.rectangle([cx - w / 2 - 28, y + 12, cx + w / 2 + 28, y + h - 12], fill=(38, 44, 62)); d.text((cx - w / 2, y + 14), txt, font=F(px), fill=col)
    return f
def trim(V, c, pre, post, over=None):
    m = [x[0] for x in E.meta(c)]; b = m.index("ball"); n = next(i for i in range(b, len(m)) if m[i] != "ball"); fr = E.seq(c, b - pre, n + post); a = V.game(fr, over=over); V.sfx.append((a + len(fr) - post - 4, "bat", .3)); V.last = lambda: E.fr(*fr[-1]).convert("RGB"); return a, a + len(fr)
close = lambda g, k: g.crop((130, 440, 740, 1524)).resize((C.W, C.H), Image.NEAREST)
def put(cid, p, x, sc=1.75, feet=1250, hop=0, still=False):
    return lambda g, k: C.put(g, C.spr(cid, p, 0 if still else k, sc), x, feet - int(hop * abs(math.sin(k * .33))), sc)
# ---- hope
def meter(val):
    """the hope meter: val(k) is 0 to 100"""
    def f(g, k):
        v = val(k); d = ImageDraw.Draw(g); x0, x1, y0, y1 = 756, 884, 440, 1190; c = (70, 170, 80) if v > 60 else (238, 180, 50) if v > 25 else (206, 56, 50)
        t = f"{int(v)}%"; px = 110; w = F(px).getlength(t); d.rectangle([640, 216, 1000, 418], fill=(20, 20, 30)); d.rectangle([652, 228, 988, 406], fill=(38, 44, 62))
        h = "HOPE"; d.text((820 - F(64).getlength(h) / 2, 230), h, font=F(64), fill=(244, 240, 226)); d.text((820 - w / 2, 288), t, font=F(px), fill=c)
        d.rectangle([x0 - 14, y0 - 14, x1 + 14, y1 + 14], fill=(20, 20, 30)); d.rectangle([x0, y0, x1, y1], fill=(66, 72, 92)); y = y1 - (y1 - y0) * v / 100
        d.rectangle([x0, y, x1, y1], fill=c); d.rectangle([x0, y, x0 + 24, y1], fill=tuple(min(255, int(q * 1.2)) for q in c))
        for i in range(1, 10): yy = y0 + (y1 - y0) * i / 10; d.rectangle([x1 - 40, yy - 3, x1, yy + 3], fill=(20, 20, 30))
    return f
def lounge():
    g = C.room(None); C.couch_front(g); return g
def tv(frames):
    def f():
        g = C.room(E.fr(*frames)); C.couch_front(g); return g
    return f
def hope():
    V = Vid(); c = "d5-sm-out-b1"; m = [x[0] for x in E.meta(c)]; b = m.index("ball"); TV = tv((c, b - 12)); lounge = tv((c, b + 22)); wob = lambda v: (lambda k: v + 1.5 * math.sin(k * .5))
    V.cut(52, [], TV, front=allof(put("dad", 2, 250, hop=40), put("kidf", 1, 520, hop=60), meter(wob(97)))); V.text(0, 52, [("AUSSIE FANS, 11AM TODAY", 52, B), ("\"SMITH'S GOT THIS\"", 66, K)]); V.sfx.append((0, "cheer", .25))
    a, z = trim(V, c, 14, 3); V.text(a, z, [("NATHAN SMITH", 58, K), ("TO STEVE SMITH", 58, K)])
    t = V.cut(66, [], lounge, front=allof(put("dad", 3, 250), put("kidf", 0, 520), meter(lambda k: max(2, 97 - max(0, k - 6) ** 1.5 * .75)))); V.text(t, t + 66, [("SMITH OUT FOR 84", 66, R), ("AUSTRALIA 277 FOR 6", 54, K)]); V.sfx += [(t, "ooh", .3), (t + 18, "groan", .3)]
    t = V.cut(44, [], lounge, front=allof(put("dad", 0, 250), put("kidf", 2, 520), meter(wob(3)))); V.text(t, t + 44, [("\"DAD, WHO'S NEXT?\"", 66, K)])
    t = V.cut(52, [], lounge, front=allof(put("dad", 2, 250, hop=40), put("kidf", 1, 520, hop=60), meter(lambda k: min(64, 3 + max(0, k - 6) * 2.4)))); V.text(t, t + 52, [("\"PAT CUMMINS\"", 78, K)]); V.sfx.append((t + 6, "cheer", .3))
    t = V.cut(72, [], lounge, front=allof(put("dad", 3, 250, still=True), put("kidf", 0, 520, still=True), meter(lambda k: 64))); V.text(t, t + 72, [("\"NOBODY MOVE\"", 80, K)])
    return V, "2026-12-30-hope"
# ---- Cummins
def sheds():
    """a dressing room: lockers, a bench, kit"""
    if "sheds" not in C._bg:
        g = Image.new("RGBA", (C.W, C.H), (206, 200, 186, 255)); d = ImageDraw.Draw(g)
        d.rectangle([0, 0, C.W, 230], fill=(226, 222, 210)); d.rectangle([0, 230, C.W, 246], fill=(30, 90, 52))
        for i in range(5):
            x = 14 + i * 214; d.rectangle([x, 520, x + 196, 1120], fill=(122, 84, 52)); d.rectangle([x + 12, 532, x + 184, 1108], fill=(88, 58, 36)); d.rectangle([x + 12, 640, x + 184, 652], fill=(122, 84, 52))
            d.rectangle([x + 40, 590, x + 110, 640], fill=(30, 90, 52)); d.rectangle([x + 96, 624, x + 128, 640], fill=(24, 72, 42))                     # caps on the shelf
            d.rectangle([x + 60, 690, x + 140, 860], fill=(240, 240, 234)); d.rectangle([x + 60, 760, x + 140, 770], fill=(30, 107, 58)); d.rectangle([x + 150, 860, x + 170, 1100], fill=(222, 186, 128)); d.rectangle([x + 154, 800, x + 166, 860], fill=(90, 58, 32))
        d.rectangle([0, 1120, C.W, 1160], fill=(164, 118, 74)); d.rectangle([0, 1160, C.W, 1176], fill=(110, 76, 46))
        d.rectangle([0, 1176, C.W, C.H], fill=(92, 104, 112))
        for y in range(1176, C.H, 84): d.rectangle([0, y, C.W, y + 6], fill=(80, 92, 100))
        for x in range(0, C.W, 120): d.rectangle([x, 1176, x + 6, C.H], fill=(80, 92, 100))
        C._bg["sheds"] = g
    return C._bg["sheds"].copy()
def tower(x0, v=0, at=None, feet=1250, wob=14, face=4):
    """Pat with the team on his shoulders; at[i] = the frame rider i drops in (None: all up already)"""
    def f(g, k):
        x = x0 + v * k; bob = int(16 * abs(math.sin(k * .3))) if v else 0; sw = wob * math.sin(k * .16)
        for i, (cid, p, dx, dy, s) in enumerate((("tm1", 1, -104, 488, .92), ("tm2", 0, 104, 488, .92), ("tm3", 0, 0, 806, .92))):
            if at is None or k >= at[i]:
                q = 1 if at is None else min(1, (k - at[i]) / 8); C.put(g, C.spr(cid, p, k, s), x + dx + sw * (1.0 if i < 2 else 2.2), feet - bob - dy - int((1 - q) ** 2 * 420), s)
        C.put(g, C.spr("pat", face, k, 1.5), x, feet - bob, 1.5)
    return f
def pat():
    V = Vid()
    V.cut(54, [], sheds, front=allof(put("coach", 0, 270, 1.8), put("pat", 1, 760, 1.95), board("AUS 277/6", 300))); V.text(0, 54, [("SMITH'S OUT", 60, B), ("\"PAT, WE NEED YOU AGAIN\"", 58, K)])
    a, z = trim(V, "d2-cum-b1", 10, 10, over=close); V.text(a, z, [("HE TOP SCORED", 58, B), ("WITH 58", 66, K)])
    t = V.cut(48, [], sheds, front=allof(put("pat", 2, 540, 2.0), board("33.2 OVERS", 300))); V.text(t, t + 48, [("THEN BOWLED 33 OVERS", 54, B), ("\"CAN I SIT DOWN?\"", 64, K)])
    t = V.cut(62, [], sheds, front=tower(540, at=(8, 21, 34))); V.text(t, t + 62, [("\"RIGHT. EVERYONE ON\"", 64, K)]); V.sfx += [(t + 14 + i * 13, "bat", .22) for i in range(3)]
    t = V.cut(96, [], field, front=tower(250, 4.4, face=4)); V.sfx += [(t, "cheer", .32), (t + 8, "applause", .26)]; V.text(t, t + 50, [("THE CAPTAIN", 58, B), ("CARRYING THE TEAM", 64, K)]); V.text(t + 50, t + 96, [("\"ARE WE THERE YET?\"", 66, K)])
    return V, "2026-12-30-cummins"
# ---- sickie
def office():
    if "office" not in C._bg:
        g = Image.new("RGBA", (C.W, C.H), (196, 206, 214, 255)); d = ImageDraw.Draw(g); d.rectangle([0, 1180, C.W, C.H], fill=(112, 118, 130)); d.rectangle([0, 1160, C.W, 1182], fill=(236, 238, 240))
        d.rectangle([80, 240, 1000, 640], fill=(236, 238, 240)); d.rectangle([100, 260, 980, 620], fill=(140, 200, 240)); r = random.Random(8)
        for i in range(9): x = 110 + i * 96; h = r.randint(90, 280); d.rectangle([x, 620 - h, x + 80, 620], fill=(92, 112, 138)); [d.rectangle([x + 14 + q * 26, 634 - h + w, x + 26 + q * 26, 650 - h + w], fill=(214, 224, 160)) for q in range(2) for w in range(0, h - 34, 40)]
        for x in (320, 540, 760): d.rectangle([x - 6, 260, x + 6, 620], fill=(236, 238, 240))
        C._bg["office"] = g
    return C._bg["office"].copy()
def desk(g, k):
    d = ImageDraw.Draw(g); d.rectangle([120, 1010, 960, 1060], fill=(150, 104, 66)); d.rectangle([150, 1060, 930, 1262], fill=(122, 82, 52)); d.rectangle([700, 860, 880, 990], fill=(40, 42, 52)); d.rectangle([714, 874, 866, 976], fill=(110, 170, 210)); d.rectangle([770, 990, 810, 1010], fill=(40, 42, 52)); d.rectangle([220, 940, 280, 1010], fill=(244, 244, 240)); d.rectangle([280, 956, 298, 990], fill=(244, 244, 240))
def screen(who):
    """the ground's big screen, showing the crowd"""
    def f(g, k):
        s = C.stand(); [w(s, k) for w in who]; im = s.crop((90, 420, 990, 1080)).resize((900, 660), Image.NEAREST); d = ImageDraw.Draw(g)
        for x in (260, 780): d.rectangle([x, 900, x + 40, 1010], fill=(60, 64, 78))
        d.rectangle([60, 160, 1020, 920], fill=(20, 20, 30)); g.paste(im.convert("RGB"), (90, 236)); d.text((540 - F(60).getlength("FAN CAM") / 2, 166), "FAN CAM", font=F(60), fill=(250, 208, 80))
    return f
def fans(g, k):
    for cid, p, x in (("dad", 2, 120), ("kidf", 1, 960)): C.put(g, C.spr(cid, p, k, 1.3), x, 1120 - int(40 * abs(math.sin(k * .3 + x))), 1.3)
def sickie():
    V = Vid()
    V.cut(54, [], lambda: C.room(None), front=allof(lambda g, k: C.couch_front(g), put("me", 0, 540, 2.0))); V.text(0, 54, [("DAY 5 AT THE MCG, 8AM", 54, B), ("\"SORRY BOSS, I'M CROOK\"", 60, K)])
    t = V.cut(42, [], office, front=allof(put("boss", 0, 520, 1.9), desk)); V.text(t, t + 42, [("\"STAY IN BED, MATE\"", 64, K)])
    t = V.cut(48, [("mefan", [0, 3], 540, 2.0, 10, 60)], C.stand, extra=fans, front=lambda g, k: beachball(g, k)); V.text(t, t + 48, [("10.30AM", 58, B), ("FEELING MUCH BETTER", 60, K)]); V.sfx.append((t, "cheer", .3))
    a, z = trim(V, "d5-sm-four-b1", 6, 10, over=close); V.text(a, z, [("LOVELY SHOT", 68, K)])
    t = V.cut(50, [], field, front=screen([fans, put("mefan", 0, 540, 1.6, 1180, 50)])); V.text(t, t + 50, [("OH NO", 100, R)]); V.sfx.append((t, "cheer", .26))
    t = V.cut(46, [("mefan", [2], 540, 2.0, 99)], C.stand); V.text(t, t + 46, [("\"THE BOSS WILL SEE THIS\"", 60, K)]); V.sfx.append((t, "ooh", .28))
    t = V.cut(92, [], C.stand, front=allof(put("mefan", 1, 300, 1.9), lambda g, k: put("boss", 1 if k < 40 else 2, 1200 - min(k, 14) * 32, 1.9, hop=50 if k < 40 else 0)(g, k))); V.sfx.append((t + 4, "cheer", .3))
    V.text(t, t + 42, [("THE BOSS, NEXT SEAT", 60, B)]); V.text(t + 42, t + 92, [("\"I WON'T SAY ANYTHING", 56, K), ("IF YOU DON'T\"", 56, K)])
    return V, "2026-12-30-sickie"
if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if x != "s"]; sys.argv = [sys.argv[0]] + (["s"] if "s" in sys.argv else [])
    for n in a: V, name = globals()[n](); go(V, name)
