# 28 Dec 2026: "Five more minutes, Mum" (backyard, universal). Mum (the game's own drawChar, mum_chars.py) at our pixel back door
# (door.py), then three real consecutive balls in Road to Glory's Backyard (rec3.py, yard-mum12.json): six, four, bowled.
# The story's mission bar is painted over with the sky (Michael, 25 Dec: hide the mission tag). One dialog box, 8-frame blends.
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig"); sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-26")
import comp as C, door as D
from comp import E
from pcc_rig import short
from PIL import Image
V = C.Video(minw=560); sfx = []; CY = 1370
def nobar(g):
    g = g.convert("RGB"); col = g.crop((0, 0, 24, 128)).resize((1, 128)); g.paste(col.resize((C.W, 128)), (0, 0))
    c2 = g.crop((830, 128, 856, 172)).resize((1, 44)); g.paste(c2.resize((C.W - 830, 44)), (830, 128)); return g
def ball(clip, pre, hold):
    b, f, r, n, run = short._phases(clip)
    frames = [(clip, i) for i in range(b - pre, min(r + hold, n - 1))]
    t = V.game(frames, over=lambda g, k: nobar(g))
    call = (E.meta(clip)[min(r + 25, n - 1)][1] or "").upper()
    if "BOWLED" not in call: sfx.append((t + pre + (r - b) - 2, "bat", 0.3))
    for nm, dt, gn in short._sfx_for(clip, r): sfx.append((t + pre + (r - b) + dt, nm, gn))
    return t, frames
a = V.add(32, lambda k: D.mum(k, 1))
V.text(0, a + 32, [("MUM:", 52, "ink"), ("\"DINNER'S READY!\"", 64, "red")], CY)
t0, _ = ball("mum-yard-0", 12, 52)
V.text(t0, t0 + 92, [("\"LAST BALL, MUM!\"", 60, "red")], CY)
t1, _ = ball("mum-yard-1", 12, 42)
t2, fr2 = ball("mum-yard-2", 12, 44)
V.text(t1, t2, [("\"ONE MORE, MUM!\"", 60, "red")], CY)
V.text(t2, V.N, [("\"REAL LAST ONE, MUM!\"", 60, "red")], CY)
LAST = nobar(E.fr(*fr2[-1]))
DIM = Image.blend(LAST, Image.new("RGB", LAST.size, (10, 10, 16)), 0.5)
o = V.add(52, lambda k: DIM if k >= 6 else Image.blend(LAST, DIM, (k + 1) / 7))
V.text(o, o + 52, [("DINNER WAS", 64, "ink"), ("AN HOUR AGO", 64, "red")], CY)
SEED = None
if __name__ == "__main__":
    SEED = int(sys.argv[2]) if len(sys.argv) > 2 else None
    print(V.N, V.N / 30)
    print(V.render("2026-12-28-mum-last-ball", sfx=sfx, seed=SEED, sheet=sys.argv[1:2] == ["s"]))
