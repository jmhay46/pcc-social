# 26 Dec 2026 rain video 5 (v2, Michael: "at least in our game we can skip the rain"). Real footage of the game's own
# rain break (rec_skip.py): drizzle in a Test at 31/0, the game's "Rain stops play" screen, its button "Wait for the
# rain to clear" tapped, "Play resumes", "Back out", and the bowler running in again. Tap rings mark the two taps.
# End card: website and App Store.
import sys, json; sys.path.insert(0, "/home/claude/pcc-social/rig"); sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-26")
import comp as C
from comp import E, short
from PIL import Image, ImageDraw, ImageStat
P = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] != "s" else "skip4"
W2 = E.W / 2; V = C.Video(minw=600); sfx = []
def phases(c):
    p = [x[0] for x in E.meta(c)]; return p
# 1. drizzle in the game: the bowler runs in and the ball is played (batting view only)
p1 = phases(f"{P}-b1"); b, f = p1.index("ball"), p1.index("field")
fr1 = E.seq(f"{P}-b1", max(p1.index("runup"), b - 40), f)
V.game(fr1); V.text(0, len(fr1), [("IT RAINS IN OUR", 58, "ink"), ("GAME TOO", 62, "blue")])
# 2. the game's rain break screens (found by their cream header band)
rain = f"/tmp/rig/clips/{P}-rain/"; n = len(E.meta(f"{P}-rain"))
card = [i for i in range(n) if ImageStat.Stat(Image.open(f"{rain}f{i:04d}.jpg").convert("L").crop((0, 40, 1080, 70))).mean[0] > 180]
c0, c1 = card[0], card[-1]
# the tap: the frame where the title changes from RAIN STOPS PLAY to PLAY RESUMES (the header text region changes)
def title(i): return Image.open(f"{rain}f{i:04d}.jpg").convert("L").crop((0, 90, 600, 160))
tap1 = next(i for i in range(c0 + 2, c1) if sum(abs(a - b_) for a, b_ in zip(title(i).getdata(), title(c0 + 1).getdata())) > 200000)
fr2 = [(f"{P}-rain", i) for i in range(c0, min(c1 + 1, n))]
def ring(g, k, at, y=1830):
    d = ImageDraw.Draw(g); t = k - at
    if 0 <= t < 14:
        r = 30 + t * 9; w = max(3, 12 - t // 2)
        d.ellipse([W2 - r, y - r, W2 + r, y + r], outline=(255, 255, 255), width=w)
        if t < 6: d.ellipse([W2 - 22, y - 22, W2 + 22, y + 22], fill=(255, 255, 255))
    return g
TAP1 = tap1 - c0; TAP2 = len(fr2) - 2
t2 = V.game(fr2, lambda g, k: ring(ring(g, k, TAP1 - 3), k, TAP2 - 3))
V.text(t2, t2 + TAP1, [("BUT HERE", 62, "ink"), ("YOU CAN SKIP IT", 58, "green")], 1180)
V.text(t2 + TAP1, t2 + len(fr2), [("NO THREE-HOUR WAIT", 54, "ink"), ("ONE TAP", 62, "green")], 1180)
sfx += [(t2 + TAP1 - 3, "bat", 0.15), (t2 + TAP2 - 3, "bat", 0.15)]
# 3. back out there: the bowler runs in again
p3 = phases(f"{P}-b2"); b3, f3 = p3.index("ball"), p3.index("field")
fr3 = E.seq(f"{P}-b2", p3.index("runup"), f3)
t3 = V.game(fr3); V.text(t3, t3 + len(fr3), [("AND WE'RE", 62, "ink"), ("BACK ON", 62, "green")])
LAST = fr3[-1]
V.add(96, lambda k: C.card(E.fr(*LAST), k, head="SKIP THE RAIN"))
if __name__ == "__main__":
    print(V.N, V.N / 30, "card", c0, c1, "tap", tap1)
    print(V.render("2026-12-26-r5-skip", sfx=sfx, seed=261252, sheet="s" in sys.argv[1:]))
