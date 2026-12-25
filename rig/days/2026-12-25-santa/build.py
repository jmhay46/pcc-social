# 25 Dec 2026: "S. Claus needs 18 off 3": a Merry Christmas short from the PCC team (Michael asked for it).
# Ball 1: Snowfield stadium (the game's own special ground, shown the way the Locker previews it), exhibition scene
#   xmas-snow-claus (North Pole v Australia, 18 needed off 3, the batter renamed S. Claus in red kit).
# Ball 2: Road to Glory's Backyard; ball 3: the Gully story's Mumbai lane (rec.py, red kit). The 18-off-3 tally across
#   the three grounds is the video's story; only ball 1's scoreboard is the game's own.
# Card: the story cast drawn by the game's drawChar() in red Christmas kit, Santa hats painted on (stickers.py).
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig"); sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-25-santa")
from pcc_rig import short, edit as E
from PIL import Image
import numpy as np, os
ST = "/tmp/rig/santa/"
CAST = ["kim", "lachy", "greg", "you", "mum"]
def outline(im, o=3):
    a = np.array(im.split()[-1]) > 0
    m = np.zeros((a.shape[0] + 2 * o, a.shape[1] + 2 * o), bool)
    for dy in range(-o, o + 1):
        for dx in range(-o, o + 1):
            if dx * dx + dy * dy <= o * o + 1: m[o + dy:o + dy + a.shape[0], o + dx:o + dx + a.shape[1]] |= a
    out = Image.new("RGBA", m.shape[::-1], (0, 0, 0, 0))
    out.paste(Image.new("RGBA", out.size, (255, 255, 255, 255)), (0, 0), Image.fromarray((m * 255).astype("uint8")))
    out.alpha_composite(im, (o, o)); return out
STK = None
def stickers():
    global STK
    if STK is None:
        STK = []
        for c in CAST:
            im = outline(Image.open(f"{ST}{c}.png").convert("RGBA"))
            h = 400 if c == "greg" else (330 if c in ("lachy", "you") else 380)
            STK.append(im.resize((round(im.width * h / im.height), h), Image.NEAREST))
    return STK
BG = ("xmas-snow-claus-b1", 0)
L1 = [("HOWEVER YOU'RE PLAYING TODAY", 50, "ink"), ("IN THE SNOW OR THE HEAT", 46, "red")]
L2 = [("MERRY CHRISTMAS", 66, "red"), ("FROM THE PCC TEAM", 50, "ink")]
_BG = None
def card(k):
    # one held Snowfield frame, blurred and dimmed so the unfinished scoreboard can't be read (QA, 25 Dec)
    global _BG
    if _BG is None:
        from PIL import ImageFilter
        g0 = E.fr(BG[0], 34).convert("RGB").filter(ImageFilter.GaussianBlur(9))
        _BG = Image.blend(g0, Image.new("RGB", g0.size, (12, 10, 18)), 0.45)
    g = _BG.copy()
    S = stickers(); W = sum(s.width for s in S) + 6 * (len(S) - 1)
    x = (E.W - W) // 2
    lay = Image.new("RGBA", g.size, (0, 0, 0, 0))
    for s in S:
        lay.alpha_composite(s, (x, 1560 - s.height)); x += s.width + 6
    g = g.convert("RGBA"); g.alpha_composite(lay); g = g.convert("RGB")
    ls, k0 = (L1, 0) if k < 66 else (L2, 66)
    o = E.panel(short._lines(ls), chars=len(ls[0][0]) + 2 * max(0, k - k0 - 2), pad=18)
    E.paste(g, o, E.W / 2, 700); return g
SPEC = dict(name="2026-12-25-santa-18-off-3",
    beats=[dict(clip="xmas-snow-claus-b1", pre=30, hold=40, lines=[("S. CLAUS NEEDS 18 OFF 3", 54, "ink"), ("FIRST STOP: THE SNOW", 48, "red")]),
           dict(clip="santa-yard-0", pre=16, hold=48, cy=1370, lines=[("12 OFF 2", 62, "ink"), ("NEXT STOP: AN AUSSIE BACKYARD", 44, "red")]),
           dict(clip="santa-lane-0", pre=16, hold=48, cy=1270, lines=[("6 OFF 1", 62, "ink"), ("LAST STOP: A MUMBAI LANE", 46, "red")])],
    outro=[("GIFTS DELIVERED.", 60, "ink"), ("GAME WON.", 60, "red")], outro_hold=48, outro_dim=12,
    card=card, card_frames=120,
    music_file="/tmp/rig/music/xmas-jingle-1.wav", music_info={"name": "xmas-jingle-1"})
if __name__ == "__main__":
    print(short.build(SPEC, sheet=len(sys.argv) > 1))
