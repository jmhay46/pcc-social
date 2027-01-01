# 26 Dec 2026 B v3: "Boxing Day on the couch" (Michael liked it; fix the text boxes and the voiceover overlap).
# Living room drawn around the game's own character (drawChar sprites, crowd_chars.py "you"), two real consecutive balls
# (scenes/bd26-pav2.json: left alone, then bowled). v3: every segment is as long as its voice line, lines never overlap,
# and the one dialog box is drawn after the blends (no ghosting), same width throughout, typed as the line is spoken.
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig"); sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-26")
import comp as C
from comp import E, short
from pcc_rig import voice as Vo
S = "bd26-pav2"; W2 = E.W / 2; NAME = "2026-12-26-b-couch"
V = C.Video(minw=600); sfx = []; vo = []
GAP = 8                                              # frames of air after each line
def line(t, k):
    p, d = Vo.say(t, f"/tmp/rig/vo/{NAME}-{k}.wav"); return p, int(d * 30) + 1
L = [line("Boxing Day. Three PM. Forty balls, no runs.", 1), line("And you've watched every single one.", 2),
     line("So you nip inside for more pav.", 3), line("And you missed it.", 4), line("Back to the couch. For the replay.", 5)]
def ph(c):
    p = [x[0] for x in E.meta(c)]; return p.index("runup"), p.index("ball"), p.index("result"), len(p)
# 1. the TV's view, full screen (voice 1 from frame 2)
r, b, e, n = ph(f"{S}-b2"); pre = min(49, b - r); hold = max(16, L[0][1] + 2 + GAP - (pre + e - b)); hold = min(hold, n - 1 - e)
fr1 = E.seq(f"{S}-b2", b - pre, e + hold); t1 = V.game(fr1); vo.append((2, L[0][0]))
V.text(0, len(fr1), [("BOXING DAY. 3PM", 62, "ink"), ("40 BALLS. NO RUNS.", 56, "blue")])
LAST1 = fr1[-1]; end_v = 2 + L[0][1] + GAP
# 2. you on the couch, bored stiff (voice 2)
n2 = max(48, end_v - len(fr1) + L[1][1] + GAP)
def r1(k):
    g = C.room(E.fr(*LAST1)); C.put(g, C.spr("you", 1, k, 2.0), W2, 1150, 2.0); C.couch_front(g); return g.convert("RGB")
t2 = V.add(n2, r1); a2 = max(t2 + 2, end_v); vo.append((a2, L[1][0])); end_v = a2 + L[1][1] + GAP
V.text(t2, t2 + n2, [("YOU'VE WATCHED", 62, "ink"), ("EVERY SINGLE ONE", 56, "blue")])
# 3. pav run (voice 3)
n3 = max(46, end_v - (t2 + n2) + L[2][1] + GAP)
def r2(k):
    g = C.room(E.fr(*LAST1)); x = W2 + max(0, k - 8) * 22
    if k < 8: C.put(g, C.spr("you", 1, k, 2.0), W2, 1150, 2.0); C.couch_front(g)
    else: C.couch_front(g); C.put(g, C.spr("you", 2, k, 2.0), x, 1290, 2.0)
    return g.convert("RGB")
t3 = V.add(n3, r2); a3 = max(t3 + 2, end_v); vo.append((a3, L[2][0])); end_v = a3 + L[2][1] + GAP
V.text(t3, t3 + n3, [("YOU NIP INSIDE", 62, "ink"), ("FOR MORE PAV", 56, "blue")])
# 4. meanwhile, on the TV: the next ball (voice 4 on the wicket)
r, b, e, n = ph(f"{S}-b3"); pre = min(40, b - r); hold = min(n - 1 - e, max(40, L[3][1] + 6 + GAP))
fr3 = E.seq(f"{S}-b3", b - pre, e + hold); res = pre + (e - b)
t4 = V.game(fr3); a4 = max(t4 + res + 6, end_v); vo.append((a4, L[3][0])); end_v = a4 + L[3][1] + GAP
for nm, dt, gn in short._sfx_for(f"{S}-b3", e): sfx.append((t4 + res + dt, nm, gn))
V.text(t4, t4 + res + 6, [("MEANWHILE...", 62, "ink"), ("BACK ON THE TV", 56, "blue")])
V.text(t4 + res + 6, t4 + len(fr3), [("AND YOU", 62, "ink"), ("MISSED IT", 66, "red")])
REPLAY = E.seq(f"{S}-b3", b - 8, e + 24)
# 5. back with the pav, just in time for the replay (voice 5 once he's back at the couch)
WALK = 26
n5 = max(80, WALK + L[4][1] + GAP + 14)
def r3(k):
    g = C.room(E.fr(*REPLAY[k % len(REPLAY)])); C.couch_front(g)
    if k < WALK: x = 1300 - k * 26; C.put(g, C.spr("you", 2, k, 2.0), x, 1290, 2.0); C.pav(g, int(x + 112), 990)
    else: C.put(g, C.spr("you", 3, k, 2.0), 560, 1290, 2.0); C.pav(g, 672, 990)
    return g.convert("RGB")
t5 = V.add(n5, r3); a5 = max(t5 + WALK, end_v); vo.append((a5, L[4][0]))
V.bubble(t5 + WALK, t5 + n5, "WHAT'D I MISS?!", W2 + 170, 340, tx=0.22)
V.text(t5, t5 + n5, [("BACK TO THE COUCH", 60, "ink"), ("FOR THE REPLAY", 56, "blue")])
if __name__ == "__main__":
    print(V.N, V.N / 30, [(a, round(d / 30, 2)) for (a, _), (_, d) in zip(vo, L)])
    print(V.render(NAME, sfx=sfx, voice=vo, seed=261213, sheet=len(sys.argv) > 1))
