# 23 Dec (Michael: "maybe we do a cover card before showing clips animating the text"). A full-screen cover built from
# the game's banner art (PCC_Banner_Original.png, cropped at 1:1 so the pixels stay crisp), with the title animated in:
# VERSION 1.1 drops in letter by letter, then THE BOWLING AND / FIELDING UPDATE slide in from the sides.
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import edit as E
from PIL import Image, ImageDraw, ImageFont
W, H = E.W, E.H
CREAM, GOLD, INK = (246, 238, 214), (242, 196, 64), (20, 18, 28)
ban = Image.open("/home/claude/pcc-social/rig/days/2026-12-23-v11/banner.png").convert("RGB").crop((60, 0, 1140, 572))   # above the bat and kit bag
BY = 600
def base():
    g = Image.new("RGB", (W, H), ban.getpixel((10, 2)))
    g.paste(ban, (0, BY))
    strip = ban.crop((0, 524, W, 572))                 # plain mown grass, repeated down
    y = BY + 572
    while y < H: g.paste(strip, (0, y)); y += 48
    return g
BASE = base()
F = lambda s: ImageFont.truetype(E.PX, s)
def text_img(t, size, col, outline=8):
    f = F(size); w = int(f.getlength(t)) + 2 * outline + 12; h = int(size * 1.25) + 2 * outline + 12
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for dx in range(-outline, outline + 1, 2):
        for dy in range(-outline, outline + 1, 2):
            d.text((outline + 6 + dx, outline + dy), t, font=f, fill=INK + (255,))
    d.text((outline + 6 + 6, outline + 6), t, font=f, fill=INK + (255,))          # hard drop shadow
    d.text((outline + 6, outline), t, font=f, fill=col + (255,))
    return im
LET = []      # VERSION 1.1, letter by letter (each its own image so it can drop in)
f150 = F(150); x = 0
WORD = "VERSION 1.1"; total = f150.getlength(WORD)
for i, ch in enumerate(WORD):
    if ch != " ":
        LET.append((text_img(ch, 150, GOLD if i >= 8 else CREAM), f150.getlength(WORD[:i])))
X0 = (W - total) / 2 - 14
SUB1, SUB2 = text_img("THE BOWLING AND", 86, CREAM, 6), text_img("FIELDING UPDATE", 86, CREAM, 6)
def ease(t): t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3
def frame(k, n=84):
    g = BASE.copy().convert("RGBA")
    # VERSION 1.1: a letter every 2 frames from frame 4, each falling from above with a small bounce
    for j, (im, dx) in enumerate(LET):
        t = (k - 4 - 2 * j) / 8.0
        if t <= 0: continue
        y = 300 - (1 - ease(t)) * 420 + (6 * (1 - min(1, (t - 1) / 0.5)) if 1 < t < 1.5 else 0)
        g.alpha_composite(im, (int(X0 + dx), int(y)))
    # the two lines slide in from the left and the right
    for sub, y, side, start in ((SUB1, 1330, -1, 30), (SUB2, 1440, 1, 36)):
        t = ease((k - start) / 9.0)
        if t <= 0: continue
        x = (W - sub.width) / 2 + side * (1 - t) * W
        g.alpha_composite(sub, (int(x), y))
    return g.convert("RGB")
if __name__ == "__main__":
    for k in (6, 14, 26, 40, 80): frame(k).resize((360, 640)).save(f"/tmp/claude-0/-home-claude/f695d211-73ab-5e90-a3f9-c02bff5b6f3d/scratchpad/cov{k}.png")
