"""The designed end card: game icon, PLAY FREE, what you can do (bat, bowl, career, story), the web address,
cheering story characters as stickers, pixel fireworks and confetti over a sunset sunburst.

    from pcc_rig import endcard
    card = endcard.EndCard(cta="Tag a mate who'd do this")   # cta is optional, one short line
    im = card.frame(k)              # k = frames since the card started (about 90 frames = 3 s is right)

When style.pick() chooses the "card" ending (not every video has one), use it as the last 2.5 to 3.5 s:
    E.wipe(last_gameplay_frame, card.frame(k), (k + 1) / 12)  for the first 12 frames, then card.frame(k).

Characters are drawn by the game itself (its drawChar() and story cast CHARS, dev build), saved once per session
to /tmp/rig/stickers/. All text is centred and inside the safe area (checked by edit.paste like any other text).
No flashes: fireworks are small pixel bursts, nothing lights up the whole frame.
"""
import asyncio, base64, math, os, random
import numpy as np
from PIL import Image, ImageDraw
from . import edit as E

STK = os.environ.get("PCC_STICKERS", "/tmp/rig/stickers/")
ICON = os.path.join(os.environ.get("PCC_PUBLIC", "/home/claude/pcc-dev/public/"), "icon-512.png")
CAST = ["greg", "lachy", "kim", "you", "mum"]
PX = 6                                   # background drawn at 1/6 size, scaled up: chunky pixels
COLS = [E.GOLD, E.RED, (110, 210, 255), (120, 220, 120), (255, 140, 200), (255, 255, 255)]

_JS = """(a)=>{const c=document.createElement('canvas');c.width=300;c.height=420;const e=c.getContext('2d');e.imageSmoothingEnabled=false;
const o=ctx;ctx=e;try{drawChar(Object.assign({},CHARS[a.id]),150,410,a.sc,{t:0,pose:'cheer',face:a.face})}finally{ctx=o}
return c.toDataURL('image/png').split(',')[1]}"""


async def _render_stickers():
    from .record import async_playwright, boot, adv
    os.makedirs(STK, exist_ok=True)
    async with async_playwright() as p:
        b, pg, errs = await boot(p)
        await adv(pg, 500)
        for cid in CAST:
            d = await pg.evaluate(_JS, {"id": cid, "face": "laugh" if cid == "lachy" else "happy", "sc": 5})
            open(os.path.join(STK, f"{cid}.png"), "wb").write(base64.b64decode(d))
        await b.close()


def sticker(cid, h=430):
    """A game character, cheering, with a white sticker outline. Rendered from the dev build once, then cached."""
    path = os.path.join(STK, f"{cid}.png")
    if not os.path.exists(path):
        asyncio.run(_render_stickers())
    im = Image.open(path).convert("RGBA")
    im = im.crop(im.getbbox())
    a = np.array(im.split()[-1]) > 0
    o = 3                                                     # outline, in source pixels
    m = np.zeros((a.shape[0] + 2 * o, a.shape[1] + 2 * o), bool)
    for dy in range(-o, o + 1):
        for dx in range(-o, o + 1):
            if dx * dx + dy * dy <= o * o + 1:
                m[o + dy:o + dy + a.shape[0], o + dx:o + dx + a.shape[1]] |= a
    out = Image.new("RGBA", m.shape[::-1], (0, 0, 0, 0))
    out.paste(Image.new("RGBA", out.size, (255, 255, 255, 255)), (0, 0), Image.fromarray((m * 255).astype("uint8")))
    out.alpha_composite(im, (o, o))
    s = h / out.height
    return out.resize((max(1, int(out.width * s)), h), Image.NEAREST)


class EndCard:
    def __init__(s, cta=None, cast=("greg", "lachy", "kim"), seed=7):
        r = random.Random(seed)
        s.cta = E.caption(cta, 56) if cta else None
        s.title = E.ptxt("PLAY FREE NOW!", 118, E.WHITE, shadow=10)
        s.icon = Image.open(ICON).convert("RGBA").resize((256, 256), Image.NEAREST)
        chips = [("BAT. BOWL. BE THE HERO.", E.GOLD), ("START YOUR CAREER", (120, 210, 120)), ("PLAY THE STORY", (110, 210, 255))]
        cw = max(E.pill(t, 62).width for t, _ in chips) - 24            # one width for all three
        s.chips = [E.pill(t, 62, bg=c, minw=cw) for t, c in chips]
        s.url = E.pill("PIXELCRICKETCLUB.COM", 70, bg=(250, 246, 232))
        s.small = E.ptxt("FREE ON PHONE OR PC", 46, E.GOLD, shadow=6)
        s.stk = [sticker(c, h) for c, h in zip(cast, (470, 420, 470))]
        s.bw, s.bh = E.W // PX, E.H // PX
        s.conf = [(r.uniform(0, s.bw), r.uniform(-s.bh, s.bh), r.uniform(0.6, 1.6), r.choice(COLS), r.choice((1, 1, 2)))
                  for _ in range(140)]
        s.fw = [(r.uniform(20, s.bw - 20), r.uniform(25, s.bh * 0.55), r.randint(0, 70), r.choice(COLS)) for _ in range(9)]

    def _bg(s, k):
        bw, bh = s.bw, s.bh
        y = np.linspace(0, 1, bh)[:, None]
        top, mid, low = np.array([46, 26, 72]), np.array([150, 60, 110]), np.array([250, 150, 60])
        col = np.where(y < 0.55, top + (mid - top) * (y / 0.55), mid + (low - mid) * ((y - 0.55) / 0.45))
        img = np.repeat(col[:, None, :], bw, axis=1).reshape(bh, bw, 3)
        # slow sunburst from the horizon
        cx, cy = bw / 2, bh * 0.86
        X, Y = np.meshgrid(np.arange(bw), np.arange(bh))
        ang = np.arctan2(Y - cy, X - cx) + k * 0.004
        ray = (np.floor((ang / (2 * math.pi)) * 28) % 2 == 0) & (Y < cy)
        img = np.where(ray[..., None], img * 0.86 + np.array([255, 200, 120]) * 0.14, img)
        im = Image.fromarray(img.astype("uint8"), "RGB")
        d = ImageDraw.Draw(im)
        # stands and grass at the bottom
        d.rectangle([0, int(bh * 0.86), bw, int(bh * 0.88)], fill=(60, 40, 70))
        for x in range(0, bw, 3):
            d.rectangle([x, int(bh * 0.88), x + 1, int(bh * 0.88) + 1], fill=COLS[(x // 3) % len(COLS)])
        d.rectangle([0, int(bh * 0.89), bw, bh], fill=(72, 140, 64))
        for x in range(0, bw, 8):
            d.rectangle([x, int(bh * 0.89), x + 3, bh], fill=(82, 152, 72))
        # fireworks: rings of pixels that grow and fade (small, never a full-frame flash)
        for fx, fy, t0, c in s.fw:
            t = (k - t0) % 80
            if t < 34:
                rad = 3 + t * 1.25
                for j in range(20):
                    a = j / 20 * 2 * math.pi
                    for q in (1.0, 0.7):
                        px, py = fx + math.cos(a) * rad * q, fy + math.sin(a) * rad * q + t * t * 0.004
                        if t < 26 or j % 2:
                            sz = 2 if t < 14 else 1
                            d.rectangle([int(px), int(py), int(px) + sz - 1, int(py) + sz - 1], fill=c if q == 1 else (255, 255, 255))
        # confetti falling
        for x0, y0, v, c, sz in s.conf:
            yy = (y0 + k * v) % (bh + 20) - 10
            xx = x0 + math.sin(k * 0.08 + y0) * 2
            d.rectangle([int(xx), int(yy), int(xx) + sz - 1, int(yy) + sz - 1], fill=c)
        return im.resize((E.W, E.H), Image.NEAREST)

    def frame(s, k):
        im = s._bg(k)
        cx = E.W / 2
        def pop(k0):
            return E.pop(k - k0) if k >= k0 else None
        if (p := pop(0)): E.paste(im, s.title, cx, 255, p)
        if (p := pop(4)):
            bob = int(round(math.sin(k * 0.12) * 6))
            sc = p if p != 1.0 else 1.0
            ic = s.icon if sc == 1.0 else s.icon.resize((int(256 * sc), int(256 * sc)), Image.NEAREST)
            sh = Image.new("RGBA", (ic.width + 24, ic.height + 24), (0, 0, 0, 0))
            ImageDraw.Draw(sh).rounded_rectangle([0, 0, sh.width - 1, sh.height - 1], 40, fill=(250, 246, 232, 255))
            sh.alpha_composite(ic, (12, 12))
            E.paste(im, sh, cx, 495 + bob, 1.0, decor=True)     # the icon is a picture, centred by construction
        y = 700
        if s.cta is not None:
            y += s.cta.height / 2
            if (p := pop(8)): E.paste(im, s.cta, cx, y, p)
            y += s.cta.height / 2 + 30
        y += 52
        for j, c in enumerate(s.chips):
            if (p := pop(10 + 4 * j)): E.paste(im, c, cx, y + j * 112, p)
        y += 2 * 112 + 140
        if (p := pop(24)): E.paste(im, s.url, cx, y, p)
        if (p := pop(28)): E.paste(im, s.small, cx, y + 100, p)
        # stickers stand along the bottom (decoration, under TikTok's caption area is fine)
        xs = (190, 540, 890)
        for j, (st, x) in enumerate(zip(s.stk, xs)):
            if k >= 6 + 3 * j:
                hop = abs(math.sin(k * 0.16 + j * 1.3)) * 22
                tilt = (-6, 0, 6)[j]
                st2 = st.rotate(tilt, Image.NEAREST, expand=True) if tilt else st
                E.paste(im, st2, x, E.H - st2.height / 2 + 30 - hop, 1.0, decor=True)
        return im
