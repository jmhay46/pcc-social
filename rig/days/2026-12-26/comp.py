# 26 Dec 2026: a small compositor for shorts that mix real gameplay with cutaways drawn from the game's own
# characters (drawChar sprites from crowd_chars.py): crowd stands, a living room. Segments are joined with
# the 8-frame soft blend of the 13 Dec look. Text boxes stay centred (edit.panel); speech bubbles are decor.
import sys, os, random; sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import edit as E, short, music as M
from PIL import Image, ImageDraw
CR = "/tmp/rig/crowd/"
W, H = E.W, E.H
TR = 8
_sp = {}
def spr(cid, j, f, sc=1.6, flip=False):
    k = (cid, j, f % 30, sc, flip)
    if k not in _sp:
        im = Image.open(f"{CR}{cid}-{j}-{f % 30:02d}.png").convert("RGBA")
        im = im.resize((int(im.width * sc), int(im.height * sc)), Image.NEAREST)
        if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
        _sp[k] = im
    return _sp[k]
def put(g, im, cx, feet, sc=1.6):
    """paste a sprite canvas so its feet (canvas y 505) land on `feet` at x = cx"""
    g.alpha_composite(im, (int(cx - im.width / 2), int(feet - 505 * sc)))
def box(ls, chars=None, **kw):
    return E.panel(short._lines(ls), chars=chars, pad=18, **kw)
def bubble(text, px=64, tail="down", tx=0.5):
    """speech bubble: the panel look plus a stepped pixel tail"""
    p = E.panel(short._lines([(text, px, "ink")]), pad=16)
    out = Image.new("RGBA", (p.width, p.height + 34), (0, 0, 0, 0)); out.alpha_composite(p, (0, 0))
    d = ImageDraw.Draw(out); x = int(p.width * tx); y = p.height - 14
    for k in range(5):
        w = 22 - k * 4
        d.rectangle([x - w // 2 - 4, y + k * 7, x + w // 2 + 4, y + k * 7 + 7], fill=E.INK)
        if w > 4: d.rectangle([x - w // 2, y + k * 7, x + w // 2, y + k * 7 + 7], fill=E.PANEL_BG)
    return out
def sign(text, px=150, col=(20, 20, 30)):
    from PIL import ImageFont
    f = ImageFont.truetype(E.PX, px); tw = int(f.getlength(text))
    im = Image.new("RGBA", (tw + 60, px + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, im.width - 1, im.height - 1], fill=(60, 40, 20)); d.rectangle([8, 8, im.width - 9, im.height - 9], fill=(236, 226, 200))
    d.text((30, 4), text, font=f, fill=col); return im
# ---- backgrounds
_bg = {}
def stand():
    if "stand" in _bg: return _bg["stand"].copy()
    r = random.Random(26); g = Image.new("RGBA", (W, H), (126, 176, 222, 255)); d = ImageDraw.Draw(g)
    d.rectangle([0, 0, W, 260], fill=(150, 196, 232))
    shirts = [(242, 194, 0), (30, 107, 58), (240, 240, 235), (20, 20, 28), (201, 180, 138), (200, 60, 60), (60, 110, 170), (230, 140, 60)]
    skins = [(238, 200, 170), (205, 150, 110), (150, 100, 70), (240, 180, 150)]
    for row in range(14):
        y0 = 260 + row * 96; d.rectangle([0, y0 + 70, W, y0 + 96], fill=(150, 150, 158)); d.rectangle([0, y0 + 70, W, y0 + 74], fill=(178, 178, 186))
        x = -r.randint(0, 40)
        while x < W:
            c = r.choice(shirts); s = r.choice(skins)
            d.rectangle([x, y0 + 34, x + 40, y0 + 72], fill=c); d.rectangle([x + 10, y0 + 6, x + 30, y0 + 32], fill=s)
            if r.random() < 0.3: d.rectangle([x + 6, y0, x + 34, y0 + 10], fill=r.choice([(240, 230, 200), (242, 194, 0), (30, 30, 30)]))
            x += r.randint(54, 76)
    d.rectangle([0, 1250, W, 1290], fill=(70, 70, 80)); d.rectangle([0, 1290, W, H], fill=(110, 110, 120))   # rail and the concourse in front
    img = Image.blend(g.convert("RGB"), Image.new("RGB", (W, H), (96, 120, 150)), 0.5).convert("RGBA")
    _bg["stand"] = img; return img.copy()
def room(tv=None):
    if "room" not in _bg:
        g = Image.new("RGBA", (W, H), (232, 214, 176, 255)); d = ImageDraw.Draw(g)
        for x in range(0, W, 90): d.rectangle([x, 0, x + 44, 1180], fill=(226, 206, 166))      # wallpaper stripes
        d.rectangle([0, 1180, W, H], fill=(166, 120, 78))
        for y in range(1180, H, 60): d.rectangle([0, y, W, y + 4], fill=(140, 98, 60))         # floorboards
        d.rectangle([640, 250, 980, 560], fill=(250, 250, 250)); d.rectangle([656, 266, 964, 544], fill=(140, 200, 240))   # window
        d.rectangle([806, 266, 814, 544], fill=(250, 250, 250)); d.rectangle([656, 400, 964, 408], fill=(250, 250, 250))
        d.rectangle([80, 760, 1000, 980], fill=(54, 98, 70)); d.rectangle([80, 760, 1000, 780], fill=(70, 120, 88))   # couch back
        _bg["room"] = g
    g = _bg["room"].copy()
    d = ImageDraw.Draw(g)
    d.rectangle([90, 200, 530, 560], fill=(24, 24, 30))     # the TV on the wall
    if tv is not None:
        t = tv.convert("RGB").crop((0, 0, 1080, 1300)).resize((400, 320), Image.NEAREST); g.paste(t, (110, 220))
    else: d.rectangle([110, 220, 510, 540], fill=(40, 44, 54))
    d.rectangle([290, 560, 330, 600], fill=(24, 24, 30))
    return g
def couch_front(g):
    d = ImageDraw.Draw(g)
    d.rectangle([60, 1000, 1020, 1240], fill=(48, 88, 62)); d.rectangle([60, 1000, 1020, 1024], fill=(66, 116, 84))
    d.rectangle([40, 900, 140, 1240], fill=(44, 80, 56)); d.rectangle([940, 900, 1040, 1240], fill=(44, 80, 56))
    d.rectangle([70, 1240, 110, 1280], fill=(60, 40, 24)); d.rectangle([970, 1240, 1010, 1280], fill=(60, 40, 24))
def pav(g, x, y, s=2):
    d = ImageDraw.Draw(g); R = lambda a, b, c, e, col: d.rectangle([x + a * s, y + b * s, x + c * s, y + e * s], fill=col)
    R(-30, 12, 30, 17, (240, 240, 240))                                   # plate
    R(-22, -8, 22, 12, (250, 246, 232)); R(-18, -14, 18, -8, (250, 246, 232))   # meringue
    for dx, dy, c in ((-12, -19, (200, 30, 50)), (2, -20, (120, 60, 160)), (12, -17, (200, 30, 50)), (-3, -13, (250, 200, 60))): R(dx, dy, dx + 7, dy + 7, c)
# ---- timeline
class Video:
    def __init__(s, minw=0):
        s.segs = []          # (n, draw(k) -> RGB image, kind)
        s.texts = []         # (start, end, lines, cy): the one dialog box, drawn after the blends so boxes never ghost
        s.bubs = []          # (start, end, text, x, y, kw): speech bubbles, also drawn on top
        s.minw = minw
    def text(s, a, b, lines, cy=1400): s.texts.append((a, b, lines, cy))
    def bubble(s, a, b, t, x, y, **kw): s.bubs.append((a, b, t, x, y, kw))
    def overlay(s, g, i):
        g = g.convert("RGBA")
        for a, b, t, x, y, kw in s.bubs:
            if a <= i < b: E.paste(g, bubble(t, **kw), x, y, decor=True)
        for n, (a, b, ls, cy) in enumerate(s.texts):
            if a <= i < b:
                first = n == 0 and a == 0
                chars = None if first else len(ls[0][0]) + 2 * max(0, i - a - 1)
                E.paste(g, box(ls, chars=chars, minw=s.minw), W / 2, cy)
        return g.convert("RGB")
    def add(s, n, fn, kind="cut"): s.segs.append((n, fn, kind)); return sum(x[0] for x in s.segs) - n
    def game(s, frames, over=None):
        """frames: list of (clip, i); over(g, k) may draw on top"""
        def fn(k, fr=frames):
            g = E.fr(*fr[k]).convert("RGB")
            if over: g = over(g, k) or g
            return g
        return s.add(len(frames), fn, "game")
    @property
    def N(s): return sum(x[0] for x in s.segs)
    def frame(s, i):
        t = 0
        for j, (n, fn, _) in enumerate(s.segs):
            if i < t + n:
                k = i - t; g = fn(k)
                if j > 0 and k < TR // 2:
                    pn, pf, _ = s.segs[j - 1]; g = Image.blend(pf(pn - 1).convert("RGB"), g.convert("RGB"), 0.5 + (k + 1) / TR)
                if j + 1 < len(s.segs) and n - k <= TR // 2:
                    nn, nf, _ = s.segs[j + 1]; g = Image.blend(g.convert("RGB"), nf(0).convert("RGB"), (TR // 2 - (n - k) + 1) / TR)
                return s.overlay(g, i)
            t += n
        return s.overlay(s.segs[-1][1](s.segs[-1][0] - 1), i)
    def render(s, name, sfx=(), voice=(), seed=None, vol=0.7, sheet=False):
        if sheet:
            picks = list(range(0, s.N, 14)) + [s.N - 1]
            return E.sheet(s.N, s.frame, picks[:36], f"/tmp/{name}_sheet.png")
        path, info = short._music(name, seed)
        mix = E.Mix(s.N); E.music_bed(mix, path, s.N, vol=0.5 if voice else vol)
        for f, nm, gn in sfx:
            p = M.sfx(nm)
            if os.path.exists(p): mix.put(E.load_wav(p), f, gn * (0.7 if voice else 1))
        vmix = None
        if voice:
            vmix = E.Mix(s.N)
            for f, p in voice: vmix.put(E.load_wav(p), f, 1.0)
        out = f"/home/claude/pcc-social/videos/{name}.mp4"
        E.render(out, s.N, s.frame, mix, voice=vmix)
        import json; lay = out[:-4] + "-layout.json"; rep = json.load(open(lay))
        rep["hook"] = dict(text_on_frame0=True, voiced=bool(voice), seconds=round(s.N / 30, 1), music=info.get("name"), cutaways=True)
        json.dump(rep, open(lay, "w"), indent=1); return out
def wet(g, k, n=140, seed=7):
    """pixel rain over a cutaway: deterministic streaks falling with k, plus a grey wash"""
    g.alpha_composite(Image.new("RGBA", g.size, (60, 70, 90, 70)))
    d = ImageDraw.Draw(g); r = random.Random(seed)
    for _ in range(n):
        x0 = r.randint(-200, W); y0 = r.randint(0, H); sp = r.randint(40, 70)
        y = (y0 + k * sp) % (H + 100) - 50; x = x0 + int((y - y0) * 0.18)
        d.rectangle([x, y, x + 5, y + 34], fill=(200, 215, 235, 255))
def phone(im, w=420, bezel=18):
    """a pixel phone with the given frame on its screen (RGBA)"""
    sh = im.convert("RGB").resize((w, int(w * 16 / 9)), Image.NEAREST)
    W_, H_ = w + 2 * bezel, sh.height + 2 * bezel + 40
    p = Image.new("RGBA", (W_ + 12, H_ + 12), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    d.rectangle([12, 12, W_ + 11, H_ + 11], fill=(0, 0, 0, 120))
    d.rectangle([0, 0, W_ - 1, H_ - 1], fill=(24, 24, 30)); d.rectangle([4, 4, W_ - 5, H_ - 5], outline=(70, 70, 84), width=4)
    p.paste(sh, (bezel, bezel + 20)); d.rectangle([W_ // 2 - 30, 8, W_ // 2 + 30, 14], fill=(60, 60, 70))
    return p
def card(g0, k, head="PLAY IT FREE", sub="IN YOUR BROWSER OR ON IPHONE", foot="FREE ON THE APP STORE"):
    from PIL import ImageFilter
    g = Image.blend(g0.convert("RGB").filter(ImageFilter.GaussianBlur(8)), Image.new("RGB", (W, H), (12, 10, 18)), 0.45)
    c = E.cta_card(head, sub, "pixelcricketclub.com", foot, reveal=1 + k // 9, sub_px=46, foot_px=46)
    E.paste(g, c, W / 2, 900, decor=True); return g
def covers(k):
    """a pixel ground under rain with the covers on (our drawing of the real-world side, not gameplay)"""
    g = Image.new("RGBA", (W, H), (88, 110, 140, 255)); d = ImageDraw.Draw(g)
    d.rectangle([0, 0, W, 300], fill=(120, 136, 160))
    r = random.Random(5)
    for row in range(5):                                     # a strip of stand and crowd
        y0 = 300 + row * 46; d.rectangle([0, y0, W, y0 + 46], fill=(96, 100, 116))
        for x in range(-10, W, 34): d.rectangle([x, y0 + 10, x + 22, y0 + 40], fill=r.choice([(160, 70, 60), (60, 90, 140), (200, 170, 60), (70, 120, 80), (200, 200, 200)]))
    d.rectangle([0, 530, W, H], fill=(62, 112, 66))
    for y in range(530, H, 70): d.rectangle([0, y, W, y + 34], fill=(68, 120, 72))
    d.polygon([(380, 600), (700, 600), (820, 1500), (260, 1500)], fill=(226, 226, 222))      # the covers on the square
    for i in range(6):
        y = 600 + i * 150; d.line([(380 - (y - 600) * 0.133, y), (700 + (y - 600) * 0.133, y)], fill=(190, 190, 190), width=6)
    for x in (520, 560): d.line([(x, 600), (x + (x - 540) * 0.5, 1500)], fill=(200, 200, 200), width=4)
    wet(g, k, n=220); return g
