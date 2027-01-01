# 27 Dec 2026 C v2: Australia's first innings, cheeky summary. Michael on v1 ("didn't seem exciting enough") asked for all
# three: AI voice, crowd reactions (cutscene engine) and big exclamation stamps. Real game balls as in v1 (build_c.py).
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig"); sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-26")
import comp as C
from comp import E, short
from pcc_rig import voice as Vo
from PIL import Image, ImageDraw, ImageFont
NAME = "2026-12-27-c-aus-228-v2"; W2 = E.W / 2
V = C.Video(minw=620); sfx = []; vo = []; GAP = 6; STY = 620
GOLD, RED, WHITE = (242, 205, 85), (220, 60, 50), (255, 255, 255)
_st = {}
def stamp(text, px, col):
    k = (text, px, col)
    if k not in _st:
        f = ImageFont.truetype(E.PX, px); tw = int(f.getlength(text)); im = Image.new("RGBA", (tw + 40, px + 50), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        for dx in range(-8, 9, 4):
            for dy in range(-8, 9, 4): d.text((20 + dx, 6 + dy), text, font=f, fill=E.INK)
        d.text((28, 14), text, font=f, fill=E.INK); d.text((20, 6), text, font=f, fill=col); _st[k] = im
    return _st[k]
def put_stamp(g, text, px, col, k):
    im = stamp(text, px, col); s = [1.5, 1.2, 1.05, 1.0][min(k, 3)]
    if s != 1: im = im.resize((int(im.width * s), int(im.height * s)), Image.NEAREST)
    g.paste(im, (int(W2 - im.width / 2), int(STY - im.height / 2)), im); return g
n_line = [0]
def line(t):
    n_line[0] += 1; p, d = Vo.say(t, f"/tmp/rig/vo/{NAME}-{n_line[0]}.wav"); return p, int(d * 30) + 1
def ph(c):
    p = [x[0] for x in E.meta(c)]; return p.index("ball"), (p.index("field") if "field" in p else None), p.index("result"), len(p)
end_v = [0]
def say_at(t, L):
    a = max(t, end_v[0]); vo.append((a, L[0])); end_v[0] = a + L[1] + GAP; return a
def ball(c, pre, box, st, say0=None, say1=None, hold=30, flight=28, cap=44):
    b, f, e, n = ph(c); L0 = line(say0) if say0 else None; L1 = line(say1) if say1 else None
    fr = E.seq(c, b - pre, f if f else e); nb = len(fr)
    if f: fr += short._ramp(c, f, e, flight)
    res = len(fr); t0 = V.N
    if L0: say_at(t0 + 2, L0)
    r_say = max(t0 + max(nb, res - 14), end_v[0]) if L1 else t0 + res
    need = (r_say + L1[1] + GAP - (t0 + res)) if L1 else 0
    hold = min(n - 1 - e, cap, max(hold, need)); fr += E.seq(c, e, e + hold)
    text, px, col = st
    def over(g, k):
        if res <= k: put_stamp(g, text, px, col, k - res)
        return g
    V.game(fr, over)
    if L1: say_at(r_say, L1)
    V.text(t0, t0 + (nb if f else len(fr)), box)
    sfx.append((t0 + nb - 1, "bat", 0.25))
    for nm, dt, gn in short._sfx_for(c, e): sfx.append((t0 + res + dt, nm, gn))
def crowd(cid, j, bub, n=40, sc=2.2, say=None, box=None, cheer=None, then=None):
    L = line(say) if say else None; t0 = V.N
    if L: n = max(n, end_v[0] - t0 + L[1] + GAP + 4) if end_v[0] > t0 else max(n, L[1] + GAP + 6)
    h = n // 2 if then else n
    def fn(k):
        jj = then[0] if then and k >= h else j
        g = C.stand(); C.put(g, C.spr(cid, jj, k, sc), W2, 1265, sc); return g.convert("RGB")
    V.add(n, fn); V.bubble(t0 + 3, t0 + h - (0 if then else 2), bub, W2, 250)
    if then: V.bubble(t0 + h, t0 + n - 2, then[1], W2, 250)
    if L: say_at(t0 + 3, L)
    if box: V.text(t0, t0 + n, box, 1395)
    if cheer: sfx.append((t0, cheer, 0.3))
I = "ink"
ball("mcg26-jamieson3-b2", 14, [("AUSTRALIA 228 ALL OUT", 58, I), ("HOW IT WENT", 52, "gold")], ("HEAD GONE!", 130, GOLD), flight=18,
     say0="Australia's first innings.", say1="Head. Forty eight.")
crowd("kiwi", 0, "LOVELY.", 34)
ball("mcg27-smith2-b1", 22, [("SMITH: 27", 64, I), ("FACING HENRY", 52, "gold")], ("WHAT A CATCH!", 112, WHITE),
     say1="Smith, twenty seven. Then Glenn Phillips.", flight=16)
crowd("dad", 1, "OH, COME ON!", 34)
ball("mcg27-cummins-b1", 22, [("THE CAPTAIN DUG IN", 58, I), ("CUMMINS: TOP SCORE, 58", 48, "gold")], ("FOUR!", 150, WHITE),
     say0="The captain dug in. Top score, fifty eight.", hold=20, flight=16)
crowd("bay13", 0, "AUSSIE AUSSIE AUSSIE!", 36, cheer="cheer")
ball("mcg27-cummins-b2", 22, [("THEN RACHIN", 64, I), ("CAME ON TO BOWL", 52, "gold")], ("CUMMINS GONE!", 118, RED),
     say0="Then Rachin came on.")
ball("mcg27-boland-b1", 20, [("BOLAND: 0", 64, I), ("RAVINDRA 4 FOR 14", 52, "gold")], ("NOT HIM TOO!", 112, RED),
     say1="Boland. Duck. Four for fourteen.", cap=46)
crowd("kiwi", 1, "LOVELY STUFF, BOYS!", 50, say="Kiwis? Delighted.", box=[("ALL OUT 228", 64, I), ("KIWIS: DELIGHTED", 52, "gold")], cheer="cheer", then=(3, "SEE YOU IN SYDNEY!"))
if __name__ == "__main__":
    print(V.N, round(V.N / 30, 1), vo[-1][0] if vo else None)
    print(V.render(NAME, sfx=sfx, voice=vo, seed=261283, sheet=len(sys.argv) > 1))
