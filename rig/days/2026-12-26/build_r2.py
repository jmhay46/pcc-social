# 26 Dec 2026 rain video 2: "The covers come on. The phones come out." (Michael picked rain-delay ideas 1, 2 and 5;
# reference the website and the iOS App Store). The game's drawChar crowd (crowd_chars.py) in the rain; one by one they
# get the game out on a phone (the phone screen shows real gameplay frames); play resumes and nobody notices. End card.
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig"); sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-26")
import comp as C
from comp import E
from PIL import Image
W2 = E.W / 2; V = C.Video(minw=620); sfx = []
SIX = E.seq("bd26-crowd-b3", 20, 84)                          # a real six, sunny, for the phone screens
def ph_small(k, w=96):
    return C.phone(E.fr(*SIX[k % len(SIX)]), w=w, bezel=8)
SKIN = {"bay13": (238, 165, 138)}
def hands(g, px_, py_, p, col, sc):
    """two pixel hands gripping the phone's sides (the arms-down pose ends at the hips)"""
    from PIL import ImageDraw
    d = ImageDraw.Draw(g); u = int(3 * sc); y = py_ + p.height // 2
    for x0 in (px_ - 2 * u, px_ + p.width - 12 - u):
        d.rectangle([x0, y - 2 * u, x0 + 3 * u, y + 2 * u], fill=col); d.rectangle([x0, y - 2 * u, x0 + 3 * u, y - 2 * u + 2], fill=tuple(int(c * 0.85) for c in col))
def guy(cid, j, k, x=W2, sc=2.2, wet=True, phone=False, feet=1265):
    g = C.stand(); C.put(g, C.spr(cid, j, k, sc), x, feet, sc)
    if phone:
        p = ph_small(k); px_, py_ = int(x - p.width / 2), int(feet - 505 * sc + 360 * sc - p.height / 2)
        g.alpha_composite(p, (px_, py_)); hands(g, px_, py_, p, SKIN.get(cid, (226, 172, 130)), sc)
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
V.text(e, e + 40, [("RAIN STOPS", 62, "ink"), ("PLAY RESUMES", 58, "green")], 1395)
def all3(k):
    g = C.stand()
    for cid, j, x in (("dad", 2, 230), ("bay13", 2, 540), ("kiwi", 2, 850)):
        C.put(g, C.spr(cid, j, k, 1.5), x, 1265, 1.5)
        p = ph_small(k + x, w=72); px_, py_ = int(x - p.width / 2), int(1265 - 505 * 1.5 + 360 * 1.5 - p.height / 2)
        g.alpha_composite(p, (px_, py_)); hands(g, px_, py_, p, SKIN.get(cid, (226, 172, 130)), 1.5)
    return g.convert("RGB")
f = seg(54, all3)
V.bubble(f + 4, f + 54, "...ONE MORE OVER", 540, 420)
V.text(f, f + 54, [("NOBODY", 62, "ink"), ("NOTICES", 62, "red")], 1395)
LAST = None
def endc(k):
    global LAST
    LAST = LAST or all3(0)
    return C.card(LAST, k)
V.add(96, endc)
sfx += [(0, "groan", 0.18), (b + 6, "six", 0.25), (e + 4, "cheer", 0.25)]
if __name__ == "__main__":
    print(V.N, V.N / 30)
    print(V.render("2026-12-26-r2-phones", sfx=sfx, seed=261242, sheet=len(sys.argv) > 1))
