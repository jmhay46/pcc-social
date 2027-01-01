# python3 sims.py [s] <day5|chase>: the rest of a real Test, simmed by the game's own odds (sim.js), key balls refilmed at the sim's scores
import os, sys, json, math; sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-29-mcg")
_a = [x for x in sys.argv[1:] if x != "s"]; _s = "s" in sys.argv
from lib import *
import importlib.util
_m = importlib.util.spec_from_file_location("mcgb", "/home/claude/pcc-social/rig/days/2026-12-29-mcg/builds.py"); M9 = importlib.util.module_from_spec(_m); _m.loader.exec_module(M9)
den, sums, NAVY, RED, GRN, K, B, R = M9.den, M9.sums, M9.NAVY, M9.RED, M9.GRN, M9.K, M9.B, M9.R
him = lambda ps, sw=12, hop=0: [("sums", ps, 235, 1.95, sw, hop)]
def catch(V, c, lines, crop=(262, 418, 532, 898)):
    """a slip catch filmed from the bowler's end at 60 frames a second: real speed to the edge, then half speed"""
    m = [x[0] for x in E.meta(c)]; a = m.index("after"); r = m.index("result"); fr = [(c, i) for i in range(a - 44, a, 2)] + [(c, i) for i in range(a, min(r + 34, len(m) - 1))]
    t = V.game(fr, over=lambda g, k: g.crop(crop).resize((C.W, C.H), Image.NEAREST)); V.sfx += [(t + 20, "bat", .3), (t + 24 + (r - a), "cheer", .3)]; V.text(t, V.N, lines); V.last = lambda: E.fr(*fr[-1]).convert("RGB").crop(crop).resize((C.W, C.H), Image.NEAREST)
def six(V, c, lines, hold=30):
    a = V.N; V.ball(c, 14, hold, flight=26); V.text(a, V.N, lines)
def day5():
    V = Vid(); S = json.load(open("/home/claude/pcc-social/rig/days/2026-12-29-six/day5-out.json")); n = S["C"]
    V.cut(66, him([0, 4], 14), den, front=sums([("AUS LEAD BY 87", 76, RED, 290), ("6 WICKETS LEFT", 76, NAVY, 410), ("SIM DAY 5", 90, NAVY, 540), ("x 100", 130, GRN, 680)], 14, 1)); V.text(0, 66, [("WE SIMMED DAY 5", 66, K), ("100 TIMES IN OUR CRICKET GAME", 46, B)])
    six(V, "d5-six-b1", [("THE MOST TYPICAL ONE:", 50, B), ("SMITH MAKES 158", 66, K)])
    catch(V, "d5-inglis-b1", [("THEN AUS LOSE", 56, K), ("6 WICKETS FOR 24", 66, R)], (215, 446, 635, 1192))
    catch(V, "d5-latham-b1", [("NZ NEED 251", 56, B), ("THEY'RE 2 DOWN FOR 3", 60, R)], (470, 446, 890, 1192))
    m = [x[0] for x in E.meta("d5-block-b1")]; b = m.index("ball"); e = next(i for i in range(b, len(m)) if m[i] != "ball"); fr = E.seq("d5-block-b1", b - 22, e + 7); a = V.game(fr); V.sfx.append((a + len(fr) - 9, "bat", .3)); V.text(a, V.N, [("SO THEY BLOCK IT OUT", 58, K)])
    t = V.cut(118, him([1, 4], 24), den, front=sums([("100 SIMS", 90, NAVY, 280), (f"DRAW {n['draw']}", 110, GRN, 410), (f"NZ WIN {n['bowl']}", 96, NAVY, 560), (f"AUS WIN {n['bat']}", 96, RED, 700)], 0, 1)); V.sfx.append((t + 6, "applause", .22))
    V.text(t, t + 118, [("OUR SIM SAYS DRAW", 60, K), ("WHAT DO YOU SAY?", 60, R)]); return V, "2026-12-30-day5-sim"
if __name__ == "__main__":
    sys.argv = [sys.argv[0]] + (["s"] if _s else [])
    for n in _a: V, name = globals()[n](); go(V, name)
