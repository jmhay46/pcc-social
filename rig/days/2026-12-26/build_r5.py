# 26 Dec 2026 rain video 5: "The real cricket stopped. Ours didn't." The game's own rain at the Test (scene bd26-rain,
# 35/0 after the four, bowler waiting in the rain), a soft fade to the same match, same score, in the sun (scene bd26-sun6,
# weather clear), and the next ball goes for six. End card: website and App Store.
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig"); sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-26")
import comp as C
from comp import E, short
W2 = E.W / 2; V = C.Video(minw=600); sfx = []
rain = E.seq("bd26-rain-b1", 280, 356)                     # 35/0, 6.3 overs: rain falling, the bowler walks back
t1 = V.game(rain)
V.text(0, len(rain), [("RAIN AT THE MCG", 62, "ink"), ("PLAY STOPS", 58, "blue")])
c = "bd26-sun6-b1"; p = [x[0] for x in E.meta(c)]; r, b, f, e = p.index("runup"), p.index("ball"), p.index("field"), p.index("result")
pre = min(49, b - r); fr = E.seq(c, b - pre, f); nb = len(fr); fr += short._ramp(c, f, e, 30); res = len(fr); fr += E.seq(c, e, e + 50)
t2 = V.game(fr)
V.text(t2, t2 + nb, [("IN HERE", 62, "ink"), ("IT NEVER RAINS", 58, "green")])
sfx += [(t2 + nb - 1, "bat", 0.25), (t2 + res + 4, "six", 0.3)]
LAST = fr[-1]
V.add(80, lambda k: C.card(E.fr(*LAST), k, head="NO RAIN DELAYS"))
if __name__ == "__main__":
    print(V.N, V.N / 30)
    print(V.render("2026-12-26-r5-flip", sfx=sfx, seed=261248, sheet=len(sys.argv) > 1))
