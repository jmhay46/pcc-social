# python3 builds.py [s] <name>: the six blended shorts of 28 Dec 2026 (s = contact sheet only)
import sys; from lib import *
R, K, B, G, M = "red", "ink", "blue", "green", "gold"
STUMPS = "STUMPS, NZ 346/7"
def me15():
    V = Vid(); t = V.cut(44, [("teen", [0, 1], W2, 2.2, 22)], park)
    V.text(0, 44, [("ME AT 15", 84, K), ("MUM DROVE 40 MINUTES TO WATCH", 44, B)])
    a, r = V.ball("bl-me15b-b1", 62, 40)
    b = V.cut(34, [("teen", [2], W2, 2.2, 99)], park); V.text(b, b + 34, [("OUT FIRST BALL", 66, K), ("40 MINUTES HOME", 50, R)])
    c, r1 = V.ball("bl-vs-first-b1", 30, 26); V.text(c, c + 30, [("SOORYAVANSHI AT 15", 56, K), ("FIRST BALL OF THE MATCH", 46, B)])
    d, r2 = V.ball("bl-vs-two-b1", 20, 30); V.text(d, d + 20, [("SECOND OVER", 60, K), ("STILL GOING", 50, B)])
    V.close([("HIM: 66 OFF 25", 64, K), ("ME: A SAUSAGE ROLL", 54, R)], 66); return V, "2026-12-29-me-at-15"
def rollthem():
    V = Vid(); who = lambda p: [("mate", p, W2, 2.3, 12)]
    V.cut(42, who([0]), cheer=True); V.text(0, 42, [("YOUR MATE, START OF PLAY", 50, B), ("\"WE'LL ROLL THEM BY LUNCH\"", 52, K)])
    V.ball("bl-roll1-b1", 10, 20, 20)
    t = V.cut(36, who([1])); V.text(t, t + 36, [("LUNCH, NZ 174/5", 50, B), ("\"OKAY, STRAIGHT AFTER LUNCH\"", 50, K)])
    V.ball("bl-roll2-b1", 10, 20, 20)
    t = V.cut(36, who([2])); V.text(t, t + 36, [("NEW BALL TAKEN", 50, B), ("\"THIS'LL FIX IT\"", 58, K)])
    V.ball("bl-roll3-b1", 10, 12, 20)
    t = V.cut(56, who([1])); V.text(t, t + 56, [("TEA, NZ 259/5", 52, B), ("\"DON'T WORRY, WE'LL BOWL", 50, K), ("THEM OUT BY STUMPS\"", 50, K)], 1385)
    V.ball("bl-roll4-b1", 10, 58, 18)
    t = V.cut(66, who([3])); V.text(t, t + 66, [(STUMPS, 60, B), ("\"WHO WANTS A PIE?\"", 60, K)]); return V, "2026-12-29-roll-them"
def leg():
    V = Vid()
    V.cut(48, [("capt", [0], W2, 2.2, 99)], field); V.text(0, 48, [("CAPTAIN:", 50, B), ("\"LEG GULLY, PLEASE\"", 62, K)])
    t = V.cut(42, [("team1", [0], 330, 1.8, 99), ("team2", [0], 750, 1.8, 99)], field); V.text(t, t + 42, [("EVERYONE ELSE:", 50, B), ("\"LEG GULLY?! FOR WHAT?\"", 56, K)])
    a, r = V.ball("bl-leg-b1", 40, 60, 14); V.text(a, a + 40, [("VERY NEXT BALL", 60, K)])
    t = V.cut(74, [("team1", [1], 250, 1.6, 99), ("capt", [1], W2, 2.2, 99), ("team2", [1], 830, 1.6, 99)], field); V.text(t, t + 74, [("CAPTAIN:", 50, B), ("\"I'D LIKE AN APOLOGY\"", 60, K)]); return V, "2026-12-29-leg-gully"
def kiwi():
    V = Vid(); him = lambda p, hop=0: [("kiwi", p, W2, 2.2, 9, hop)]
    V.cut(44, crew(1) + him([0]), cheer=True); V.text(0, 44, [("EVERY KIWI AT THE MCG", 54, B), ("\"WE'LL STILL LOSE THIS\"", 56, K)])
    V.ball("bl-kiwi1-b1", 8, 14, 16)
    t = V.cut(42, crew(2) + him([1]), front=snake(330), cheer=True); V.text(t, t + 42, [("\"DON'T GET EXCITED\"", 62, K)])
    V.ball("bl-kiwi2-b1", 8, 18, 18)
    t = V.cut(46, crew(3) + him([2]), extra=beachball, front=allof(snake(300), cups), cheer=True); V.text(t, t + 46, [("\"I'M NOT EXCITED\"", 62, K)])
    V.ball("bl-kiwi3-b1", 8, 18, 16)
    t = V.cut(84, crew(3) + him([3, 4], 80), extra=allof(beachball, lambda g, k: beachball(g, k, 600)), front=allof(snake(250), lambda g, k: cups(g, k, 16, 8)), cheer=True)
    V.sfx.append((t + 30, "cheer", 0.28)); V.text(t, t + 84, [("NZ TAKE THE LEAD", 60, B), ("\"I ALWAYS BELIEVED!!\"", 60, K)]); return V, "2026-12-29-every-kiwi"
def razor():
    V = Vid(); him = lambda p, hop=60: [("kiwi", p, W2, 2.1, 8, hop)]; ch = "\"OOH AHH RAZOR RAE!\""
    V.cut(42, crew(2) + him([3, 4]), front=board("RAZOR", W2, 250, 130), cheer=True); V.text(0, 42, [("NZ'S NIGHTWATCHMAN WALKS OUT", 46, B), (ch, 62, K)])
    a, r = V.ball("bl-raeA-b1", 14, 20, 18); V.text(a, a + 26, [("FIRST BALL", 60, K)])
    a, r = V.ball("bl-raeB-b1", 10, 14); V.text(a, V.N, [("BEATEN", 60, R)])
    a, r = V.ball("bl-raeC-b1", 10, 14); V.text(a, V.N, [("BOUNCED", 60, R)])
    a, r = V.ball("bl-raeD-b1", 12, 24); V.text(a, V.N, [("LAST BALL OF THE DAY", 54, K), ("BLOCKED IT", 54, G)])
    t = V.cut(50, crew(3) + him([3, 4], 80), extra=beachball, front=allof(snake(280), cups), cheer=True); V.text(t, t + 50, [("5 NOT OUT AT STUMPS", 54, B), (ch, 62, K)])
    a, r = V.ball("bl-raero1-b1", 14, 40, 70); V.text(a, a + 30, [("NEXT MORNING", 60, K), ("SECOND BALL", 54, B)])
    t = V.cut(66, [("kiwi2", [2], 170, 1.35, 99, 0, 1120), ("kiwi3", [2], 910, 1.35, 99, 0, 1120), ("kiwi5", [2], 380, 1.25, 99, 0, 1070), ("kiwi4", [2], 720, 1.25, 99, 0, 1070), ("kiwi", [0], W2, 2.1, 99)]); V.text(t, t + 66, [("RUN OUT FOR 5", 60, R), ("\"STILL MY FAVOURITE PLAYER\"", 50, K)]); return V, "2026-12-29-razor-rae"
if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if x != "s"]; sys.argv = [sys.argv[0]] + (["s"] if "s" in sys.argv else [])
    for n in a: V, name = globals()[n](); go(V, name)
