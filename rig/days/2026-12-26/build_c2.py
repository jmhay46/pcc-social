# 26 Dec 2026 C v2: "Every Boxing Day crowd" (Michael: use the cutscene engine for the crowd, more comical: Bay 13,
# a New Zealand fan...). Crowd cutaways drawn with the game's drawChar (crowd_chars.py) between three real consecutive
# balls (scenes/bd26-crowd.json: left alone, forward defence, six over point). Cover image + end card (Michael asked).
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig"); sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-26")
import comp as C
from comp import E, short
from PIL import Image, ImageFilter
S = "bd26-crowd"
V = C.Video(minw=620); sfx = []
LBL_Y = 1395
def crowd(cid, poses, lines, say, n, sc=2.2, extra=None, swap=10, bx=0.5):
    """a crowd cutaway; its speech bubble goes on the overlay track (drawn after the blends). Returns (start, end)."""
    def fn(k):
        g = C.stand(); j = poses[(k // swap) % len(poses)]
        C.put(g, C.spr(cid, j, k, sc), W2, 1265, sc)
        if extra: extra(g, k)
        return g.convert("RGB")
    t = V.add(n, fn)
    if say: V.bubble(t + 3, t + n - 2, say, W2, 250)
    return t, t + n
W2 = E.W / 2
def ph(c):
    p = [x[0] for x in E.meta(c)]; return p.index("runup"), p.index("ball"), (p.index("field") if "field" in p else None), p.index("result")
def ball(c, pre, hold, flight=30):
    r, b, f, e = ph(c); fr = E.seq(c, b - pre, f if f else e)
    if f: fr += short._ramp(c, f, e, flight)
    t0 = V.game(fr + E.seq(c, e, e + hold)); res = t0 + len(fr)
    sfx.append((res - 1 if not f else t0 + len(E.seq(c, b - pre, f)) - 1, "bat", 0.25))
    for nm, dt, gn in short._sfx_for(c, e): sfx.append((res + dt, nm, gn))
    return res
b0, b1_ = crowd("bay13", [0, 1], None, "AUSSIE AUSSIE AUSSIE!", 48)
sfx.append((0, "cheer", 0.25))
V.text(0, b1_, [("EVERY BOXING DAY CROWD:", 50, "ink"), ("THE BAY 13 REGULAR", 58, "green")], LBL_Y)
d0, _ = crowd("dad", [0], None, "JUST HIT IT!", 40)
ball(f"{S}-b1", 26, 14)
_, d1 = crowd("dad", [1], None, "I'D HAVE HIT THAT!", 34)
V.text(d0, d1, [("THE DAD", 62, "ink"), ("WHO KNOWS BETTER", 56, "blue")], LBL_Y)      # one box across his ball: no retyping
k0, k1 = crowd("kiwi", [0], None, "LOVELY BOWLING, BOYS", 44)
V.text(k0, k1, [("THE KIWI", 62, "ink"), ("IN FULL BEIGE", 56, "blue")], LBL_Y)
ball(f"{S}-b2", 22, 8, 18)
SIGN = None
def kidsign(g, k):
    global SIGN
    SIGN = SIGN or C.sign("6!", 110)
    g.alpha_composite(SIGN, (int(W2) + 150, 700 + (k // 8 % 2) * 10))
c0, c1 = crowd("kid", [0], None, "HIT A SIX!", 42, sc=1.9, extra=kidsign)
V.text(c0, c1, [("THE KID", 62, "ink"), ("ONLY HERE FOR A SIX", 54, "blue")], LBL_Y)
ball(f"{S}-b3", 30, 22, 36)
e0, e1 = crowd("kid", [1], None, "HE HEARD ME!!", 44, sc=1.9, extra=kidsign, swap=99)
V.text(e0, e1, [("THE KID", 62, "ink"), ("GOT HIS SIX", 58, "green")], LBL_Y)
sfx.append((e0, "cheer", 0.3))
_bgc = []
def card(k):
    if not _bgc:
        g0 = C.stand().convert("RGB").filter(ImageFilter.GaussianBlur(8)); _bgc.append(Image.blend(g0, Image.new("RGB", g0.size, (12, 10, 18)), 0.45))
    g = _bgc[0].copy()
    c = E.cta_card("TAG YOUR CROWD", "WHICH ONE ARE YOU?", "pixelcricketclub.com", "FREE. NO DOWNLOAD. PHONE OR LAPTOP.", reveal=1 + k // 9, sub_px=50)
    E.paste(g, c, W2, 900, decor=True); return g
V.add(72, card)
if __name__ == "__main__":
    print(V.N, V.N / 30)
    print(V.render("2026-12-26-c-crowd", sfx=sfx, seed=261222, sheet=len(sys.argv) > 1))
