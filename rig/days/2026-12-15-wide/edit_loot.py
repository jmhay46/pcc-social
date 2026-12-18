# Wide C v2: real consecutive kit bags in a fresh career starting at 3000 coins, no top-ups (coins drop 200 a bag on
# screen): bag 1 epic (a new player's first bag is always epic), common, rare, common, epic, rare, bag 7 LEGENDARY
# (Event Horizon scoreboard). Bags 1, 2 and 7 recorded whole; bags 3-6 start of spin + reveal (loot2.py).
# No empty space on this screen: the dialog sits at the top over the dimmed profile header (flagged to Michael).
import sys, json; sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-15-wide")
import cut as C
C.CARD_N = 72; C.NOTAG_TOP = 300; C.CARD_CY = 1010; S = C.S; E = C.E; INK = C.INK; GOLD = (176, 118, 0)
c = "loot-run2"; B = json.load(open("/tmp/rig/clips/loot-run2/bags.json"))
def fast(a, b, k): return [(c, f) for f in range(a, b, k)]   # uniform speed-up (k <= 6, under the rig's jump limit)
segs = [(fast(18, 258, 4), 'bat'), (fast(258, 498, 4), 'bat')]
for b in B[2:6]: segs.append((fast(b["start"], b["end"], 3), 'bat'))
segs.append((fast(858, 1000, 3) + fast(1000, 1060, 2) + E.seq(c, 1060, 1098), 'bat'))
st = [0]; [st.append(st[-1] + len(f)) for f, _ in segs]
TL = [(-40 if k == 0 else st[k] - 3, [("LEGENDARY: 5% A BAG", 58, GOLD), ("BAG %d" % (k + 1), 62, INK)]) for k in range(7)]
C.build(segs, TL, None, ("BAG 7: LEGENDARY", "WHAT'S YOUR BEST PULL?", GOLD),
        151288, "2026-12-15-c-legendary-bag", [],
        sheet_at=(lambda N: [0, 20, 40, 62, 90, 124, st[2] + 20, st[3] + 20, st[4] + 20, st[5] + 20, st[6] + 50, st[7] - 20, N - 40, N - 2]) if len(sys.argv) > 1 else None)
