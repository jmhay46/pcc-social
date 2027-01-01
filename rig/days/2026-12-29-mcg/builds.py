# python3 builds.py [s] <maths|lunch|smith>: three shorts from day 4 of the Boxing Day Test (Michael picked ideas 3, 4 and 5, 29 Dec Sydney)
import sys, math; from lib import *
from PIL import ImageFont
K, B, R, G = "ink", "blue", "red", "green"
F = lambda px: ImageFont.truetype(E.PX, px)
def den():
    """a lounge room with a big whiteboard"""
    g = Image.new("RGBA", (C.W, C.H), (222, 208, 176, 255)); d = ImageDraw.Draw(g)
    for x in range(0, C.W, 90): d.rectangle([x, 0, x + 44, 1180], fill=(214, 198, 164))
    d.rectangle([0, 1180, C.W, C.H], fill=(150, 108, 72))
    for y in range(1180, C.H, 60): d.rectangle([0, y, C.W, y + 4], fill=(126, 88, 56))
    d.rectangle([0, 1160, C.W, 1182], fill=(244, 240, 228))
    d.rectangle([400, 230, 1010, 880], fill=(96, 100, 112)); d.rectangle([416, 246, 994, 864], fill=(248, 250, 252)); d.rectangle([416, 246, 994, 256], fill=(222, 228, 236))
    d.rectangle([520, 880, 900, 902], fill=(120, 124, 136))
    for x, c in ((560, (30, 60, 160)), (640, (190, 40, 40)), (720, (30, 120, 60))): d.rectangle([x, 868, x + 56, 880], fill=c)
    return g
def sums(rows, start=0, cps=2):
    """rows typed on the whiteboard: (text, px, colour, y)"""
    def f(g, k):
        d = ImageDraw.Draw(g); n = start + k * cps
        for t, px, c, y in rows:
            if n <= 0: break
            d.text((705 - F(px).getlength(t) / 2, y), t[:int(n)], font=F(px), fill=c); n -= len(t)
    return f
NAVY, RED, GRN = (30, 60, 160), (190, 40, 40), (30, 120, 60)
def maths():
    V = Vid(); him = lambda ps, sw=10, hop=0: [("sums", ps, 235, 1.95, sw, hop)]
    V.cut(60, him([1]), den, front=sums([("AUS TRAIL BY 146", 72, RED, 290), ("BAT TODAY", 72, NAVY, 420), ("BAT TOMORROW", 72, NAVY, 520), ("EASY", 120, GRN, 660)], 16, 1))
    V.text(0, 60, [("AUSSIE FAN, BOXING DAY TEST", 48, B), ("\"IF WE BAT UNTIL TEA TOMORROW\"", 48, K)])
    t = V.cut(84, him([0, 4], 12), den, front=sums([("46/0, 7.1 OVERS", 70, RED, 280), ("6.4 AN OVER", 78, NAVY, 380), ("x 90 OVERS", 78, NAVY, 480), ("= 576 RUNS", 72, NAVY, 590), ("LEAD BY 430", 96, GRN, 710)], 0, 1))
    V.text(t, t + 84, [("46 WITHOUT LOSS", 54, B), ("\"HANG ON, WE'RE WINNING THIS\"", 50, K)])
    V.ball("d4-maths-w-b1", 22, 40)
    t = V.cut(34, him([3], 9), den, front=lambda g, k: wipe(g, k)); V.text(t, t + 34, [("46/1", 80, R)])
    t = V.cut(58, him([3, 4], 14, 10), den, front=sums([("NEW PLAN:", 90, NAVY, 340), ("RAIN", 200, RED, 490)], 0, 1)); V.text(t, t + 58, [("FORECAST: 40 DEGREES", 54, B), ("\"COULD STILL RAIN\"", 60, K)])
    return V, "2026-12-29-maths"
def wipe(g, k):
    sums([("46/0, 7.1 OVERS", 70, RED, 280), ("6.4 AN OVER", 78, NAVY, 380), ("x 90 OVERS", 78, NAVY, 480), ("= 576 RUNS", 72, NAVY, 590), ("LEAD BY 430", 96, GRN, 710)], 999)(g, k)
    d = ImageDraw.Draw(g); y = min(864, 256 + k * 26); d.rectangle([416, 256, 994, y], fill=(248, 250, 252))
    x = 440 + int((math.sin(k * .9) + 1) * 215); d.rectangle([x, y - 40, x + 120, y + 16], fill=(60, 64, 76)); d.rectangle([x, y + 4, x + 120, y + 16], fill=(200, 204, 210))
def clock(secs0, secs1, n):
    def f(g, k):
        s = max(0, int(secs0 + (secs1 - secs0) * k / n)); t = f"LUNCH IN {s // 60}:{s % 60:02d}"; d = ImageDraw.Draw(g); w = F(90).getlength(t)
        d.rectangle([540 - w / 2 - 40, 330, 540 + w / 2 + 40, 470], fill=(20, 20, 30)); d.rectangle([540 - w / 2 - 28, 342, 540 + w / 2 + 28, 458], fill=(38, 44, 62)); d.text((540 - w / 2, 346), t, font=F(90), fill=(250, 208, 80))
    return f
def runin(a, b, n, angry=0):
    """the bowler running in from the far end, then pulling up: drawn behind the batter"""
    def f(g, k):
        q = min(1, k / (n * .55)); s = a + (b - a) * q; im = C.spr("bowl", (0 if q < 1 else angry or 1), k, s); hop = 34 * abs(math.sin(k * .7)) if q < 1 else 0
        C.put(g, im, 850 - 60 * q, 900 + 230 * q - hop, s)
    return f
def bird(g, k):
    d = ImageDraw.Draw(g); x = -80 + k * 27; y = 600 + int(math.sin(k * .3) * 30); up = k // 4 % 2; W_, D = (250, 250, 250), (150, 156, 168)
    d.rectangle([x, y, x + 90, y + 28], fill=W_); d.rectangle([x + 84, y - 16, x + 116, y + 12], fill=W_); d.rectangle([x + 116, y - 6, x + 136, y + 4], fill=(240, 170, 50)); d.rectangle([x + 102, y - 10, x + 108, y - 4], fill=(20, 20, 26)); d.rectangle([x - 24, y + 4, x, y + 18], fill=D)
    d.rectangle([x + 24, y - 54, x + 60, y] if up else [x + 24, y + 20, x + 60, y + 66], fill=D)
def lunch():
    V = Vid(); him = lambda p, sw=99: [("bat", p, 380, 2.15, sw)]
    V.cut(48, him([0, 1], 22), field, extra=runin(.9, 1.5, 48), front=clock(120, 95, 48)); V.text(0, 48, [("BATTERS WHEN IT'S NEARLY LUNCH", 46, B), ("\"SORRY, GLOVE\"", 64, K)])
    t = V.cut(44, him([1]), field, extra=allof(runin(.9, 1.5, 44, 2), bird), front=clock(80, 58, 44)); V.text(t, t + 44, [("\"SORRY, BIRD\"", 68, K)])
    t = V.cut(44, him([3]), field, extra=runin(.9, 1.5, 44, 3), front=clock(40, 14, 44)); V.text(t, t + 44, [("\"SORRY, SHOELACE\"", 64, K)])
    b = [x[0] for x in E.meta("d3-lunch-b1")].index("ball"); fr = E.seq("d3-lunch-b1", b - 12, b + 40); m = [x[0] for x in E.meta("d3-lunch-b1")]
    n = next((i for i in range(b, len(m)) if m[i] != "ball"), b + 30); fr = E.seq("d3-lunch-b1", b - 12, n + 6)
    z = lambda g: g.crop((130, 440, 740, 1524)).resize((C.W, C.H), Image.NEAREST)
    a = V.game(fr, over=lambda g, k: z(g)); V.sfx.append((a + len(fr) - 9, "bat", .3)); V.text(a, V.N, [("ONE BALL. BLOCKED.", 62, K)], 1450)
    t = V.cut(80, [("bowl", [4], 800, 1.7, 99)] + [("bat", [4], 380, 2.15, 99, 20)], field, front=clock(0, 0, 1)); V.sfx.append((t, "applause", .3)); V.text(t, t + 80, [("\"OH NO, IS THAT LUNCH?\"", 60, K)])
    return V, "2026-12-29-lunch"
def smith():
    V = Vid(); c = "d4-smith-r-b1"
    A = lambda g: g.crop((206, 424, 626, 1171)).resize((C.W, C.H), Image.NEAREST)
    Z = lambda g: g.crop((288, 418, 558, 898)).resize((C.W, C.H), Image.NEAREST)
    fr = [(c, i) for i in range(80, 206, 2)]; V.game(fr, over=lambda g, k: A(g)); V.text(0, 63, [("BOXING DAY TEST, DAY 4", 52, B), ("NATHAN SMITH EDGES IT", 58, K)])
    V.sfx += [(26, "bat", .3), (42, "ooh", .3), (48, "cheer", .28)]
    sl = [(c, 128 + k // 2) for k in range(0, 120)]; t = V.game(sl, over=lambda g, k: Z(g)); V.text(t, t + 52, [("STEVE SMITH AT SLIP", 60, K)]); V.text(t + 52, t + 120, [("ONE HAND", 84, K), ("THE LEFT ONE", 60, B)])
    V.sfx.append((t + 74, "cheer", .26))
    e = [(c, i) for i in range(188, 246)]; t = V.game(e, over=lambda g, k: A(g)); V.last = lambda: A(E.fr(*e[-1]).convert("RGB")); u = V.N; L = V.last(); V.add(40, lambda k: Image.blend(L, Image.new("RGB", L.size, (10, 10, 16)), .5 * min(1, (k + 1) / 7))); V.text(t, V.N, [("OUT FOR 36", 56, B), ("SMITH, CAUGHT SMITH", 62, K)])
    return V, "2026-12-29-smith-catch"
if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if x != "s"]; sys.argv = [sys.argv[0]] + (["s"] if "s" in sys.argv else [])
    for n in a: V, name = globals()[n](); go(V, name)
