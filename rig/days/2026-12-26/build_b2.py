# 26 Dec 2026 B v2: "Boxing Day on the couch" (Michael: not clear what it's about; remove the VOICED BY AI tag).
# Now told with a living room drawn around the game's own character (drawChar sprites, crowd_chars.py "you"):
# you on the couch watching two real consecutive balls (scenes/bd26-pav2.json: left alone, then bowled) on the TV,
# you nip out for pav, the wicket falls on the full-screen footage, you walk back to the replay. AI voice, no tag.
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig"); sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-26")
import comp as C
from comp import E, short
from pcc_rig import voice as Vo
S = "bd26-pav2"; W2 = E.W / 2; NAME = "2026-12-26-b-couch"
V = C.Video(); sfx = []; vo = []
def say(t, at, k):
    p, d = Vo.say(t, f"/tmp/rig/vo/{NAME}-{k}.wav"); vo.append((at, p)); return int(d * 30) + 6
def ph(c):
    p = [x[0] for x in E.meta(c)]; return p.index("runup"), p.index("ball"), p.index("result")
def boxed(lines, after=None, at=None, cy=1400):
    def over(g, k):
        ls = after if (after and k >= at) else lines; k0 = at if (after and k >= at) else 0
        o = C.box(ls, chars=None if k0 == 0 and k < 1 else len(ls[0][0]) + 2 * max(0, k - k0 - 2)); E.paste(g, o, W2, cy); return g
    return over
# 1. the TV's view, full screen: forty balls, no runs
r, b, e = ph(f"{S}-b2"); fr1 = E.seq(f"{S}-b2", b - 30, e + 16)
t = V.game(fr1, boxed([("BOXING DAY. 3PM", 62, "ink"), ("40 BALLS. NO RUNS.", 56, "blue")]))
say("Boxing Day. Three PM. Forty balls, no runs.", t + 2, 1)
LAST1 = fr1[-1]
# 2. you on the couch, bored stiff
def r1(k):
    g = C.room(E.fr(*LAST1)); C.put(g, C.spr("you", 1, k, 2.0), W2, 1150, 2.0); C.couch_front(g)
    o = C.box([("YOU'VE WATCHED", 62, "ink"), ("EVERY SINGLE ONE", 56, "blue")], chars=len("YOU'VE WATCHED") + 2 * k); E.paste(g, o, W2, 1400)
    return g.convert("RGB")
t = V.add(48, r1); say("And you've watched every single one.", t + 2, 2)
# 3. pav run: up and out of the room
def r2(k):
    g = C.room(E.fr(*LAST1)); x = W2 + max(0, k - 8) * 22
    if k < 8: C.put(g, C.spr("you", 1, k, 2.0), W2, 1150, 2.0); C.couch_front(g)
    else: C.couch_front(g); C.put(g, C.spr("you", 2, k, 2.0), x, 1290, 2.0)
    o = C.box([("YOU NIP INSIDE", 62, "ink"), ("FOR MORE PAV", 56, "blue")], chars=len("YOU NIP INSIDE") + 2 * k); E.paste(g, o, W2, 1400)
    return g.convert("RGB")
t = V.add(44, r2); say("So you nip inside for more pav.", t + 2, 3)
# 4. meanwhile, on the TV: the next ball
r, b, e = ph(f"{S}-b3"); fr3 = E.seq(f"{S}-b3", b - 34, e + 40); res = len(E.seq(f"{S}-b3", b - 34, e))
t = V.game(fr3, boxed([("MEANWHILE...", 62, "ink")], [("AND YOU", 62, "ink"), ("MISSED IT", 66, "red")], res + 6))
for nm, dt, gn in short._sfx_for(f"{S}-b3", e): sfx.append((t + res + dt, nm, gn))
say("And you missed it.", t + res + 6, 4)
REPLAY = E.seq(f"{S}-b3", b - 8, e + 24)
# 5. back with the pav, just in time for the replay
def r3(k):
    g = C.room(E.fr(*REPLAY[k % len(REPLAY)]))
    C.couch_front(g)
    if k < 26:
        x = 1300 - k * 26; C.put(g, C.spr("you", 2, k, 2.0), x, 1290, 2.0); C.pav(g, int(x + 112), 990)
    else:
        C.put(g, C.spr("you", 3, k, 2.0), 560, 1290, 2.0); C.pav(g, 672, 990)
        b_ = C.bubble("WHAT'D I MISS?!"); E.paste(g, b_, W2, 260, decor=True)
    o = C.box([("BACK TO THE COUCH", 60, "ink"), ("FOR THE REPLAY", 56, "blue")], chars=len("BACK TO THE COUCH") + 2 * k); E.paste(g, o, W2, 1400)
    return g.convert("RGB")
t = V.add(74, r3); say("Back to the couch. For the replay.", t + 30, 5)
if __name__ == "__main__":
    print(V.N, V.N / 30, vo)
    print(V.render(NAME, sfx=sfx, voice=vo, seed=261213, sheet=len(sys.argv) > 1))
