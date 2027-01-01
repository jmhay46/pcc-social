# 28 Dec: the back of the house (our pixel drawing, a cutaway like 26 Dec room()), Mum in the doorway.
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig"); sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-26")
import comp as C
from PIL import Image, ImageDraw
W, H = C.W, C.H
_bg = {}
def house():
    if "h" in _bg: return _bg["h"].copy()
    g = Image.new("RGBA", (W, H), (150, 200, 236, 255)); d = ImageDraw.Draw(g)
    d.rectangle([0, 0, W, 160], fill=(170, 212, 240))
    d.rectangle([0, 150, W, 1250], fill=(226, 214, 186))                       # weatherboards
    for y in range(150, 1250, 44): d.rectangle([0, y, W, y + 5], fill=(196, 182, 150))
    d.rectangle([0, 120, W, 160], fill=(120, 60, 50))                          # gutter / roof edge
    d.rectangle([300, 420, 780, 1250], fill=(90, 60, 40))                      # door frame
    d.rectangle([320, 440, 760, 1250], fill=(52, 40, 34))                      # open doorway, dark inside
    d.rectangle([330, 450, 750, 1240], outline=(140, 140, 140), width=6)       # fly screen frame
    for x in (60, 820):                                                        # windows
        d.rectangle([x, 380, x + 200, 640], fill=(250, 250, 250)); d.rectangle([x + 14, 394, x + 186, 626], fill=(150, 200, 236))
        d.rectangle([x + 96, 394, x + 104, 626], fill=(250, 250, 250))
    d.rectangle([0, 1250, W, 1300], fill=(150, 140, 120))                      # step / path
    d.rectangle([0, 1300, W, H], fill=(84, 150, 70))                           # lawn
    for y in range(1300, H, 64): d.rectangle([0, y, W, y + 30], fill=(92, 160, 76))
    # the backyard wicket: a green wheelie bin with chalk stumps, a bat leaning on it, a tennis ball
    bx, by = 860, 1004
    d.rectangle([bx, by, bx + 170, by + 250], fill=(46, 110, 64)); d.rectangle([bx - 10, by - 24, bx + 180, by + 4], fill=(36, 92, 52))
    d.rectangle([bx + 10, by + 250, bx + 44, by + 284], fill=(30, 30, 34)); d.rectangle([bx + 126, by + 250, bx + 160, by + 284], fill=(30, 30, 34))
    for sx in (bx + 40, bx + 80, bx + 120): d.rectangle([sx, by + 70, sx + 10, by + 230], fill=(244, 244, 240))
    d.rectangle([bx + 36, by + 62, bx + 134, by + 70], fill=(244, 244, 240))
    d.polygon([(bx - 70, by + 270), (bx - 40, by + 276), (bx + 6, by + 60), (bx - 18, by + 54)], fill=(222, 190, 130))   # blade
    d.rectangle([bx - 14, by - 10, bx + 4, by + 58], fill=(40, 40, 46))                                                # handle grip
    d.rectangle([bx - 130, by + 250, bx - 100, by + 280], fill=(214, 236, 60))                                         # tennis ball
    _bg["h"] = g; return g.copy()
def mum(k, j=1, sc=2.3):
    g = house(); C.put(g, C.spr("mum", j, k, sc), 470, 1262, sc); return g.convert("RGB")
if __name__ == "__main__":
    mum(0).save("/tmp/rig/mum_preview.png")
