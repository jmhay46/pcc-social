# 24 Dec 2026 (Sydney): "How to hit a six", a voiced how-to short. Michael: "a how to hit a six video, with AI voice".
# Three balls of one over, AUS v IND T20, scoreboard running on: an early loft is bowled (the game's own line:
# "Very early swing, missed the blade"), then the next batter lofts two sixes with Perfect timing: a cover drive, then a short ball hooked over the leg side
# (scene howto-six-d, the rig's new `aim`: the bat is slid to the ball through the game's own drag input).
# The marks are the only additions to the footage: the LOFT button shown pressed on the frame the rig swings,
# and a gold frame on the game's own shot panel (Near the middle, Timing: Perfect) while the ball is in the air.
# Scenes: rig/scenes/howto-six-{a,b,d}.json (c = the straight six of the first draft).   usage: python3 howto.py [s]     s = contact sheet only
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig")
from PIL import Image, ImageDraw
from pcc_rig import short, edit as E

LOFT = (569, 1624, 1040, 1877)      # the LOFT button in the 1080x1920 batting view
PANEL = (16, 248, 1064, 484)        # the shot panel in the field view
GOLD = (232, 182, 40)

def marks(swing):
    def fx(g, f, view):
        d = ImageDraw.Draw(g)
        if view == "bat" and swing - 1 <= f <= swing + 7:           # pressed: darker, with a cream outline
            x0, y0, x1, y1 = LOFT
            g.paste(Image.blend(g.crop(LOFT), Image.new("RGB", (x1 - x0, y1 - y0), E.INK), 0.3), (x0, y0))
            for k in range(10): d.rectangle((x0 - 14 + k, y0 - 14 + k, x1 + 14 - k, y1 + 14 - k), outline=(255, 248, 226))
        r, gg, b = g.getpixel((100, 1750))                          # yellow DRIVE button = the game is back in the batting view
        if view != "bat" and not (r > 200 and gg > 170 and b < 140):
            x0, y0, x1, y1 = PANEL
            for k in range(10): d.rectangle((x0 + k, y0 + k, x1 - k, y1 - k), outline=GOLD)
    return fx

SPEC = dict(name="howto-hit-a-six", out="library", tag=False,      # Michael, 24 Dec: no VOICED BY AI box on this one
    beats=[dict(clip="howto-six-a-b1", pre=49, hold=60, fx=marks(84), lines=[("HOW TO HIT A SIX", 62, "ink"), ("NOT LIKE THIS", 54, "red")],
                say="How to hit a six. Not like this.", say_after="Way too early. Off you go, mate."),
           dict(clip="howto-six-b-b1", pre=49, hold=50, fx=marks(91), lines=[("MIDDLE OF THE BAT", 58, "ink"), ("THEN TAP LOFT", 54, "green")],
                say="Middle of the bat. Tap loft.", say_after="Right on time. Six."),
           dict(clip="howto-six-d-b1", pre=49, hold=50, fx=marks(91), lines=[("SHORT BALL?", 62, "ink"), ("SLIDE THE BAT UP TO IT", 46, "green")],
                say="Short one? Slide the bat up to it.", say_after="Hooked for six.")],
    outro=[("MIDDLE. LOFT. ON TIME.", 54, "ink"), ("THAT'S THE WHOLE TRICK", 46, "green")],
    outro_say="Middle. Loft. On time. That's the whole trick.",
    outro_cy=1400,                  # the shot panel is on screen in this one, so the closing box stays in the dialog box's place
    music_seed=683554)

if __name__ == "__main__":
    print(short.build(SPEC, sheet=len(sys.argv) > 1))
