# 1 Jan 2027 (Sydney), Michael's "make all 3": python3 builds.py [s] <scg|ump|partner>. Cutaways are the game's own characters (chars.py) on drawn
# backgrounds, every ball is the game. What's simmed, real and staged: logs/2027-01-01-three-chat.md
import sys, math, json, os; from lib import *
from PIL import ImageFont
K, B, R, G = "ink", "blue", "red", "green"
F = lambda px: ImageFont.truetype(E.PX, px)
GOLD, INK, CREAM = (250, 208, 80), (20, 20, 30), (244, 240, 226)
NAVY, RED, GRN = (30, 60, 160), (190, 40, 40), (30, 120, 60)
def mid(d, t, cx, y, px, col, sh=False):
    x = cx - F(px).getlength(t) / 2
    if sh: d.text((x + 6, y + 6), t, font=F(px), fill=INK)
    d.text((x, y), t, font=F(px), fill=col)
def put(cid, p, x, sc=1.75, feet=1250, hop=0, still=False, alt=None, every=8, flip=False, at=None):
    """at: {frame: pose} changes pose at those frames"""
    def f(g, k):
        q = p if alt is None else (p, alt)[(k // every) % 2]
        if at:
            for a in sorted(at):
                if k >= a: q = at[a]
        C.put(g, C.spr(cid, q, 0 if still else k, sc, flip), x, feet - int(hop * abs(math.sin(k * .33))), sc)
    return f
def phases(c): m = [x[0] for x in E.meta(c)]; return m, m.index("ball"), m.index("field"), m.index("result")
def trim(V, c, pre, post, over=None):
    m, b, n, _ = phases(c); fr = E.seq(c, b - pre, n + post); a = V.game(fr, over=over); V.sfx.append((a + len(fr) - post - 4, "bat", .3)); V.last = lambda: E.fr(*fr[-1]).convert("RGB"); return a, a + len(fr)
def six(V, c, lines, pre=12, hold=26, flight=24):
    m, b, f, r = phases(c); a, z = V.ball(c, pre, hold, flight=flight); V.text(a, a + pre + f - b + 2, lines); return a, z
def crop60(V, c, crop, pre=40, post=34, step=2, tail=0):
    """a close-up from the bowler's end, filmed at 60: real speed to the edge, half speed after"""
    m = [x[0] for x in E.meta(c)]; a = m.index("after"); fr = [(c, i) for i in range(a - pre, a, step)] + [(c, i) for i in range(a, a + post)] + [(c, a + post - 1)] * tail
    z = lambda g: g.crop(crop).resize((C.W, C.H), Image.NEAREST); t = V.game(fr, over=lambda g, k: z(g)); hit = t + len(range(a - pre, a, step)); V.sfx.append((hit, "bat", .3)); V.last = lambda: z(E.fr(*fr[-1]).convert("RGB")); return t, hit
# ------------------------------------------------ 1. the SCG, 100 times
def den():
    if "den" not in C._bg:
        g = Image.new("RGBA", (C.W, C.H), (222, 208, 176, 255)); d = ImageDraw.Draw(g)
        for x in range(0, C.W, 90): d.rectangle([x, 0, x + 44, 1180], fill=(214, 198, 164))
        d.rectangle([0, 1180, C.W, C.H], fill=(150, 108, 72))
        for y in range(1180, C.H, 60): d.rectangle([0, y, C.W, y + 4], fill=(126, 88, 56))
        d.rectangle([0, 1160, C.W, 1182], fill=(244, 240, 228)); d.rectangle([330, 230, 920, 880], fill=(96, 100, 112)); d.rectangle([346, 246, 904, 864], fill=(248, 250, 252)); d.rectangle([346, 246, 904, 256], fill=(222, 228, 236)); d.rectangle([450, 880, 810, 902], fill=(120, 124, 136))
        for x, c in ((490, NAVY), (570, RED), (650, GRN)): d.rectangle([x, 868, x + 56, 880], fill=c)
        C._bg["den"] = g
    return C._bg["den"].copy()
def sums(rows, start=0, cps=2):
    def f(g, k):
        d = ImageDraw.Draw(g); n = start + k * cps
        for t, px, c, y in rows:
            if n <= 0: break
            d.text((625 - F(px).getlength(t) / 2, y), t[:int(n)], font=F(px), fill=c); n -= len(t)
    return f
def scg():
    C_ = json.load(open("sim-starc.json"))["C"]; V = Vid(); him = lambda ps, sw=12, hop=0: [("sums", ps, 190, 1.95, sw, hop)]
    V.cut(66, him([0, 4], 14), den, front=sums([("AUS MUST WIN", 92, RED, 280), ("TO SAVE THE SERIES", 62, NAVY, 400), ("SIM THE SCG TEST", 66, NAVY, 510), ("x 100", 150, GRN, 640)], 14, 1.1)); V.text(0, 66, [("WE SIMMED THE SCG TEST", 60, K), ("100 TIMES IN OUR CRICKET GAME", 46, B)])
    a, z = six(V, "scg-six-b1", [("IN ONE OF THEM", 54, B), ("SMITH MAKES 394", 68, K)])
    t = V.cut(52, him([3]), den, front=sums([("GAME 10", 130, RED, 290), ("DAY 5", 90, NAVY, 450), ("1 RUN TO WIN", 82, NAVY, 560), ("1 WICKET LEFT", 82, NAVY, 660)], 7, 1.2)); V.text(t, t + 52, [("BUT THEN THERE'S GAME 10", 58, K)])
    a, z = trim(V, "scg-tie-dot-b1", 16, 7); V.text(a, z, [("HAZLEWOOD ON STRIKE", 56, B), ("SCORES LEVEL", 66, K)])
    t, hit = crop60(V, "scg-tie-w-b1", (345, 446, 765, 1192), 44, 28, tail=14); V.text(t, hit + 12, [("NEXT BALL", 66, K)]); V.text(hit + 12, V.N, [("CAUGHT. IT'S A TIE", 66, R)]); V.sfx += [(hit + 10, "ooh", .3), (hit + 18, "groan", .25)]
    t = V.cut(50, him([5]), den, front=sums([("TIE", 260, RED, 290), ("NZ WIN THE SERIES", 66, NAVY, 660)], 3, 1.2)); V.text(t, t + 50, [("\"ONE RUN. ONE.\"", 66, K)])
    t = V.cut(116, him([4, 1], 24), den, front=sums([(f"AUS WIN {C_['AUS']}", 112, GRN, 275), (f"NZ WIN {C_['NZ']}", 104, NAVY, 425), (f"DRAW {C_['DRAW']}", 104, NAVY, 565), (f"TIE {C_['TIE']}", 104, RED, 705)], 0, 1)); V.sfx.append((t + 6, "applause", .22))
    V.text(t, t + 116, [("OUR SIM SAYS AUSTRALIA", 58, K), ("WHAT DO YOU SAY?", 60, R)]); return V, "2027-01-03-scg-sim"
# ------------------------------------------------ 2. who's umpiring?
def finger(x, sc=1.9, feet=1262, t0=0, n=40, face=1):
    """the kid umpire: his arm comes up, slowly, and then the finger"""
    SL, SK, DK = (248, 248, 244, 255), (238, 192, 160, 255), (205, 160, 132, 255)
    def f(g, k):
        im = C.spr("ump", face, k, 1).copy(); d = ImageDraw.Draw(im); d.rectangle([100, 262, 161, 410], fill=(0, 0, 0, 0))
        q = max(0, min(1, (k - t0) / n)); q = q * q * (3 - 2 * q); hy = int((372 - 226 * q) // 6 * 6)                     # the hand's top, in the sprite's own pixels (6)
        if hy > 270: d.rectangle([138, min(300, hy), 155, max(300, hy) + 6], fill=SK); d.rectangle([132, hy, 161, hy + 29], fill=SK); d.rectangle([132, hy + 24, 161, hy + 29], fill=DK)
        else:
            d.rectangle([132, hy + 24, 149, 300], fill=SK); d.rectangle([126, hy, 155, hy + 29], fill=SK); d.rectangle([126, hy + 24, 155, hy + 29], fill=DK)
            fl = int(min(1, max(0, (k - t0 - n * .7) / 8)) * 42 // 6 * 6)
            if fl: d.rectangle([144, hy - fl, 155, hy], fill=SK); d.rectangle([120, hy + 12, 126, hy + 23], fill=SK); d.rectangle([144, hy - fl, 155, hy - fl + 5], fill=(250, 214, 188, 255))
        d.rectangle([138, 283, 161, 324], fill=SL); d.rectangle([138, 283, 143, 324], fill=(214, 214, 208, 255))
        im = im.resize((int(420 * sc), int(520 * sc)), Image.NEAREST); C.put(g, im, x, feet, sc)
    return f
def road():
    if "road" not in C._bg:
        g = Image.new("RGBA", (C.W, C.H), (246, 178, 110, 255)); d = ImageDraw.Draw(g)
        for i, c in enumerate([(92, 62, 110), (142, 78, 112), (196, 100, 104), (230, 134, 96), (246, 170, 104), (250, 200, 130)]): d.rectangle([0, i * 130, C.W, i * 130 + 130], fill=c)
        d.ellipse([640, 560, 900, 820], fill=(255, 232, 160)); r = random.Random(5)
        d.rectangle([0, 780, C.W, 1180], fill=(150, 128, 70))
        for x in range(0, C.W, 30): h = r.randint(10, 46); d.rectangle([x, 780 - h, x + 29, 790], fill=(92, 82, 62))
        for x in (80, 980): d.rectangle([x, 560, x + 26, 900], fill=(84, 58, 44)); d.rectangle([x - 90, 470, x + 110, 620], fill=(70, 92, 58)); d.rectangle([x - 50, 420, x + 70, 480], fill=(82, 106, 66))
        for x in range(0, C.W, 120): d.rectangle([x, 850, x + 12, 960], fill=(108, 84, 60))
        d.rectangle([0, 870, C.W, 876], fill=(190, 180, 170)); d.rectangle([0, 915, C.W, 921], fill=(190, 180, 170))
        d.rectangle([0, 1010, C.W, C.H], fill=(84, 82, 92)); d.rectangle([0, 1010, C.W, 1030], fill=(186, 150, 96)); d.rectangle([0, 1290, C.W, C.H], fill=(98, 94, 102)); d.rectangle([0, 1290, C.W, 1298], fill=(230, 226, 214))
        C._bg["road"] = g
    return C._bg["road"].copy()
def roadsign(x0, v):
    def f(g, k):
        x = x0 - v * k; d = ImageDraw.Draw(g); d.rectangle([x - 9, 700, x + 9, 1040], fill=(150, 150, 156)); d.rectangle([x - 190, 470, x + 190, 720], fill=(240, 240, 234)); d.rectangle([x - 178, 482, x + 178, 708], fill=(28, 104, 62)); mid(d, "HOME", x, 488, 100, (250, 250, 246)); mid(d, "9 KM", x, 590, 100, (250, 250, 246))
    return f
def car(x0, v, y=1240):
    """the captain's ute, going past the kid"""
    def f(g, k):
        x = x0 + v * k
        if x > 1500 or x < -900: return
        d = ImageDraw.Draw(g); b = k // 2 % 2 * 4; M, D, W_ = (138, 36, 50), (104, 26, 38), (176, 214, 232)
        d.rectangle([x, y - 190 + b, x + 640, y - 40 + b], fill=M); d.rectangle([x, y - 76 + b, x + 640, y - 40 + b], fill=D); d.rectangle([x + 250, y - 330 + b, x + 480, y - 190 + b], fill=M); d.rectangle([x + 276, y - 306 + b, x + 456, y - 196 + b], fill=W_)
        d.rectangle([x + 330, y - 280 + b, x + 410, y - 196 + b], fill=(122, 76, 50)); d.rectangle([x + 326, y - 300 + b, x + 414, y - 268 + b], fill=(23, 17, 14)); d.rectangle([x + 384, y - 254 + b, x + 396, y - 238 + b], fill=(250, 250, 250))
        d.rectangle([x + 20, y - 240 + b, x + 200, y - 190 + b], fill=(38, 42, 60)); d.rectangle([x + 60, y - 262 + b, x + 84, y - 190 + b], fill=(222, 186, 128)); d.rectangle([x + 616, y - 160 + b, x + 644, y - 120 + b], fill=(255, 236, 150)); d.rectangle([x - 4, y - 160 + b, x + 14, y - 120 + b], fill=(230, 60, 50))
        for wx in (x + 90, x + 450): d.rectangle([wx, y - 84, wx + 110, y + 20], fill=(24, 24, 30)); d.rectangle([wx + 32, y - 54, wx + 78, y - 10], fill=(176, 180, 190))
        for q in range(4): e = (k * 3 + q * 40) % 160; d.rectangle([x - 60 - e, y - 20 - q * 14, x - 30 - e, y + 4 - q * 14], fill=(176, 160, 140))
    return f
def kitbag(x, feet, k): return lambda g: (ImageDraw.Draw(g).rectangle([x - 130, feet - 84, x + 10, feet - 24], fill=(38, 42, 60)), ImageDraw.Draw(g).rectangle([x - 130, feet - 60, x + 10, feet - 48], fill=(138, 36, 50)), ImageDraw.Draw(g).rectangle([x - 110, feet - 130, x - 94, feet - 84], fill=(222, 186, 128)))
def ump():
    V = Vid(minw=640); sq = lambda a=None, b=None, c=None, kid=None, cp=None: allof(put("cl1", 0, 455, 1.45, 1200, at=a), put("cl2", 0, 770, 1.45, 1200, at=b), put("cl3", 0, 955, 1.45, 1200, at=c), put("umpkid", 0, 612, 1.3, 1290, at=kid), put("capt", 0, 190, 2.0, 1290, at=cp))
    V.cut(54, [], park, front=sq({8: 1}, {14: 1}, {20: 1}, {36: 1})); V.text(0, 54, [("CAPTAIN:", 54, B), ("\"WHO'S UMPIRING?\"", 74, K)])
    t = V.cut(38, [], park, front=allof(put("cl1", 2, 455, 1.45, 1200), put("cl2", 2, 770, 1.45, 1200), put("cl3", 2, 955, 1.45, 1200, hop=30), put("umpkid", 1, 612, 1.3, 1290), put("capt", 2, 190, 2.0, 1290))); V.text(t, t + 38, [("EVERYONE:", 54, B), ("\"HIM.\"", 84, K)]); V.sfx.append((t, "cheer", .22))
    t, hit = crop60(V, "ump-nick-b1", (345, 446, 765, 1192), 44, 26, tail=8); V.text(t, V.N, [("THE CAPTAIN'S BATTING", 60, B)]); V.sfx.append((hit + 14, "ooh", .3))
    line = lambda capat=None, t0=99: allof(put("keep", 0, 105, 1.3, 1185, hop=46), put("slp", 1, 270, 1.3, 1185, hop=60), finger(540, 1.6, 1285, t0, 44), put("capbat", 0, 915, 1.8, 1290, at=capat, flip=True))
    t = V.cut(34, [], park, front=line()); V.text(t, t + 34, [("\"HOWZAAAT?!\"", 84, R)]); V.sfx.append((t, "cheer", .3))
    t = V.cut(96, [], park, front=line({0: 1, 66: 3}, 20)); V.text(t, t + 62, [("CAPTAIN:", 54, B), ("\"THINK ABOUT YOUR LIFT HOME.\"", 54, K)]); V.text(t + 62, t + 96, [("OUT", 110, R)]); V.sfx += [(t + 62, "groan", .28), (t + 62, "cheer", .2)]
    def home(g, k): x = 430; fe = 1268 - int(16 * abs(math.sin(k * .3))); C.put(g, C.spr("walker", 0 if k < 46 else 3 if k > 400 else 2, k, 1.7), x, fe, 1.7); kitbag(x - 90, fe, k)(g)
    t = V.cut(100, [], road, front=allof(roadsign(840, 1.0), home, car(-900, 30))); V.text(t + 40, t + 100, [("KID:", 54, B), ("\"HE DID NICK IT.\"", 72, K)]); return V, "2027-01-02-whos-umpiring"
# ------------------------------------------------ 3. choose your batting partner
def back(a, b):
    key = ("bk", a, b)
    if key not in C._bg:
        g = Image.new("RGBA", (C.W, C.H), a + (255,)); d = ImageDraw.Draw(g); s = 20; M4 = ((0, 8, 2, 10), (12, 4, 14, 6), (3, 11, 1, 9), (15, 7, 13, 5))
        for y in range(0, C.H, s):
            for x in range(0, C.W, s):
                if y / C.H * 16 > M4[y // s % 4][x // s % 4] + .5: d.rectangle([x, y, x + s - 1, y + s - 1], fill=b)
        C._bg[key] = g
    return C._bg[key].copy()
MEN = {"slog": dict(n=("THE", "SLOGGER"), bg=(236, 150, 70), dk=(206, 112, 52)), "blok": dict(n=("THE", "BLOCKER"), bg=(112, 150, 196), dk=(78, 112, 160)), "yesno": dict(n=("YES, NO,", "SORRY"), bg=(120, 184, 120), dk=(84, 150, 92))}
IDS = list(MEN)
def select(pose, cur, title, strip=None):
    def f(k):
        g = back((34, 28, 70), (74, 44, 104)); d = ImageDraw.Draw(g); on = cur(k)
        for i, (t, px) in enumerate(title): mid(d, t, 540, 200 + i * 130, px, GOLD if i else CREAM, True)
        if strip: w = F(84).getlength(strip) / 2 + 40; d.rectangle([540 - w, 478, 540 + w, 590], fill=INK); d.rectangle([540 - w + 10, 488, 540 + w - 10, 580], fill=(196, 48, 44)); mid(d, strip, 540, 482, 84, (255, 255, 255))
        for i, cid in enumerate(IDS):
            s = MEN[cid]; x0, y0, y1 = 48 + i * 334, 660, 1360; x1 = x0 + 316; cx = (x0 + x1) / 2; lit = on == cid
            if lit: d.rectangle([x0 - 16, y0 - 22, x1 + 16, y1 + 22], fill=INK); d.rectangle([x0 - 10, y0 - 16, x1 + 10, y1 + 16], fill=GOLD)
            d.rectangle([x0, y0, x1, y1], fill=INK); d.rectangle([x0 + 8, y0 + 8, x1 - 8, y1 - 8], fill=s["bg"] if lit else s["dk"])
            for y in range(y0 + 8, y1 - 170, 48): d.rectangle([x0 + 8, y, x1 - 8, y + 23], fill=s["dk"])
            C.put(g, C.spr(cid, pose[cid], k if lit else 0, 1.5), cx, 1184 - (int(16 * abs(math.sin(k * .4))) if lit else 0), 1.5)
            d.rectangle([x0 + 8, 1190, x1 - 8, y1 - 8], fill=CREAM); mid(d, s["n"][0], cx, 1192, 62, INK); mid(d, s["n"][1], cx, 1254, 84, (138, 36, 50))
        x = 48 + IDS.index(on) * 334 + 158; y = 1400 + (k // 5 % 2) * 12
        for q in range(4): d.rectangle([x - 14 - q * 14, y + q * 14, x + 14 + q * 14, y + q * 14 + 14], fill=GOLD)
        return g
    return f
def stats(cid, pose, rows, special):
    s = MEN[cid]
    def f(k):
        g = back(s["dk"], s["bg"]); d = ImageDraw.Draw(g); mid(d, " ".join(s["n"]), 540, 170, 140, CREAM, True)
        d.rectangle([130, 1010, 950, 1034], fill=INK); C.put(g, C.spr(cid, pose, k, 1.85), 540, 1016 - int(14 * abs(math.sin(k * .3))), 1.85)
        d.rectangle([80, 1050, 1000, 1500], fill=INK); d.rectangle([90, 1060, 990, 1490], fill=CREAM)
        for i, (a, b) in enumerate(rows):
            if k >= 4 + i * 13: d.text((120, 1076 + i * 100), a, font=F(76), fill=(36, 70, 150)); d.text((960 - F(76).getlength(b), 1076 + i * 100), b, font=F(76), fill=INK)
        if k >= 4 + len(rows) * 13: d.rectangle([90, 1286, 990, 1490], fill=(196, 48, 44)); mid(d, "SPECIAL MOVE", 540, 1290, 64, GOLD); mid(d, special, 540, 1366, 92, (255, 255, 255))
        return g
    return f
def partner():
    V = Vid(); flick = lambda ts: (lambda k: IDS[sum(k >= t for t in ts) % 3]); ts = (18, 34, 50, 64); pose = {"slog": 0, "blok": 0, "yesno": 1}
    V.add(76, select(pose, flick(ts), [("CHOOSE YOUR", 140), ("BATTING PARTNER", 140)], "12 OFF THE LAST OVER")); V.sfx += [(t, "bat", .16) for t in ts]
    t = V.add(86, stats("slog", 0, [("SHOTS HE KNOWS", "1"), ("RUNS SINGLES", "NEVER")], "EYES SHUT, SWING")); V.sfx.append((t, "cheer", .24)); six(V, "cp-slog-b1", [("FIRST BALL", 66, K)], 16, 34, 26)
    t = V.add(86, stats("blok", 2, [("STRIKE RATE", "4"), ("LAST HIT A FOUR", "2009")], "LOVELY DEFENCE")); V.sfx.append((t, "applause", .22))
    m, b, f, r = phases("cp-block-b1"); a, z = V.ball("cp-block-b1", 16, 36, flight=14); V.text(a, a + 16 + f - b, [("FIRST BALL", 66, K)]); V.text(z, V.N, [("STILL NEED 12", 66, R)])
    t = V.add(86, stats("yesno", 1, [("CALLS PER RUN", "3"), ("PARTNERS LEFT", "0")], "RUNS YOU OUT")); V.sfx.append((t, "ooh", .24))
    m, b, f, r = phases("cp-run2-b1"); a, z = V.ball("cp-run2-b1", 18, 40, flight=78); q = a + 18 + f - b
    V.text(a, q + 4, [("YOU'RE ON STRIKE", 62, B)]); V.text(q + 4, q + 30, [("\"YES!\"", 84, G)]); V.text(q + 30, q + 56, [("\"NO!\"", 84, R)]); V.text(q + 56, V.N, [("\"SORRY.\"", 84, K)])
    ts = (20, 40, 60, 80); t = V.add(104, select({"slog": 0, "blok": 3, "yesno": 3}, flick(ts), [("WHO ARE YOU", 140), ("BATTING WITH?", 140)], "12 OFF THE LAST OVER")); V.sfx += [(t + x, "bat", .14) for x in ts]
    return V, "2027-01-06-batting-partner"
if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if x != "s"]; s = "s" in sys.argv; sys.argv = [sys.argv[0]] + (["s"] if s else [])
    for n in a: V, name = globals()[n](); go(V, name)
