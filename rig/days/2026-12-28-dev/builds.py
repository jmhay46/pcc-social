# python3 builds.py [s] <name>: four "I made a cricket game" shorts, 28 Dec 2026 (s = contact sheet only)
import sys, glob; sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-28-blend"); from lib import *
R, K, B, G, M = "red", "ink", "blue", "green", "gold"
CL = "/tmp/rig/clips/"
def raw(c, a, b, step=1): return [(c, i) for i in range(a, b, step)]
def office():
    if "office" not in C._bg:
        g = Image.new("RGBA", (C.W, C.H), (54, 58, 92, 255)); d = ImageDraw.Draw(g)
        for x in range(0, C.W, 120): d.rectangle([x, 0, x + 58, 1240], fill=(58, 63, 99))
        d.rectangle([0, 1240, C.W, C.H], fill=(122, 86, 58))
        for y in range(1240, C.H, 64): d.rectangle([0, y, C.W, y + 5], fill=(102, 70, 46))
        d.rectangle([90, 260, 400, 600], fill=(240, 236, 220)); d.rectangle([106, 276, 384, 584], fill=(24, 28, 58))      # window, night
        for x, y in ((140, 320), (300, 350), (220, 440), (340, 500), (160, 530)): d.rectangle([x, y, x + 7, y + 7], fill=(230, 230, 210))
        d.rectangle([310, 300, 352, 342], fill=(246, 236, 190)); d.rectangle([241, 276, 249, 584], fill=(240, 236, 220)); d.rectangle([106, 426, 384, 434], fill=(240, 236, 220))
        d.rectangle([680, 280, 990, 520], fill=(90, 60, 38)); d.rectangle([694, 294, 976, 506], fill=(112, 164, 78))                     # a framed ground
        d.ellipse([720, 310, 950, 490], fill=(128, 182, 90)); d.rectangle([822, 360, 848, 440], fill=(212, 168, 130))
        C._bg["office"] = g
    return C._bg["office"].copy()
def desk(g, k):
    d = ImageDraw.Draw(g)
    d.rectangle([120, 1110, 960, 1150], fill=(168, 120, 74)); d.rectangle([120, 1110, 960, 1120], fill=(190, 140, 90))
    for x in (150, 890): d.rectangle([x, 1150, x + 36, 1330], fill=(132, 92, 56))
    d.rectangle([600, 960, 830, 1100], fill=(150, 154, 168)); d.rectangle([612, 972, 818, 1088], fill=(120, 124, 140)); d.rectangle([700, 1016, 730, 1046], fill=(210, 60, 52)); d.rectangle([570, 1098, 860, 1112], fill=(176, 180, 194))
    d.rectangle([230, 1050, 290, 1110], fill=(236, 232, 220)); d.rectangle([290, 1064, 308, 1094], fill=(236, 232, 220))
def dev(V, n, pose, lines, cy=1400, **kw):
    t = V.cut(n, [("dev", pose, 420, 2.1, 10)], office, front=desk, **kw); V.text(t, t + n, lines, cy); return t
RD, WH, PK = ((196, 38, 40), (128, 18, 28), (236, 96, 84)), ((240, 238, 226), (190, 188, 180), (255, 255, 255)), ((232, 72, 140), (166, 34, 96), (255, 140, 190))
def ball(g, cx, cy, r, cols, ang=0.0, s=None, thread=(244, 226, 200)):
    """a chunky pixel cricket ball: body, light, shade, a raised seam that turns with ang"""
    s = s or max(6, r // 16); d = ImageDraw.Draw(g); n = int(r // s) + 1; ca, sa = math.cos(ang), math.sin(ang)
    for i in range(-n, n + 1):
        for j in range(-n, n + 1):
            x, y = i * s, j * s; q = x * x + y * y
            if q > r * r: continue
            z = math.sqrt(max(0, r * r - q)); u = (x * ca + y * sa); w = (-x * sa + y * ca); L = (-x * .5 - y * .62 + z * .6) / r
            c = cols[0] if L > .12 else cols[1]
            if L > .86: c = cols[2]
            if L <= .12 and L > .0 and (i + j) % 2: c = cols[0]
            if q > (r - s * 1.3) ** 2: c = tuple(int(v * .62) for v in cols[1])
            a = abs(u + .10 * r)
            if a < s * 3.2:
                if a < s * .7: c = tuple(int(v * .7) for v in cols[1])
                elif a > s * 1.4 and int((w + 4 * r) // s) % 2 == 0: c = thread
            d.rectangle([cx + x, cy + y, cx + x + s - 1, cy + y + s - 1], fill=c)
def nobody():
    V = Vid(); W = [Image.open(f).convert("RGB") for f in sorted(glob.glob("/tmp/rig/wear/*.png"))]; n = 84
    Z = [w.crop((270, 330, 810, 1290)).resize((C.W, C.H), Image.NEAREST) for w in W]
    def wear(k):
        j = min(len(Z) - 1, max(0, int((k - 12) / 62 * len(Z)))); g = Z[j].copy().convert("RGBA"); day = min(5, 1 + j * 5 // len(Z))
        s = C.sign(f"DAY {day}", 110); g.alpha_composite(s, (int(W2 - s.width / 2), 210)); return g.convert("RGB")
    V.add(n, wear); V.text(0, n, [("NOBODY ASKED FOR THIS", 62, K), ("MY PITCH CRACKS OVER 5 DAYS", 48, B)])
    dev(V, 44, [1], [("\"SO REALISTIC\"", 68, K)])
    a, r = V.ball("nb-turn-b1", 34, 34); V.text(a, a + 40, [("DAY 5, MY TURN TO BAT", 56, K)])
    a, r = V.ball("nb-block-b1", 12, 12, 16); V.text(a, a + 26, [("OKAY, JUST BLOCK IT", 58, B)])
    a, r = V.ball("nb-edge-b1", 20, 44, 14)
    t = dev(V, 40, [4], [("OUT FOR A DUCK", 58, R), ("\"WHO MADE THIS PITCH?!\"", 56, K)])
    t = dev(V, 50, [3], [("\"OH. ME.\"", 84, K)]); return V, "2026-12-30-nobody-asked"
def asked():
    V = Vid(); fan = lambda p, h=0: [("fan", p, W2, 2.2, 10, h)]
    V.cut(60, fan([0]), park); V.text(0, 60, [("A PLAYER EMAILED ME", 60, K), ("CAN WE PICK WHO BOWLS?", 54, B)])
    t = V.game(raw("pick0", 4, 52)); V.text(t, t + 48, [("BEFORE", 56, R), ("THE GAME JUST DID IT", 54, K)])
    dev(V, 44, [0], [("\"FAIR POINT\"", 70, K)])
    t = V.game(raw("pick", 14, 98)); V.sfx.append((t + 34, "swing", .15))
    n = len(E.meta("ya-wicket-b1")); m = [x[0] for x in E.meta("ya-wicket-b1")]; r = m.index("result")
    t = V.game(raw("ya-wicket-b1", max(0, r - 34), min(n, r + 40))); V.sfx += [(t + min(34, r), "stumps", .35), (t + min(34, r) + 6, "cheer", .3)]
    t = V.cut(44, fan([3]), park); V.text(t, t + 44, [("AND FIELDING?", 60, K), ("SHOULD THAT MATTER TOO?", 52, B)])
    t = V.game(raw("fldpage", 0, 36) + [("fldpage", 35)] * 14); V.text(t, t + 50, [("NOW EVERY PLAYER HAS", 52, K), ("A FIELDING RATING", 58, G)], 1385)
    m = [x[0] for x in E.meta("ya-catch-b1")]; n = len(m); r = m.index("result"); a = max(next(i for i, x in enumerate(m) if x not in ("aim", "runup")) - 14, r - 130)
    fr = raw("ya-catch-b1", a, r, 2) + raw("ya-catch-b1", r, min(n, r + 34)); t = V.game(fr); V.sfx += [(t + len(range(a, r, 2)), "cheer", .3)]
    t = V.cut(70, [("dev", [5, 2], 330, 2.0, 12), ("fan", [2, 1], 750, 2.0, 12)], park, cheer=True); V.text(t, t + 70, [("WHAT SHOULD I ADD NEXT?", 60, K)]); return V, "2026-12-31-you-asked"
def two(k, top, bot):
    """then and now, one above the other"""
    a = E.fr(*top).convert("RGB").crop((0, 330, 1080, 1286)); b = E.fr(*bot).convert("RGB").crop((0, 330, 1080, 1286)); g = Image.new("RGB", (C.W, C.H), E.INK[:3]); g.paste(a, (0, 0)); g.paste(b, (0, 964)); return g
def batball():
    V = Vid(); t = V.game(raw("old-nets", 56, 128)); V.text(0, 72, [("IT STARTED AS JUST", 54, B), ("A BAT AND A BALL", 66, K)]); V.sfx.append((48, "bat", .28))
    t = V.game(raw("old-home", 0, 34)); V.text(t, t + 34 + 60, [("THEN A CAREER MODE", 58, K), ("SO I COULD PLAY IT", 52, B)])
    V.game(raw("old-career", 506, 566)); V.sfx.append((t + 34 + 28, "bat", .28))
    t = V.cut(50, [("fan", [2, 1], 220, 1.7, 9, 40), ("dev", [5, 2], W2, 2.0, 11), ("fan3", [0, 1], 860, 1.7, 9, 40)], park, cheer=True); V.text(t, t + 50, [("THEN I SHARED IT", 62, K)])
    t = V.game(raw("st-1", 150, 212)); V.text(t, t + 62, [("SO I ADDED STORIES", 60, K)], 330)
    m = [x[0] for x in E.meta("tr-bowled-b1")]; r = m.index("result"); t = V.game(raw("tr-bowled-b1", max(0, r - 26), r + 26)); V.text(t, V.N, [("BOWLING", 66, K)], 1390); V.sfx.append((t + 26, "stumps", .35))
    m = [x[0] for x in E.meta("tr-runout-b1")]; r = m.index("result"); t = V.game(raw("tr-runout-b1", r - 60, r, 2) + raw("tr-runout-b1", r, r + 26)); V.text(t, V.N, [("FIELDING", 66, K)], 1400); V.sfx.append((t + 30, "cheer", .3))
    t = V.game([("cup-bracket", i) for i in range(0, 44)]); V.text(t, t + 44, [("EVEN A WORLD CUP", 62, K)], 1400)
    # then and now: the same thing, four weeks apart
    m = [x[0] for x in E.meta("tr-final-b1")]; b0 = m.index("ball"); n = 84; top = raw("old-nets", 60, 60 + n); bot = [("tr-final-b1", min(b0 - 26 + k, m.index("field") - 1 if "field" in m else 10 ** 6)) for k in range(n)]
    def fn(k):
        g = two(k, top[k], bot[k]).convert("RGBA")
        for s, y in ((C.sign("30 NOVEMBER", 64), 96), (C.sign("NOW", 64), 1700)): g.alpha_composite(s, (int(W2 - s.width / 2), y))
        return g.convert("RGB")
    t = V.add(n, fn); V.text(t, t + n, [("ABOUT A MONTH APART", 66, K)], 960); return V, "2027-01-02-bat-and-ball"
def shop():
    if "shop" not in C._bg:
        g = Image.new("RGBA", (C.W, C.H), (120, 86, 58, 255)); d = ImageDraw.Draw(g)
        for y in range(0, 1200, 84): d.rectangle([0, y, C.W, y + 6], fill=(98, 68, 44))
        for i, y in enumerate(range(0, 1200, 84)):
            for x in range((i % 2) * 130, C.W, 260): d.rectangle([x, y, x + 6, y + 84], fill=(98, 68, 44))
        d.rectangle([0, 1200, C.W, C.H], fill=(84, 58, 40)); d.rectangle([90, 270, 380, 560], fill=(70, 46, 30)); d.rectangle([108, 288, 362, 542], fill=(170, 206, 226))
        d.rectangle([228, 288, 242, 542], fill=(70, 46, 30)); d.rectangle([108, 408, 362, 422], fill=(70, 46, 30))
        d.rectangle([600, 420, 1010, 440], fill=(70, 46, 30))
        for i in range(5): ball(g, 640 + i * 82, 384, 34, RD, .5 + i, 5)
        C._bg["shop"] = g
    return C._bg["shop"].copy()
def vat(g, k):
    d = ImageDraw.Draw(g); d.rectangle([560, 980, 980, 1290], fill=(104, 70, 42)); d.rectangle([540, 960, 1000, 1000], fill=(140, 98, 60))
    for x in range(580, 980, 66): d.rectangle([x, 1000, x + 5, 1290], fill=(80, 52, 32))
    d.rectangle([560, 1080, 980, 1096], fill=(60, 60, 66)); d.rectangle([570, 944, 970, 966], fill=(176, 24, 34))
    for i in range(6): x = 590 + (i * 67 + k * 3) % 360; d.rectangle([x, 938 - (k // 5 + i) % 3 * 7, x + 22, 948], fill=(214, 50, 52))
    a = (k % 44) / 44; y = 930 - math.sin(a * math.pi) * 330; c = RD if a > .5 else ((206, 164, 116), (150, 110, 70), (232, 200, 160)); ball(g, 770, y, 62, c, a * 5, 6)
def night():
    if "night" not in C._bg:
        g = Image.new("RGBA", (C.W, C.H), (12, 14, 34, 255)); d = ImageDraw.Draw(g); r = random.Random(4)
        for y in range(860, 1130, 30):
            for x in range(0, C.W, 26):
                if r.random() < .8: d.rectangle([x, y, x + 14, y + 16], fill=r.choice([(60, 50, 72), (40, 56, 90), (84, 66, 50), (50, 50, 66)]))
        d.rectangle([0, 1130, C.W, C.H], fill=(34, 78, 48))
        for y in range(1130, C.H, 90): d.rectangle([0, y, C.W, y + 44], fill=(38, 86, 52))
        for x in (110, 850):
            d.rectangle([x + 52, 420, x + 68, 1130], fill=(80, 84, 104)); d.rectangle([x, 280, x + 120, 430], fill=(60, 64, 84))
            for a in range(3):
                for b in range(3): d.rectangle([x + 10 + a * 36, 290 + b * 46, x + 36 + a * 36, 324 + b * 46], fill=(255, 250, 214))
        C._bg["night"] = g
    return C._bg["night"].copy()
def why():
    V = Vid(); n = 62
    def big(k): g = field(); g.paste(g.crop((0, 700, 330, 1200)), (695, 700)); ball(g, W2, 760, 330, RD, k * .035, 20); return g.convert("RGB")
    V.add(n, big); V.text(0, n, [("WHY IS A CRICKET BALL", 60, K), ("RED?", 90, R)])
    t = V.cut(88, [("maker", [0, 1], 300, 2.1, 22)], shop, front=vat); V.text(t, t + 88, [("ENGLAND, THE 1700S", 54, B), ("BALL MAKERS LIKED RED DYE", 54, K)])
    def row(k):
        g = shop(); g = Image.blend(g.convert("RGB"), Image.new("RGB", g.size, (30, 20, 16)), .35).convert("RGBA")
        for i in range(5): ball(g, (i * 270 + k * 11) % 1350 - 135, 820, 112, RD, k * .1 + i, 9)
        return g.convert("RGB")
    t = V.add(58, row); V.text(t, t + 58, [("AND IT JUST STUCK", 62, K), ("FOR 200 YEARS", 58, R)])
    def dark(k):
        g = night(); x = 80 + k * 17; y = 900 - math.sin(min(1, k / 54) * math.pi) * 330; f = max(0, 1 - k / 34); c = tuple(tuple(int(v * f + b * (1 - f)) for v, b in zip(q, (20, 18, 38))) for q in RD); ball(g, x, y, 84, c, k * .2, 7, tuple(int(v * f + 22 * (1 - f)) for v in (244, 226, 200))); return g.convert("RGB")
    t = V.add(56, dark); V.text(t, t + 56, [("THEN CAME NIGHT CRICKET", 56, K), ("WHERE DID IT GO?", 56, R)])
    def wh(k): g = night(); ball(g, 80 + k * 17, 900 - math.sin(min(1, k / 54) * math.pi) * 330, 100, WH, k * .2, 7, (60, 110, 70)); return g.convert("RGB")
    t = V.add(54, wh); V.text(t, t + 54, [("1977", 60, B), ("SO THEY MADE IT WHITE", 58, K)]); V.sfx.append((t + 6, "swing", .2))
    def pk(k): g = night(); ball(g, W2, 740, 230, PK, k * .06, 14, (30, 26, 40)); return g.convert("RGB")
    t = V.add(66, pk); V.text(t, t + 66, [("BUT TEST CLOTHES ARE WHITE", 54, K), ("SO NIGHT TESTS GOT PINK", 56, R)])
    a, r = V.ball("nb-four-b1", 26, 26, 26); V.text(a, a + 30, [("DAY TESTS? STILL RED", 60, K)])
    V.close([("ALL BECAUSE OF SOME DYE", 60, R)], 56); return V, "2027-01-03-why-red"
if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if x != "s"]; sys.argv = [sys.argv[0]] + (["s"] if "s" in sys.argv else [])
    for n in a: V, name = globals()[n](); go(V, name)
