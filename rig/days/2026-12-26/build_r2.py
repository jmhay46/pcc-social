# 26 Dec 2026 rain video 2: "The covers come on. The phones come out." (Michael picked rain-delay ideas 1, 2 and 5;
# reference the website and the iOS App Store). The game's drawChar crowd (crowd_chars.py) in the rain; one by one they
# get the game out on a phone (the phone screen shows real gameplay frames); play resumes and the phones go away. End card.
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig"); sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-26")
import comp as C
from comp import E
from PIL import Image
W2 = E.W / 2; V = C.Video(minw=620); sfx = []
SIX = E.seq("bd26-crowd-b3", 20, 84)                          # a real six, sunny, for the phone screens
def ph_small(k, w=96):
    return C.phone(E.fr(*SIX[k % len(SIX)]), w=w, bezel=8)
SKIN = {"bay13": (238, 165, 138)}
HAND = (140, 210)                                             # the raised hand of the 'wave' pose, in sprite canvas pixels
def held(g, cid, k, x, sc, feet, w):
    """the phone in the raised hand, screen to camera, beside the head; a hand block over its lower edge"""
    from PIL import ImageDraw
    hx = x - 210 * sc + HAND[0] * sc; hy = feet - 505 * sc + HAND[1] * sc
    p = ph_small(k, w=w); g.alpha_composite(p, (int(hx - p.width / 2), int(hy - p.height * 0.72)))
    col = SKIN.get(cid, (226, 172, 130)); u = int(4 * sc); d = ImageDraw.Draw(g)
    d.rectangle([hx - 3 * u, hy - 2 * u, hx + 3 * u, hy + 2 * u], fill=col)
    d.rectangle([hx - 3 * u, hy + 2 * u - 3, hx + 3 * u, hy + 2 * u], fill=tuple(int(c * 0.82) for c in col))
def guy(cid, j, k, x=W2, sc=2.2, wet=True, phone=False, feet=1265):
    g = C.stand(); C.put(g, C.spr(cid, 3 if phone else j, k, sc), x, feet, sc)
    if phone: held(g, cid, k, x, sc, feet, 120)
    if wet: C.wet(g, k)
    return g.convert("RGB")
def seg(n, fn, say=None, lines=None, bx=W2, by=250):
    t = V.add(n, fn)
    if say: V.bubble(t + 3, t + n - 2, say, bx, by)
    return t
a = seg(40, lambda k: guy("dad", 0, k), "THIS RAIN!!")
b = seg(40, lambda k: guy("dad", 2, k, phone=True), "SIX! GET IN!")
V.text(0, b, [("RAIN DELAY AT THE MCG", 54, "ink"), ("HOUR TWO", 58, "blue")], 1395)
c = seg(40, lambda k: guy("bay13", 2, k, phone=True), "ONE MORE OVER...")
d = seg(42, lambda k: guy("kiwi", 2, k, phone=True), "SWEET AS. 6 OFF 1.")
V.text(b, d + 42, [("THE COVERS COME ON", 54, "ink"), ("THE PHONES COME OUT", 54, "blue")], 1395)
e = seg(40, lambda k: guy("ump", 2, k, wet=False), "PLAY!!")
V.text(e, e + 40, [("THE RAIN STOPS", 58, "ink"), ("PLAY RESUMES", 58, "green")], 1395)
def cheer(k):
    g = C.stand()
    for cid, j, x in (("dad", 3, 250), ("bay13", 0, 540), ("kiwi", 1, 830)):
        C.put(g, C.spr(cid, j, k, 1.6), x, 1265, 1.6)
    return g.convert("RGB")
f = seg(56, cheer)
V.bubble(f + 4, f + 56, "WE'RE BACK!!", 540, 420)
V.text(f, f + 56, [("PHONES AWAY", 62, "ink"), ("TILL THE NEXT DELAY", 54, "green")], 1395)
LAST = None
def endc(k):
    global LAST
    LAST = LAST or cheer(0)
    return C.card(LAST, k, head="NEXT DELAY?")
V.add(96, endc)
sfx += [(0, "groan", 0.18), (b + 6, "six", 0.25), (e + 4, "cheer", 0.25), (f + 4, "cheer", 0.3)]
if __name__ == "__main__":
    print(V.N, V.N / 30)
    print(V.render("2026-12-26-r2-phones", sfx=sfx, seed=261242, sheet=len(sys.argv) > 1))
