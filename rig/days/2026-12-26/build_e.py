# 26 Dec 2026 E: "No ball or legit?" (Michael sent 7Cricket's post: Matt Henry's foot at the point of impact for
# Jack Clayton's wicket, "No ball, or legit delivery?"). The wicket played in the game (scenes/bd26-clayton.json: spoofed
# Jack Claytun out off Matt Henree), then a cutscene drawn with the game's characters: the third umpire's booth, a pixel
# close-up of a front foot on the crease (our own drawing, not the broadcast's), and the crowd arguing. Real names in the
# box only (Michael OK'd Jack Clayton on 10 Dec; Matt Henry is the bowler as reported).
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig"); sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-26")
import comp as C
from comp import E, short
from PIL import Image, ImageDraw
W2 = E.W / 2; V = C.Video(); sfx = []
CLIP = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1] == "s" else "bd26-clayton-b1"
def foot(k, w=1080, h=1300):
    """pixel close-up, side on like the broadcast's: the popping crease runs up the frame, the bowler's front boot lands
    with its heel right on the edge of the line (our own drawing; no brand marks)"""
    P = 20; g = Image.new("RGBA", (w, h), (190, 166, 116, 255)); d = ImageDraw.Draw(g)
    for y in range(0, h, 52): d.rectangle([0, y, w, y + 6], fill=(178, 152, 104))                   # the pitch
    lx = 380; d.rectangle([lx, 0, lx + 2 * P - 1, h], fill=(246, 246, 240))                         # popping crease
    drop = max(0, 10 - k) * 30; bx, by = lx + P, 520 - drop                                           # heel lands on the line's edge
    def B(x, y, ww, hh, col): d.rectangle([bx + x * P, by + y * P, bx + (x + ww) * P - 1, by + (y + hh) * P - 1], fill=col)
    B(-1, -16, 8, 16, (236, 236, 236)); B(0, -16, 2, 16, (222, 222, 226))                            # trouser leg
    B(-1, 0, 8, 3, (250, 250, 250)); B(-1, 3, 14, 3, (250, 250, 250)); B(7, 1, 4, 2, (250, 250, 250)); B(11, 2, 3, 1, (250, 250, 250))  # boot upper, toe forward
    B(1, 1, 1, 1, (60, 60, 70)); B(3, 1, 1, 1, (60, 60, 70)); B(5, 1, 1, 1, (60, 60, 70))            # laces
    B(-1, 4, 15, 1, (40, 70, 160))                                                                    # plain band
    B(-2, 6, 17, 2, (58, 58, 64)); B(-2, 8, 2, 1, (58, 58, 64)); B(12, 8, 2, 1, (58, 58, 64))         # sole and spikes
    if k > 14 and (k // 6) % 2 == 0:
        d.rectangle([lx - 60, by - 60, lx + 2 * P + 140, by + 9 * P + 40], outline=(232, 182, 40), width=8)
    return g
def booth(k):
    g = Image.new("RGBA", (E.W, E.H), (34, 36, 48, 255)); d = ImageDraw.Draw(g)
    d.rectangle([0, 1180, E.W, E.H], fill=(52, 46, 44))
    d.rectangle([90, 160, 990, 720], fill=(16, 16, 20)); f = foot(k).resize((860, 520), Image.NEAREST); g.alpha_composite(f, (110, 180))
    d.rectangle([520, 720, 560, 780], fill=(16, 16, 20))
    C.put(g, C.spr("ump", 0, k, 2.0), W2, 1290, 2.0)
    d.rectangle([60, 1060, 1020, 1240], fill=(92, 66, 46)); d.rectangle([60, 1060, 1020, 1080], fill=(112, 82, 58))   # desk
    return g
# 1. the wicket, in the game
p = [x[0] for x in E.meta(CLIP)]; b = p.index("ball"); e = p.index("result"); f = p.index("field") if "field" in p else None
fr = E.seq(CLIP, b - 32, f or e); nb = len(fr)
if f: fr += short._ramp(CLIP, f, e, 30)
res = len(fr); fr += E.seq(CLIP, e, e + 34)
def g1(g, k):
    if p[min(len(p) - 1, b - 32 + k)] != "field" and k < nb:
        ls = [("JACK CLAYTON'S WICKET", 56, "ink"), ("WAS IT A NO BALL?", 56, "blue")] if k < res else [("GONE.", 66, "ink"), ("OR IS HE?", 62, "red")]
        E.paste(g, C.box(ls), W2, 1400)
    return g
t = V.game(fr, g1); sfx.append((t + nb - 1, "bat", 0.25))
for nm, dt, gn in short._sfx_for(CLIP, e): sfx.append((t + res + dt, nm, gn))
# 2. upstairs
def s2(k):
    g = booth(k)
    if k > 4: E.paste(g, C.bubble("HMMMMM..."), W2 + 200, 800, decor=True)
    E.paste(g, C.box([("UPSTAIRS", 62, "ink"), ("CHECKING THE FRONT FOOT", 50, "blue")], chars=len("UPSTAIRS") + 2 * k), W2, 1400); return g.convert("RGB")
V.add(54, s2)
# 3. the close-up
def s3(k):
    g = Image.new("RGBA", (E.W, E.H), (20, 18, 28, 255)); g.alpha_composite(foot(k + 12), (0, 0))
    E.paste(g, C.box([("NO BALL", 66, "ink"), ("OR LEGIT?", 66, "red")], chars=len("NO BALL") + 2 * k), W2, 1400); return g.convert("RGB")
V.add(62, s3)
# 4. the crowd can't agree
def s4(k):
    g = C.stand()
    C.put(g, C.spr("bay13", 1, k, 1.6), 290, 1265, 1.6); C.put(g, C.spr("kiwi", 0, k, 1.6), 790, 1265, 1.6)
    if k > 2: E.paste(g, C.bubble("NO BALL!!", tx=0.3), 290, 330, decor=True)
    if k > 18: E.paste(g, C.bubble("ON THE LINE, MATE", px=52, tx=0.7), 760, 470, decor=True)
    E.paste(g, C.box([("YOU MAKE THE CALL", 60, "ink"), ("COMMENTS BELOW", 54, "blue")], chars=len("YOU MAKE THE CALL") + 2 * k), W2, 1395)
    return g.convert("RGB")
V.add(88, s4)
if __name__ == "__main__":
    print(V.N, V.N / 30)
    print(V.render("2026-12-26-e-noball", sfx=sfx, seed=261212, sheet="s" in sys.argv[1:]))
