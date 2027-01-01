# 26 Dec 2026 C: "Every Boxing Day crowd" (POV list, cover card + end card). Three consecutive real balls
# (scenes/bd26-crowd.json: left alone, forward defence, six over point). Part of Michael's A/B/C test.
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import short, edit as E
from PIL import Image, ImageFilter
S = "bd26-crowd"
_BG = None
def card(k):
    global _BG
    if _BG is None:
        g0 = Image.open(f"/tmp/rig/clips/{S}-b3/f0200.jpg").convert("RGB").resize((E.W, E.H)).filter(ImageFilter.GaussianBlur(9))
        _BG = Image.blend(g0, Image.new("RGB", g0.size, (12, 10, 18)), 0.5)
    g = _BG.copy()
    c = E.cta_card("TAG YOUR CROWD", "WHICH ONE ARE YOU?", "pixelcricketclub.com", "FREE. NO DOWNLOAD. PHONE OR LAPTOP.", reveal=1 + k // 9, sub_px=50)
    E.paste(g, c, E.W / 2, 900, decor=True); return g
SPEC = dict(name="2026-12-26-c-crowd",
    beats=[dict(clip=f"{S}-b1", pre=30, hold=14, cy=1380, lines=[("EVERY BOXING DAY CROWD:", 50, "ink"), ("THE DAD YELLING", 56, "green"), ("\"JUST HIT IT!\"", 56, "green")]),
           dict(clip=f"{S}-b2", pre=49, hold=10, flight=24, lines=[("THE AUNTIE", 58, "ink"), ("ONLY HERE FOR LUNCH", 54, "green")]),
           dict(clip=f"{S}-b3", pre=44, hold=26, flight=40, lines=[("AND THE KID", 58, "ink"), ("ONLY HERE FOR A SIX", 54, "green")])],
    card=card, card_frames=75, music_seed=261222)
if __name__ == "__main__":
    print(short.build(SPEC, sheet=len(sys.argv) > 1))
