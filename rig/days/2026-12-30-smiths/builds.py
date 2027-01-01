# 30 Dec 2026 (Sydney): "Choose your Smith" (Michael's idea). python3 builds.py [s]. The select screens are drawn, the balls are the game. Real and staged: logs/2026-12-30-smiths-chat.md
import sys, math; from lib import *
from PIL import ImageFont
K, B, R = "ink", "blue", "red"
F = lambda px: ImageFont.truetype(E.PX, px)
GOLD, INK, CREAM = (250, 208, 80), (20, 20, 30), (244, 240, 226)
SIDE = {"steve": dict(name="STEVE", team="AUSTRALIA", bg=(116, 186, 122), dk=(84, 156, 96), bar=(242, 194, 0), tx=(20, 60, 34)),
        "nathan": dict(name="NATHAN", team="NEW ZEALAND", bg=(70, 78, 96), dk=(48, 54, 70), bar=(240, 240, 236), tx=(20, 20, 30))}
def mid(d, t, cx, y, px, col, sh=True):
    x = cx - F(px).getlength(t) / 2
    if sh: d.text((x + 6, y + 6), t, font=F(px), fill=INK)
    d.text((x, y), t, font=F(px), fill=col)
def back(a, b):
    """dithered night gradient in 20 px blocks"""
    key = ("bk", a, b)
    if key not in C._bg:
        g = Image.new("RGBA", (C.W, C.H), a + (255,)); d = ImageDraw.Draw(g); s = 20; M4 = ((0, 8, 2, 10), (12, 4, 14, 6), (3, 11, 1, 9), (15, 7, 13, 5))
        for y in range(0, C.H, s):
            for x in range(0, C.W, s):
                if y / C.H * 16 > M4[y // s % 4][x // s % 4] + .5: d.rectangle([x, y, x + s - 1, y + s - 1], fill=b)
        C._bg[key] = g
    return C._bg[key].copy()
def select(pose, cur, title, n=0):   # n: frames before the pointer shows (a text box sits there)
    """both Smiths side by side, the gold frame on cur(k)"""
    def f(k):
        g = back((34, 28, 70), (74, 44, 104)); d = ImageDraw.Draw(g); on = cur(k)
        for i, t in enumerate(title): mid(d, t, 540, 215 + i * 142, 150, GOLD if i else CREAM)
        for cid, x0 in (("steve", 80), ("nathan", 560)):
            s = SIDE[cid]; x1, y0, y1, lit = x0 + 440, 560, 1330, on == cid
            if lit: d.rectangle([x0 - 22, y0 - 22, x1 + 22, y1 + 22], fill=INK); d.rectangle([x0 - 16, y0 - 16, x1 + 16, y1 + 16], fill=GOLD)
            d.rectangle([x0, y0, x1, y1], fill=INK); d.rectangle([x0 + 8, y0 + 8, x1 - 8, y1 - 8], fill=s["bg"] if lit else s["dk"])
            for y in range(y0 + 8, y1 - 170, 48): d.rectangle([x0 + 8, y, x1 - 8, y + 23], fill=s["dk"])
            C.put(g, C.spr(cid, pose[cid], k if lit else 0, 1.7), (x0 + x1) / 2, 1160 - (int(16 * abs(math.sin(k * .4))) if lit else 0), 1.7)
            d.rectangle([x0 + 8, 1168, x1 - 8, y1 - 8], fill=s["bar"]); mid(d, s["name"], (x0 + x1) / 2, 1166, 100, s["tx"], False); mid(d, s["team"], (x0 + x1) / 2, 1258, 50, s["tx"], False)
        x = 300 if on == "steve" else 780; y = 1382 + (k // 5 % 2) * 12                                              # the pointer
        for q in range(4 if k >= n else 0): d.rectangle([x - 14 - q * 14, y + q * 14, x + 14 + q * 14, y + q * 14 + 14], fill=GOLD)
        return g
    return f
def stats(cid, pose, rows, special):
    """one Smith, full screen, his numbers coming up line by line"""
    s = SIDE[cid]
    def f(k):
        g = back(s["dk"], s["bg"]); d = ImageDraw.Draw(g); mid(d, s["name"] + " SMITH", 540, 170, 150, CREAM)
        d.rectangle([130, 1010, 950, 1034], fill=INK); C.put(g, C.spr(cid, pose, k, 1.85), 540, 1016 - int(14 * abs(math.sin(k * .3))), 1.85)
        d.rectangle([80, 1050, 1000, 1500], fill=INK); d.rectangle([90, 1060, 990, 1490], fill=CREAM)
        for i, (a, b) in enumerate(rows):
            if k >= 5 + i * 8: d.text((120, 1076 + i * 100), a, font=F(76), fill=(36, 70, 150)); d.text((960 - F(76).getlength(b), 1076 + i * 100), b, font=F(76), fill=INK)
        if k >= 5 + len(rows) * 8:
            d.rectangle([90, 1286, 990, 1490], fill=(196, 48, 44)); mid(d, "SPECIAL MOVE", 540, 1290, 64, GOLD); mid(d, special, 540, 1366, 92, (255, 255, 255))
        return g
    return f
close = lambda g, k: g.crop((130, 440, 740, 1524)).resize((C.W, C.H), Image.NEAREST)
def trim(V, c, pre, post, over=None):
    m = [x[0] for x in E.meta(c)]; b = m.index("ball"); n = next(i for i in range(b, len(m)) if m[i] != "ball"); fr = E.seq(c, b - pre, n + post); a = V.game(fr, over=over); V.sfx.append((a + len(fr) - post - 4, "bat", .3)); return a, a + len(fr)
def smiths():
    V = Vid(); flick = lambda ts: (lambda k: ("steve", "nathan")[sum(k >= t for t in ts) % 2])
    ts = (12, 22, 32, 40); V.add(56, select({"steve": 2, "nathan": 2}, flick(ts), ["CHOOSE YOUR", "SMITH"])); V.sfx += [(t, "bat", .16) for t in ts]
    t = V.add(62, stats("steve", 1, [("DAY 5, MCG", "84 OFF 199"), ("MCG RUNS", "2ND ALL TIME")], "ONE HAND CATCH")); V.sfx.append((t, "cheer", .24))
    a, z = trim(V, "d4-sm-four-b1", 8, 12, close); V.text(a, z, [("BATTED FOR", 56, B), ("NEARLY 5 HOURS", 60, K)])
    A = lambda g, k: g.crop((206, 424, 626, 1171)).resize((C.W, C.H), Image.NEAREST); c = "d4-smith-r-b1"
    fr = [(c, i) for i in range(96, 150, 2)] + [(c, i) for i in range(150, 188)]; t = V.game(fr, over=A); V.text(t, t + len(fr), [("CATCHES NATHAN SMITH", 58, K), ("WITH ONE HAND", 58, B)]); V.sfx += [(t + 18, "bat", .3), (t + 36, "cheer", .28)]
    t = V.add(62, stats("nathan", 1, [("ADELAIDE", "5 FOR 45"), ("WITH THE BAT", "47 AND 38")], "GETS SMITH OUT")); V.sfx.append((t, "cheer", .24))
    a, z = V.ball("sv-clayton-b1", 10, 28, over=lambda g, k: g.crop((220, 400, 860, 1538)).resize((C.W, C.H), Image.NEAREST)); V.text(a, V.N, [("DAY 4, MCG", 56, B), ("BOWLS JACK CLAYTON", 58, K)])
    a, z = trim(V, "d5-sm-out-b1", 14, 3, close); V.text(a, z, [("NATHAN SMITH", 58, K), ("TO STEVE SMITH", 58, K)])
    ts = (14, 28, 42, 56, 70); t = V.add(92, select({"steve": 3, "nathan": 4}, flick(ts), ["WHO'S YOUR", "PICK?"], 40)); V.text(t, t + 40, [("STEVE SMITH OUT FOR 84", 46, R), ("BOWLER: NATHAN SMITH", 46, K)], 1428); V.sfx += [(t, "ooh", .28)] + [(t + q, "bat", .14) for q in ts]
    return V, "2026-12-30-choose-your-smith"
if __name__ == "__main__": V, name = smiths(); go(V, name)
