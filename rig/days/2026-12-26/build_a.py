# 26 Dec 2026 A: "Sent in by New Zealand" (on-screen exclamations, Michael's A/B/C/D/E test). Real news: NZ won the toss
# and bowled (cricket.com.au, ABC). The ball is the game's (scenes/bd26-pav2.json ball 3: spoofed S. Smyth bowled at
# 171/3), framed as what every Kiwi pictured, not as what happened. (A first-ball wicket was searched ~150 tries, none.) Big pixel exclamation stamps over the action.
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig"); sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-26")
import comp as C
from comp import E, short
from PIL import Image, ImageDraw, ImageFont
W2 = E.W / 2; V = C.Video(); sfx = []
CLIP = next((a for a in sys.argv[1:] if a != "s"), "bd26-pav2-b3")
_st = {}
def stamp(text, px, col):
    k = (text, px, col)
    if k not in _st:
        f = ImageFont.truetype(E.PX, px); tw = int(f.getlength(text)); im = Image.new("RGBA", (tw + 40, px + 50), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        for dx in range(-8, 9, 4):
            for dy in range(-8, 9, 4): d.text((20 + dx, 6 + dy), text, font=f, fill=E.INK)
        d.text((28, 14), text, font=f, fill=E.INK); d.text((20, 6), text, font=f, fill=col); _st[k] = im
    return _st[k]
def put_stamp(g, text, px, col, y, k):
    im = stamp(text, px, col); s = [1.5, 1.2, 1.05, 1.0][min(k, 3)]
    if s != 1: im = im.resize((int(im.width * s), int(im.height * s)), Image.NEAREST)
    g.paste(im, (int(W2 - im.width / 2), int(y - im.height / 2)), im)
GOLD, RED, WHITE = (242, 205, 85), (220, 60, 50), (255, 255, 255)
p = [x[0] for x in E.meta(CLIP)]; b = p.index("ball"); e = p.index("result"); f = p.index("field") if "field" in p else None
def take(pre, hold):
    fr = E.seq(CLIP, b - pre, f or e); nb = len(fr)
    if f: fr += short._ramp(CLIP, f, e, 28)
    res = len(fr); fr += E.seq(CLIP, e, e + hold); return fr, nb, res
fr, nb, res = take(40, 84)
def o1(g, k):
    if k < nb: E.paste(g, C.box([("NZ WON THE TOSS", 62, "ink"), ("AND BOWLED FIRST", 56, "blue")]), W2, 1400)
    if nb - 6 <= k < res: put_stamp(g, "BOWL HIM!", 110, WHITE, 1190, k - nb + 6)
    if res <= k < res + 18: put_stamp(g, "GONE!!!", 150, GOLD, 1190, k - res)
    if res + 18 <= k < res + 38: put_stamp(g, "TIMBER!", 130, RED, 1190, k - res - 18)
    if k >= res + 38: E.paste(g, C.box([("HOW EVERY KIWI", 62, "ink"), ("PICTURED AT THE TOSS", 52, "blue")], chars=len("HOW EVERY KIWI") + 2 * (k - res - 38)), W2, 1400)
    return g
t = V.game(fr, o1); sfx += [(t + nb - 1, "bat", 0.25)] + [(t + res + dt, nm, gn) for nm, dt, gn in short._sfx_for(CLIP, e)]
for call, end, box2, hold in (("AGAIN!", "STILL GONE!!", [("ONE MORE TIME", 62, "ink"), ("FOR NEW ZEALAND", 56, "blue")], 34),
                              ("ONE MORE!", "LOVELY!!", [("SORRY AUSSIES", 62, "ink"), ("WE'LL STOP NOW", 56, "blue")], 56)):
    fr2, nb2, res2 = take(18, hold)
    def o2(g, k, nb2=nb2, res2=res2, call=call, end=end, box2=box2):
        if k < res2: put_stamp(g, call, 120, WHITE, 1190, k)
        else: put_stamp(g, end, 130, GOLD, 1190, k - res2)
        E.paste(g, C.box(box2, chars=len(box2[0][0]) + 2 * k), W2, 1400)
        return g
    t = V.game(fr2, o2); sfx += [(t + nb2 - 1, "bat", 0.25)] + [(t + res2 + dt, nm, gn) for nm, dt, gn in short._sfx_for(CLIP, e)]
if __name__ == "__main__":
    print(V.N, V.N / 30)
    print(V.render("2026-12-26-a-sent-in", sfx=sfx, seed=261234, sheet="s" in sys.argv[1:]))
