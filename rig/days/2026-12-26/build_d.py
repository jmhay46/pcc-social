# 26 Dec 2026 D: "Rain at the MCG" (Michael asked mid-morning: the rain delay, showing the game's rain, make it funny).
# One real ball in the game's own rain (scenes/bd26-rain.json: drizzle set in the scene, the batter cuts four), then
# crowd cutaways in the rain drawn with the game's drawChar (crowd_chars.py).
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig"); sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-26")
import comp as C
from comp import E, short
W2 = E.W / 2; V = C.Video(); sfx = []
c = "bd26-rain-b1"; p = [x[0] for x in E.meta(c)]; b = p.index("ball"); f = p.index("field"); e = p.index("result")
fr = E.seq(c, b - 32, f); nb = len(fr); fr += short._ramp(c, f, e, 30); fr += E.seq(c, e, e + 22)
def over(g, k):
    if k < nb:
        o = C.box([("BOXING DAY AT THE MCG", 56, "ink"), ("AND HERE COMES THE RAIN", 50, "blue")]); E.paste(g, o, W2, 1400)
    return g
t = V.game(fr, over); sfx.append((t + nb - 1, "bat", 0.25)); sfx.append((t + nb + 30 + 4, "cheer", 0.25))
def crowd(cid, j, lines, say, n, sc=2.2, swap=99, poses=None):
    def fn(k):
        g = C.stand(); jj = (poses[(k // 10) % len(poses)] if poses else j)
        C.put(g, C.spr(cid, jj, k, sc), W2, 1265, sc); C.wet(g, k)
        if k >= 3: E.paste(g, C.bubble(say), W2, 250, decor=True)
        o = C.box(lines, chars=len(lines[0][0]) + 2 * k); E.paste(g, o, W2, 1395)
        return g.convert("RGB")
    return V.add(n, fn)
crowd("dad", 1, [("RAIN STOPS PLAY", 62, "ink"), ("THE DAD", 56, "blue")], "I SAID BRING A BROLLY", 56)
crowd("bay13", 0, [("RAIN STOPS PLAY", 62, "ink"), ("BAY 13", 56, "blue")], "WE'RE NOT LEAVING!", 50, poses=[0, 1])
crowd("kiwi", 0, [("RAIN STOPS PLAY", 62, "ink"), ("THE KIWI FAN", 56, "blue")], "FEELS LIKE HOME, THIS", 76)
if __name__ == "__main__":
    print(V.N, V.N / 30)
    print(V.render("2026-12-26-d-rain", sfx=sfx, seed=261208, sheet=len(sys.argv) > 1))
