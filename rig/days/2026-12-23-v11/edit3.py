# 23 Dec, Michael on the announcement re-cut: "i dont like the chiptune at all, and the editing needs to be faster,
# flashier, more colours". Same real 1.1 clips (bowl.py, pcc_rig/bowlscene.py), cut much faster: colour title cards,
# run-ups and chases sped up, short 4-frame blends, a different colour for every beat, and the game's own music
# ("Super Over", 164 bpm) instead of the rig's chiptune.
# usage: python3 edit3.py s | python3 edit3.py r
import sys, os
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import edit as E, music as M, style as S
OUT = "/home/claude/pcc-social/videos/2026-12-23-v1-1-live-c.mp4"
CX = E.W / 2; INK = E.INK; WHITE = (255, 255, 255)
RED, BLUE, GREEN, GOLD, PINK, TEAL = (214, 48, 49), (38, 92, 214), (22, 150, 82), (242, 186, 40), (214, 52, 150), (0, 150, 160)
TR = 4   # blend frames

def rmp(c, a, b, n, h=0.2):
    if b - a <= n: return E.seq(c, a, b)
    while True:
        try: return S.ramp(c, a, b, n, h, h)
        except ValueError: n += 2
def ph(c):
    p = [(x[0] if x else None) for x in E.meta(c)]; f = {}
    [f.setdefault(v, i) for i, v in enumerate(p)]; return f

def card(lines, bg):
    return E.panel(lines, bg=bg, pad=30, maxw=1000)

# beats: (frames, card or None). A card is drawn over the footage, growing in over 3 frames.
A = []     # list of (clip, frame, card_img or None, card_k, dim)
def add(frames, c=None, dim=0.0, cy=960):
    for k, f in enumerate(frames): A.append((f, c, k, dim, cy))
def bowl_ball(clip, hold, field_speed=2.2, start=None):
    q = ph(clip); s0 = q['nbstride'] - 12 if start is None else start
    fr = rmp(clip, s0, q['flight'], 10) + E.seq(clip, q['flight'], q['after'] if 'after' in q else q['result'])
    if 'after' in q and q['result'] - q['after'] > 30:
        F0 = q['after'] + 11
        fr = rmp(clip, s0, q['flight'], 10) + E.seq(clip, q['flight'], F0) + rmp(clip, F0, q['result'], int((q['result'] - F0) / field_speed))
    elif 'after' in q:
        fr += E.seq(clip, q['after'], q['result'])
    return fr + E.seq(clip, q['result'], q['result'] + hold)

# 23 Dec, Michael: "the beginning cards are too quick and dont look good". One title card instead of four: it opens,
# then its lines type on in their own colours, and it holds (about 2.7 s in all) over a dimmed, moving bowling screen.
ORANGE = (226, 120, 20)
TITLE = [("VERSION 1.1", 140, RED), ("THE BOWLING AND", 84, BLUE), ("FIELDING UPDATE", 84, GREEN)]
NCH = sum(len(t) for t, _, _ in TITLE)
def title(k):
    if k < 4:
        c = E.panel(TITLE, chars=0, pad=34); t = [0.3, 0.62, 0.86, 1.0][k]
        return c.resize((max(1, int(c.width * t)), max(1, int(c.height * (0.5 + 0.5 * t)))), E.Image.NEAREST)
    return E.panel(TITLE, chars=min(NCH, 2 * (k - 4)), pad=34)
# 23 Dec, Michael: "maybe we do a cover card before showing clips animating the text": cover.py, 2.8 s
import cover as COV
add([('__cover__', k) for k in range(84)])
LB = card([("BOWL IT", 130, WHITE)], PINK); FB = card([("FIELD IT", 130, WHITE)], TEAL)
clips = [("j2-03", 18, None), ("p2-17", 20, None)]
for cl in ["bowl-v11-bowled-b1"]:
    if os.path.isdir("/tmp/rig/clips/" + cl): clips.insert(0, (cl, 20, None))
first = True
for cl, hold, _ in clips:
    fr = bowl_ball(cl, hold)
    if first: add(fr[:10], LB, 0.3, 960); add(fr[10:]); first = False
    else: add(fr)
f2 = [("j2-20", 30), ("bowl-test-catch-b1", 30)]
# 23 Dec, Michael: "can we add a run out to the fielding section?": the fielding rig (bowlscene.py, scene field-runout4):
# last ball, 2 to win, mid-wicket steered to it, a perfect throw to the bowler's end on the second run
f2.append(("field-runout4-b1", 34))
RO = card([("LAST BALL", 64, WHITE), ("2 TO WIN", 64, WHITE)], RED)
first = True
for cl, hold in f2:
    fr = bowl_ball(cl, hold)
    q = ph(cl); cut0 = (q['after'] + 11 - (q['nbstride'] - 12)) - 8
    fr = fr[max(0, cut0):]          # fielding beats join just before the field view comes up
    if first: add(fr[:10], FB, 0.3, 960); add(fr[10:]); first = False
    elif cl == "field-runout4-b1": add(fr[:len(fr) - hold - 1], RO, 0.0, 330); add(fr[len(fr) - hold - 1:])
    else: add(fr)
END = len(A)
CARD_N = 75
N = END + CARD_N
CTA = [E.cta_card("BOWL IT. FIELD IT.", "VERSION 1.1 IS LIVE NOW", "PIXELCRICKETCLUB.COM", "FREE. NO DOWNLOAD. PHONE OR LAPTOP.", head_col=RED, reveal=r) for r in range(5)]

def fetch(f): return COV.frame(f[1]) if f[0] == '__cover__' else E.fr(*f).convert("RGB")
def draw(i):
    if i >= END:
        g = fetch(A[-1][0]); k = i - END
        g = E.Image.blend(g, E.Image.new("RGB", g.size, (12, 10, 18)), [0.25, 0.42, 0.55, 0.62][min(k, 3)])
        if k < 3:
            t = [0.4, 0.75, 1.0][k]; c = CTA[1]; o = c.resize((max(1, int(c.width * t)), max(1, int(c.height * t))), E.Image.NEAREST)
        else:
            o = CTA[min(4, 2 + (k - 3) // 3)]
        E.paste(g, o, CX, 900); return g
    f, c, k, dim, cy = A[i]
    g = fetch(f)
    # 4-frame blend across a change of clip
    if i > 0 and A[i - 1][0][0] != f[0]:
        pass
    for j in range(1, TR):
        if i - j >= 0 and A[i - j][0][0] != f[0] and all(A[i - m][0][0] == f[0] for m in range(0, j)):
            g = E.Image.blend(fetch(A[i - j][0]), g, j / TR); break
    if dim: g = E.Image.blend(g, E.Image.new("RGB", g.size, (12, 10, 18)), dim)
    if c is not None:
        if callable(c): o = c(k)
        else:
            t = [0.45, 0.8, 1.0][min(k, 2)]
            o = c if t == 1 else c.resize((max(1, int(c.width * t)), max(1, int(c.height * t))), E.Image.NEAREST)
        E.paste(g, o, CX, cy)
    return g

if __name__ == "__main__":
    print(END, N, N / 30)
    if sys.argv[1:2] == ["s"]:
        E.sheet(N, draw, sorted(set(list(range(0, N, 12)) + [N - 2])), "/tmp/v11c_sheet.png")
    else:
        mix = E.Mix(N); E.music_bed(mix, "/tmp/rig/music/game-11.wav", N, vol=0.75)
        E.render(OUT, N, draw, mix)
