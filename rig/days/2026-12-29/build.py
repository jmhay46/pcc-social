# 29 Dec 2026: "Backyard v Saturday" (split screen, universal, TikTok first then Instagram). Round 2 after the cold read
# (the "nets" half looked like a full match, and the duck landed before the six): top = Road to Glory's own Backyard level,
# a real lofted six "Over the fence and into the pool next door" (yard.py, right-handed like the club batter
# (Michael, 29 Dec), yard-mum29r.json, branch 10, lead 0.14); bottom = first ball of a club
# T20 (scene nets-v-saturday2, dev build), a very late loft, BOWLED. Top plays first, then the bottom (setup, then payoff).
# Each half is a full-width 1080x960 crop, below the score/mission bar and above the DRIVE/LOFT buttons (never shown).
# One dialog box on the seam, complete on frame 0, steps to GOLDEN DUCK. then adds the excuse over the dimmed frame. No end card.
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig"); sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-26")
import comp as C
from comp import E
from PIL import Image, ImageDraw
TOP, BOT = "mum-yard-0", "nets-v-saturday2-b1"
TY, BY = 340, 380           # crop tops (backyard: below the mission bar; club: below the scoreboard)
ST = 64                     # top: release (src 79) at 0.5 s, SIX! call (src 134) at 2.3 s
SB = -22                    # bottom: src = out + SB, held on its first run-up frame (src 30) until then; BOWLED (src 98) at 4.0 s
LASTF = {TOP: 192}          # backyard goes back to guard for the next ball at src 194
N_PLAY = 150                # dim from 5.0 s
CY = 960
def half(clip, i, y0):
    n = LASTF.get(clip, len(E.meta(clip)) - 1) + 1; return E.fr(clip, max(30, min(i, n - 1))).convert("RGB").crop((0, y0, 1080, y0 + 960))
def split(k):
    g = Image.new("RGB", (1080, 1920))
    g.paste(half(TOP, ST + k, TY), (0, 0)); g.paste(half(BOT, SB + k, BY), (0, 960))
    ImageDraw.Draw(g).rectangle((0, 956, 1080, 964), fill=(20, 20, 30))
    return g
class V2(C.Video):
    def overlay(s, g, i):
        g = super().overlay(g, i)
        if i < s.t_out:     # small pixel arrows inside the box ends: up for the top half, down for the bottom
            d = ImageDraw.Draw(g); bw, bh = s.bsize; xl, xr = C.W / 2 - bw / 2 + 46, C.W / 2 + bw / 2 - 46
            for x in (xl, xr):
                y = CY - bh / 4 + 2; d.polygon([(x - 18, y + 14), (x + 18, y + 14), (x, y - 14)], fill=(20, 20, 30))
                y = CY + bh / 4 - 4; d.polygon([(x - 18, y - 14), (x + 18, y - 14), (x, y + 14)], fill=(178, 40, 40))
        return g
V = V2(minw=690)
L1 = [("IN THE BACKYARD", 60, "ink"), ("SATURDAY, BALL ONE", 60, "red")]
V.bsize = C.box(L1, minw=690).size
t0 = V.add(N_PLAY, split, "game")
DARK = Image.new("RGB", (1080, 1920), (10, 10, 16))
o = V.add(90, lambda k: Image.blend(split(N_PLAY + k), DARK, 0.5 * min(1, (k + 1) / 7)))
V.t_out = o
V.text(0, o, L1, CY)
V.text(o, o + 36, [("GOLDEN DUCK.", 70, "red")], CY)
V.text(o + 36, V.N, [("GOLDEN DUCK.", 70, "red"), ("FELT GREAT IN", 66, "ink"), ("THE BACKYARD.", 66, "ink")], CY)
sfx = [(106 - ST, "bat", 0.3), (134 - ST + 4, "six", 0.3), (98 - SB, "stumps", 0.35), (98 - SB + 10, "groan", 0.22)]
if __name__ == "__main__":
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else None
    print(V.N, V.N / 30)
    print(V.render("2026-12-29-backyard-v-saturday", sfx=sfx, seed=seed, sheet=sys.argv[1:2] == ["s"]))
