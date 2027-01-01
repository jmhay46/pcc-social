# A: "Same ball. Two timings." Split screen: the same seeded first ball (m1392), top swung early (BOWLED), bottom swung on time (SIX).
import sys, os
sys.path.insert(0, "/home/claude/pcc-social/rig")
from PIL import Image, ImageDraw
from pcc_rig import edit as E, music as M, style as S
OUT = "/home/claude/pcc-social/videos/"; CX = E.W / 2
name = "2026-12-11-a-same-ball"; fmt = "split screen (two takes side by side)"
PREV = os.environ.get("PREVIEW")
st = {"transition": "none", "ending": os.environ.get("END", "stamp")} if PREV else {"transition": "none", "ending": "stamp"}   # style.pick logged in render 1
CREAM = (250, 246, 232); BG = (24, 26, 40)
TOP, BOT = "sp_early", "sp_six"
# timeline (output frames): hook ramp 15->80 in 45, ball 80->96 real (16), then top runs on real time, bottom ramps the flight 96->184 in 72, SIX 184->259
N_HOOK, N_FLY = 36, 76
hook = S.ramp(TOP, 35, 80, N_HOOK, hold_start=0.0, hold_end=0.3)
ball = [(None, 80 + k) for k in range(16)]
top_src = [h[1] for h in hook] + [80 + k for k in range(16)]
bot_src = list(top_src)
fly = S.ramp(BOT, 96, 184, N_FLY, hold_start=0.1, hold_end=0.15)
bot_src += [f[1] for f in fly] + list(range(184, 214))
n_v = len(bot_src)
top_src += [min(173, 96 + k) for k in range(n_v - len(top_src))]
end = S.ENDINGS[st["ending"]](cta="COULD YOU TIME IT?")
if st["ending"] == "stamp":
    end.play = E.pill("PLAY FREE", 120, minw=end.url.width - 24)   # QA round 3: stacked boxes one width
    end.n = 150
    def _stamp(k, last, s=end):   # staged about 0.8 s apart (script review: no 3 s static stamp)
        from PIL import ImageEnhance
        im = ImageEnhance.Brightness(last).enhance(1 - 0.6 * min(1, k / 8))
        y = 640
        if k >= 2: E.paste(im, s.cta, E.W / 2, y - 122 - 40 - s.cta.height / 2, E.pop(k - 2))
        if k >= 35: E.paste(im, s.icon, E.W / 2, y + int(__import__('math').sin(k * 0.15) * 5), E.pop(k - 35), decor=True)
        if k >= 70: E.paste(im, s.play, E.W / 2, y + 250, E.pop(k - 70))
        if k >= 106: E.paste(im, s.url, E.W / 2, y + 400, E.pop(k - 106))
        return im
    end.frame = _stamp
def pane(clip, i, field):
    im = E.fr(clip, i)
    if field:   # the game's overhead view: shot panel + field
        c = im.crop((0, 250, 1080, 1490)); s = 860 / 1240
        return c.resize((int(1080 * s), 860), Image.BILINEAR)
    else:
        c = im.crop((0, 0, 1080, 1080)); s = 960 / 1080
    return c.resize((int(1080 * s), 960), Image.BILINEAR)
sb, ea, pf = E.pill("SAME BALL.", 72), E.pill("EARLY", 72, bg=CREAM, minw=330), E.pill("PERFECT", 72, bg=CREAM, minw=330)
def gameframe(j, labels=True):
    im = Image.new("RGB", (E.W, E.H), BG)
    t = pane(TOP, top_src[j], False); im.paste(t, ((E.W - t.width) // 2, 0))
    bi = bot_src[j]; b = pane(BOT, bi, bi >= 96); im.paste(b, ((E.W - b.width) // 2, 960 if bi < 96 else 1060))
    ImageDraw.Draw(im).rectangle([0, 954, E.W, 966], fill=E.GOLD)
    L = N_HOOK + 12   # labels pop on at the swing (QA round 1: they gave it away from frame 1)
    if not labels: return im   # the stamp dims a clean frame (QA round 2: half-covered labels)
    if j < L: E.paste(im, sb, CX, 292, E.pop(j))   # clear of the scoreboard; gone when EARLY pops on (QA round 2)
    if j >= L: E.paste(im, ea, CX, 380, E.pop(j - L))
    if j < N_HOOK + 16:
        if j >= L: E.paste(im, pf, CX, 1290, E.pop(j - L))
    else:   # the bottom half switches to the game's overhead view: the label sits on its shot panel
        E.paste(im, pf, CX, 1012)
    return im
cache = {}
def draw(i):
    if i < n_v: return gameframe(i)
    if "l" not in cache: cache["l"] = gameframe(n_v - 1, labels=False)
    return end.frame(i - n_v, cache["l"])
n = n_v + end.n
os.makedirs("/tmp/run", exist_ok=True)
E.sheet(n, draw, list(range(0, n, max(1, n // 17)))[:17] + [n - 1], f"/tmp/run/{name}-preview.png")
if PREV: print("preview", st, n, n / 30); sys.exit()
mix = E.Mix(n)
track, info = M.game_tracks()["game-08"]["path"], {"name": "game-08"}   # picked by music.pick() in render 2 (logged)
E.music_bed(mix, track, n, vol=0.55)
for a_, s in [(N_HOOK + 14, "bat"), (N_HOOK + 17, "stumps"), (N_HOOK + 16 + N_FLY, "six"), (N_HOOK + 18 + N_FLY, "cheer")]: mix.put(E.load_wav(M.sfx(s)), a_, 0.6)
E.render(OUT + name + ".mp4", n, draw, mix)
print("STYLE", st, "TRACK", info["name"], "frames", n, n / 30)
