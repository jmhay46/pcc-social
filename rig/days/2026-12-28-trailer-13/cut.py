"""PCC version 1.3 trailer, 36 seconds (Michael, 27 Dec 2026). Last ball, six to win, cut away at the moment of contact; everything
the game has; back for the six. 150 bpm, 12 frames a beat, every cut on a beat.
Second look (Michael, 27 Dec): full screen always (no bars), a call to action from the first frame, the game's own opening song
("Opening Overs", 140 bpm: a beat is 90/7 frames), and an end card for the web release with the app to follow.   python3 cut.py sheet | render [out.mp4]"""
import sys, os
sys.path.insert(0, "/home/claude/pcc-social/rig"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pcc_rig import edit as E, music as M
import functools
import numpy as np
from PIL import Image, ImageDraw, ImageFont
W, H = E.W, E.H; INK, GOLD, CREAM, RED = (20, 18, 28), (242, 205, 85), (250, 246, 232), (201, 60, 50); BAR = (10, 9, 15)
NAME = "2026-12-28-trailer-1-3"
def lerp(a, b, t): return a + (b - a) * t
def curve(pts):
    """[(out frame, source frame), ...] -> a source frame for every out frame, straight lines between the points."""
    return [lerp(a[1], b[1], (k - a[0]) / (b[0] - a[0])) for a, b in zip(pts, pts[1:]) for k in range(a[0], b[0])]
def at(src, k):
    k = min(k, len(src) - 1); j = int(k); return lerp(src[j], src[min(j + 1, len(src) - 1)], k - j)
# ------------------------------------------------------------------ the strap: the game's own name strip, bigger
@functools.lru_cache(maxsize=None)
def strap(big, small=None, col=RED, size=112, w=700):
    f = ImageFont.truetype(E.PX, size)
    while f.getlength(big) > w - 90: size -= 2; f = ImageFont.truetype(E.PX, size)
    hb = 128; hs = 64 if small else 0
    im = Image.new("RGBA", (w + 24, hb + hs + 12), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = 12
    d.rectangle([x + 12, 12, x + w + 11, hb + hs + 11], fill=INK + (255,)); d.rectangle([x, 0, x + w - 1, hb + hs - 1], fill=INK + (255,))
    d.rectangle([x + 28, 6, x + w - 7, hb - 1 - (0 if small else 6)], fill=CREAM + (255,)); d.rectangle([x + 28, 6, x + w - 7, 11], fill=(255, 255, 255, 255))
    d.rectangle([x + 6, 6, x + 27, hb + hs - 7], fill=col + (255,))
    bb = f.getbbox(big); d.text((x + 28 + (w - 35 - f.getlength(big)) / 2, 6 + (hb - 6 - (bb[3] - bb[1])) / 2 - bb[1]), big, font=f, fill=INK)
    if small:
        z = 50; g = ImageFont.truetype(E.PX, z)
        while g.getlength(small) > w - 70: z -= 1; g = ImageFont.truetype(E.PX, z)
        b2 = g.getbbox(small); d.text((x + 28 + (w - 35 - g.getlength(small)) / 2, hb + (hs - 6 - (b2[3] - b2[1])) / 2 - b2[1]), small, font=g, fill=GOLD)
    return im
def put_strap(im, k, left, y, *a, **kw):
    s = strap(*a, **kw); k, left = int(k), int(left)
    sx = [-900, -420, -140, -30, 0][min(k, 4)]
    if left < 3: sx = [900, 420, 140][left]
    if sx: im.paste(s, (int(W / 2 - s.width / 2 + sx), int(y - s.height / 2)), s)
    else: E.paste(im, s, W / 2, y)
    return im
def bars(im, h):
    if h > 0: d = ImageDraw.Draw(im); d.rectangle([0, 0, W, h], fill=BAR); d.rectangle([0, H - h, W, H], fill=BAR)
    return im
def scene(im):
    return im
@functools.lru_cache(maxsize=None)
def logo(sz=190):
    f = ImageFont.truetype(E.PX, sz); L = [("PIXEL", CREAM), ("CRICKET", CREAM), ("CLUB", GOLD)]; lh = int(sz * .86)
    im = Image.new("RGBA", (980, lh * 3 + 60), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, (t, c) in enumerate(L):
        x = (980 - f.getlength(t)) / 2; y = i * lh - sz * .1
        for o in range(0, 17, 4): d.text((x, y + o), t, font=f, fill=INK, stroke_width=14, stroke_fill=INK)
    for i, (t, c) in enumerate(L): d.text(((980 - f.getlength(t)) / 2, i * lh - sz * .1), t, font=f, fill=c)
    return im
@functools.lru_cache(maxsize=None)
def name_line(sz=126):
    """The game's name on one line, for the first shot (Michael, 27 Dec: no title screen section, the title goes on the first clip)."""
    f = ImageFont.truetype(E.PX, sz); parts = [("PIXEL CRICKET ", CREAM), ("CLUB", GOLD)]; w = sum(f.getlength(t) for t, _ in parts)
    im = Image.new("RGBA", (int(w) + 48, sz + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for o in range(0, 13, 4): d.text((24, o), "PIXEL CRICKET CLUB", font=f, fill=INK, stroke_width=11, stroke_fill=INK)
    x = 24
    for t, c in parts: d.text((x, 0), t, font=f, fill=c); x += f.getlength(t)
    return im
# ------------------------------------------------------------------ shots: (length, draw(k))
S = []; MARK = {}
BEAT = 90 / 7; TOTAL = [0]
LEN = dict(hook=7, bat=7, bowl=7, field=7, bag=7, career=7, story=7, edit=7, cup=7, back=8, champs=4, end=8)   # beats. Michael, third look: "the cuts are a bit quick so you can't actually read anything": 3 s a mode, one picture each
def shot(name, base, fn):
    a = round(TOTAL[0] * BEAT); TOTAL[0] += LEN[name]; n = round(TOTAL[0] * BEAT) - a
    MARK[name] = lambda f=0, a=a, n=n, base=base: a + round(f * n / base)
    S.append((n, lambda k, n_, fn=fn, base=base, n=n: fn(k * base / n, base), name))
def cam(clip, src, z=None, post=None):
    def f(k, n):
        i = at(src, k); im = E.fr(clip, i)
        if z: im = E.zoom(im, *z(k / n))
        return post(im) if post else im
    return f
def titled(base, y, *a, **kw): return lambda k, n: put_strap(base(k, n), k, n - 1 - k, y, *a, **kw)

LOW, TOP = 1394, 300
# 1. last ball: the hook. 79 = released, 99 = the ball at his bat
src = curve([(0, 31), (50, 79), (74, 97), (84, 98.9)])
hook = cam("tr-final-b1", src, lambda t: (lerp(1.5, 1.62, E.ease(t)), lerp(560, 640, E.ease((t - .55) / .45)), 950))
def s1(k, n):
    im = hook(k, n)
    E.paste(im, strap("HIT A SIX TO WIN", "PLAY FREE AT PIXELCRICKETCLUB.COM"), W / 2, LOW); E.paste(im, name_line(), W / 2, 206, 1.0, decor=True); return im
shot("hook", 84, s1)
# 2. bowl
shot("bowl", 60, titled(cam("tr-bowled-b1", curve([(0, 28), (36, 67), (60, 97)])), LOW, "BOWL THEM OUT", None, (56, 120, 210)))
# 3. run out
shot("field", 72, titled(cam("tr-runout-b1", curve([(0, 84), (24, 118), (48, 231), (72, 258)]), lambda t: (lerp(2.0, 1.0, E.ease((t - .55) / .3)) if t > .55 else 2.0, 540, lerp(1000, 960, E.ease((t - .55) / .3)) if t > .55 else 1000)), LOW, "RUN THEM OUT", None, (222, 150, 30)))
# 4. career
A_ = cam("tr-fr1", curve([(0, 22), (45, 68)])); C_ = cam("tr-hundred", curve([(0, 10), (45, 74)]))
def career(k, n): return A_(k, 45) if k < 45 else C_(k - 45, 45)
shot("career", 90, titled(career, LOW, "BUILD A CAREER", "FROM CLUB TO COUNTRY", (138, 58, 176)))
# 5. kit bag: Liquid Gold
bag = cam("tr-gold", curve([(0, 16), (5, 21), (36, 192), (40, 195), (72, 202)]), lambda t: (1.0 if t < .5 else lerp(1.0, 1.12, E.ease((t - .5) * 2)), 540, 860))
shot("bag", 72, titled(bag, 300, "OPEN KIT BAGS", None, (194, 74, 62)))
# 6. bat (TV view): cover drive
shot("bat", 60, titled(cam("tr-four-b1", curve([(0, 78), (18, 97), (36, 140), (48, 210), (60, 228)])), LOW, "SMASH IT", "BAT LIKE IT'S ON TV"))
# 7. story
shot("story", 90, titled(cam("tr-story1", curve([(0, 184), (90, 274)]), None, scene), TOP, "LIVE THE STORY", None, (90, 70, 190)))
# 8. community
shot("edit", 90, titled(cam("tr-comm", curve([(0, 26), (90, 50)]), None), LOW, "MAKE IT YOURS", "SHARE YOUR TEAMS", (43, 150, 90)))
# 9. the cup
shot("cup", 90, titled(cam("tr-anthem", curve([(0, 8), (90, 90)])), TOP + 40, "WIN THE CUP", None, (222, 170, 40)))
# 10. back to the last ball. Held at 98.9 in the hook; he hits it 12 frames in
fsrc = curve([(0, 86), (12, 98), (24, 108), (60, 190), (108, 232)])
def zf(t): k = t * 108; return (lerp(1.62, 1.0, E.ease((k - 9) / 12)) if k > 9 else 1.62, lerp(560, 640, E.ease(k / 10)), lerp(950, 960, E.ease((k - 9) / 12)))
back = cam("tr-final-b1", fsrc, zf)
def s12(k, n): return back(k, n)
shot("back", 96, s12)
# 11. champions
shot("champs", 48, cam("tr-trophy", curve([(0, 12), (48, 84)]), None, scene))
# 12. the end card: the web release, the app to follow, fireworks
TT = cam("tr-title", curve([(0, 90), (90, 179)]))
@functools.lru_cache(maxsize=None)
def card(r): return E.cta_card("PLAY FREE NOW", "Version 1.3, out on the web", "pixelcricketclub.com", "APP UPDATE TO FOLLOW", sub_px=50, foot_px=46, reveal=r)
COLS = [(242, 205, 85), (224, 115, 90), (120, 200, 175), (248, 243, 224), (214, 110, 190), (110, 180, 240)]
def fireworks(im, k):
    """Square pixel bursts, as the game's own: a rocket up, then rings that open, fall and thin out. Never over the words' box."""
    d = ImageDraw.Draw(im); P = 9
    for j, (x, y) in enumerate([(190, 300), (880, 230), (140, 860), (945, 800), (540, 170), (230, 1450), (860, 1400), (330, 210), (770, 330), (110, 620), (970, 1090), (540, 1480), (150, 1180), (930, 520), (250, 380), (820, 1520), (560, 200), (120, 960), (960, 300), (300, 1360)]):
        t = k - (j * 4 - 14)
        if t < 0: continue
        col = COLS[j % 6]; big = 1.15 if j % 3 == 0 else .85
        if t < 6: d.rectangle([x - 4, y + (6 - t) * 50, x + 4, y + (6 - t) * 50 + 40], fill=COLS[3]); continue
        u = (t - 6) / 32
        if u > 1: continue
        for ring, (m, sp) in enumerate([(22, 250), (16, 165), (9, 80)]):
            for i in range(m):
                if u > .7 and (i + ring + int(t)) % 2: continue
                a = i / m * 6.283 + ring * .2
                for lag in range(4):   # each spark drags a short tail
                    v = u - lag * .035
                    if v <= 0: continue
                    q = sp * big * (1 - (1 - v) ** 2.6); px = int((x + np.cos(a) * q) // P * P); py = int((y + np.sin(a) * q + 80 * v * v) // P * P)
                    z = (P * 2 if u < .6 else P) if lag == 0 else P
                    d.rectangle([px, py, px + z - 1, py + z - 1], fill=COLS[3] if ring == 2 else COLS[(j + 3) % 6] if ring else col)
    return im
def s14(k, n):
    im = TT(k, n); im = Image.blend(im, Image.new("RGB", im.size, (14, 10, 34)), .55); im = fireworks(im, k)
    E.paste(im, logo(150), W / 2, 470, 1.0, decor=True); E.paste(im, card(4 if k > 15 else 1 + int(k) // 5), W / 2, 1050); return im
shot("end", 90, s14)
N = sum(s[0] for s in S); START = np.cumsum([0] + [s[0] for s in S])
def draw(i):
    j = int(np.searchsorted(START, i, "right") - 1); n, fn, _ = S[j]; return fn(i - int(START[j]), n)
def audio():
    m = MARK; hit = m["back"](13); six = m["back"](60)
    M.game_tracks()   # the game's songs, rendered from the build (kept after the first time)
    import subprocess; subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/rig/music/game-00.wav", "-af", "highshelf=f=1900:g=-3", "/tmp/rig/music/opening-soft.wav"], check=True)
    mix = E.Mix(N); E.music_bed(mix, "/tmp/rig/music/opening-soft.wav", N, vol=.62, fade_out=.8)   # Opening Overs; its big section lands on the kit bag
    fx = lambda s, at, g: mix.put(E.load_wav(M.sfx(s)), at, g * .75)
    fx("bat", m["bat"](19), .7); fx("cheer", m["bat"](48), .25); fx("stumps", m["bowl"](36), .6); fx("cheer", m["bowl"](38), .25)
    fx("stumps", m["field"](48), .6); fx("cheer", m["field"](50), .25); fx("applause", m["career"](40), .2); fx("cheer", m["bag"](40), .3)
    fx("bat", hit, .9); fx("ooh", hit + 8, .25); fx("six", six, .35); fx("cheer", m["champs"](), .3); fx("applause", m["end"](), .22)
    return mix
if __name__ == "__main__":
    print(N, {k: v() for k, v in MARK.items()})
    if sys.argv[1] == "sheet":
        P = list(range(0, 1106, 26)) + [N - 1]
        E.sheet(N, draw, [p for p in P if p < N], "/tmp/tr.png")
    else: E.render(sys.argv[2] if len(sys.argv) > 2 else f"/home/claude/pcc-social/videos/{NAME}.mp4", N, draw, audio())
