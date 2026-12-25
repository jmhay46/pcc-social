# 21 Dec: "Now on the App Store" video from Michael's own iPhone screen recording (20 Dec 14:30):
# App Store listing -> download (sped up 2x) -> Open -> title -> Jump Right In setup -> the chase -> first ball
# (late cut, caught at third man) -> YOU'RE OUT -> end card (launch video: cta_card, per 18 Dec learnings).
# v2 (QA round 1): bigger dialog text, download 3x, the box steps from its last message instead of re-opening, end card 'BEAT MY DUCK' makes the first-ball duck the joke.
# Frames: /tmp/rig/clips/apprec (30 fps, scaled, status bar cropped, developer name painted out), made by prep below.
# Skipped from the recording: Control Centre, black launch, Game Mode banner, share-stats prompt, v1.0 letter,
# "New to batting?" prompt, field-placement card, take guard, new-bowler note.
import sys, os, subprocess
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import edit as E, music as M
from PIL import Image
SRC = "/root/.claude/uploads/9c5b8e08-c073-52c2-87db-4a9def5353d1/6e20d7b5-ScreenRecording_12-20-2026_2-30-59pm_1.mp4"
CL = "/tmp/rig/clips/apprec"; NAME = "2026-12-21-app-store"; OUT = "/home/claude/pcc-social/videos/" + NAME + ".mp4"
CX = E.W / 2; INK = E.INK; GREEN = (20, 120, 60); GOLD = (232, 182, 40); TR = 8

def prep():
    os.makedirs(CL, exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-vf",
        "fps=30,scale=1080:2335,crop=1080:2060:0:150,scale=1007:1920,pad=1080:1920:36:0,fillborders=left=36:right=37:mode=smear",
        "-q:v", "3", "-start_number", "0", CL + "/f%04d.jpg"], check=True)
    # Michael's real name is the developer name on the listing: replace it with the page's own white (not blur)
    for i in range(0, 204):
        p = f"{CL}/f{i:04d}.jpg"; im = Image.open(p).convert("RGB")
        bg = im.getpixel((560, 712)); Image.Image.paste(im, bg, (640, 680, 880, 745)); im.save(p, quality=95)

def img(i): return Image.open(f"{CL}/f{int(i):04d}.jpg").convert("RGB")
def rng(a, b, step=1.0):
    out = []; x = a
    while x < b: out.append(int(x)); x += step
    return out

# segments: (frames, box) ; box None = no dialog (game's own text reads there)
S1 = ("PIXEL CRICKET CLUB", 60, INK), ("IS ON THE APP STORE", 54, GREEN)
S2 = ("FIRST BALL ON IPHONE", 60, INK), ("NEED 100 OFF 78", 54, GREEN)
SEGS = [(rng(34, 168, 3.0) + rng(168, 180), S1, 1350),   # listing, download sped up 2x, then Open
        (rng(436, 450), None, 0),                         # title
        (rng(495, 529), None, 0),                         # Jump Right In: 10 minutes, Play
        (rng(538, 567), None, 0),                         # the chase: need 100 off 78
        (rng(615, 660, 2.5) + rng(660, 690), S2, 1390),  # batting view, wait sped up, delivery real speed
        (rng(690, 765, 1.5) + rng(765, 812), None, 0),   # field view: late cut, running, CAUGHT at third man
        (rng(851, 868), None, 0)]                         # YOU'RE OUT
CARD_N = 80
flat = []; starts = []
for fr_, box, y in SEGS:
    starts.append(len(flat)); flat += [(f, box, y) for f in fr_]
END = len(flat); N = END + CARD_N
CARD = [E.cta_card("BEAT MY DUCK", "PIXEL CRICKET CLUB IS ON IPHONE", "APP STORE", "FREE. PLAYS OFFLINE TOO.", head_col=GREEN, reveal=r, sub_px=40) for r in range(5)]

def seg_of(i): return max(k for k, s in enumerate(starts) if s <= i)
def draw(i):
    if i >= END:
        g = img(flat[-1][0]); k = i - END
        g = Image.blend(g, Image.new("RGB", g.size, (12, 10, 18)), [0.2, 0.38, 0.52, 0.6][min(k, 3)])
        if k < 4:
            t = [0.3, 0.62, 0.86, 1.0][k]; c = CARD[1]
            o = c.resize((max(1, int(c.width * t)), max(1, int(c.height * (0.5 + 0.5 * t)))), Image.NEAREST)
        else: o = CARD[min(4, 2 + (k - 4) // 6)]
        E.paste(g, o, CX, 900); return g
    f, box, y = flat[i]; g = img(f); si = seg_of(i); k = i - starts[si]
    if si > 0 and k < TR // 2:                                   # 8-frame soft blend across each cut
        g = Image.blend(img(flat[starts[si] - 1][0]), g, 0.5 + (k + 1) / TR)
    nxt = starts[si + 1] if si + 1 < len(starts) else END
    if nxt < END and nxt - i <= TR // 2:
        g = Image.blend(g, img(flat[nxt][0]), (TR // 2 - (nxt - i) + 1) / TR)
    if box:
        a = min(1.0, (nxt - i) / 5) if nxt - i <= 5 else 1.0      # fades out over the blend into a screen with no box
        prev = next((list(b) for _, b, _ in reversed(flat[:starts[si]]) if b and b != box), None)   # box comes back stepping from the last message, never re-opens
        o = E.dialog(prev, list(box), k, pad=16)
        layer = Image.new("RGBA", g.size, (0, 0, 0, 0)); E.paste(layer, o, CX, y)
        if a < 1: layer.putalpha(layer.getchannel("A").point(lambda v: int(v * a)))
        g = g.convert("RGBA"); g.alpha_composite(layer); g = g.convert("RGB")
    return g

if __name__ == "__main__":
    if "prep" in sys.argv: prep(); sys.exit()
    print(N, N / 30, starts)
    if "s" in sys.argv:
        E.sheet(N, draw, sorted(set([0, 10, 20, 30, 45, 60] + [s + 6 for s in starts] + [END + 3, END + 20, N - 2])), "/tmp/apprec/sheet_edit.png"); sys.exit()
    path, info = M.chiptune(211232); print("music", info)   # 155 bpm mixolydian; logged by hand in stats/music-used.csv (pick() gave 145 bpm)
    mix = E.Mix(N); E.music_bed(mix, path, N, vol=0.7)
    for f, nm, gn in [(starts[5] - 2, "bat", 0.25), (starts[5] + 72, "groan", 0.3)]:
        p = M.sfx(nm)
        if os.path.exists(p): mix.put(E.load_wav(p), f, gn)
    E.render(OUT, N, draw, mix)
