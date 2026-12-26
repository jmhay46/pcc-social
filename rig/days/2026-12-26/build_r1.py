# 26 Dec 2026 rain video 1 (v2, Michael: the game's rain looked like it went up, and the top froze: the top is now our own
# drawing of the ground with the covers on, raining down, animated the whole way): "Rain at the MCG. Meanwhile, on my phone..." (split screen). Top: the game's own rain at the
# Test (scene bd26-rain, drizzle set in the scene). Bottom: a phone showing the same game in the sun, real sixes
# (scene bd26-crowd ball 3; bd26-sun6 if found). One box on the seam. End card: website and App Store.
import sys, os; sys.path.insert(0, "/home/claude/pcc-social/rig"); sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-26")
import comp as C
from comp import E, short
from PIL import Image
W2 = E.W / 2; V = C.Video(minw=640); sfx = []
# the game's own rain in the batting view: the bowler waits and runs in, then the next ball (the ball in between is cut,
# a cut between deliveries; frames read straight from the clip folder)
RAIN = [f"/tmp/rig/clips/bd26-rain-b1/f{i:04d}.jpg" for i in list(range(2, 96)) + list(range(280, 375))]
def ph(c):
    p = [x[0] for x in E.meta(c)]; return p.index("ball"), (p.index("field") if "field" in p else None), p.index("result")
def six_frames(c, pre=30, hold=40):
    b, f, e = ph(c); fr = E.seq(c, b - pre, f or e); n0 = len(fr)
    if f: fr += short._ramp(c, f, e, 30)
    return fr + E.seq(c, e, e + hold), len(fr), n0
SIXES = [six_frames("bd26-crowd-b1", 26, 14), six_frames("bd26-crowd-b2", 22, 10), six_frames("bd26-crowd-b3")]

def split(k, fr):
    g = Image.new("RGB", (E.W, E.H), (20, 18, 28))
    top = C.covers(k).convert("RGB").crop((0, 300, 1080, 1260)); g.paste(top, (0, 0))
    p = C.phone(E.fr(*fr), w=450, bezel=14); g.paste(p, (int(W2 - p.width / 2), 1010), p)
    return g
t = 0
for fr, res, nb in SIXES:
    t0 = V.add(len(fr), lambda k, fr=fr, t0=V.N: split(t0 + k, fr[k]))
    sfx += [(t0 + nb - 1, "bat", 0.22)]
sfx.append((V.N - 40, "six", 0.28))
V.text(0, V.N, [("COVERS ON AT THE MCG", 54, "ink"), ("SUNSHINE ON MY PHONE", 54, "blue")], 960)
LAST = [None]
def endc(k):
    if LAST[0] is None: LAST[0] = split(0, SIXES[-1][0][-1])
    return C.card(LAST[0], k, head="NO RAIN IN HERE")
V.add(96, endc)
if __name__ == "__main__":
    print(V.N, V.N / 30, len(SIXES))
    print(V.render("2026-12-26-r1-split", sfx=sfx, seed=261247, sheet=len(sys.argv) > 1))
