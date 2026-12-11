"""Editing: frames in, a 1080x1920 30 fps mp4 with mixed audio out.

Style rules (Michael): no flashes, zoom-blur or zoom "beat" pulses; no slow-mo unless the idea needs it; no smash
cuts inside a play (speed it up instead: style.ramp); vary transitions and endings (style.pick); large, clear
callouts; music from the first frame to the last.
"""
import functools, json, math, os, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, SR = 1080, 1920, 30, 44100
HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(os.path.dirname(HERE), "fonts")
PX = os.path.join(FONTS, "jersey15.woff2")      # the game's pixel font
FB = os.path.join(FONTS, "Inter-Bold.otf")       # TikTok-style caption boxes
FS = os.path.join(FONTS, "Inter-SemiBold.otf")
CLIPS = os.environ.get("PCC_CLIPS", "/tmp/rig/clips/")
GOLD, RED, INK, WHITE, BLUE = (242, 205, 85), (201, 60, 50), (20, 18, 28), (255, 255, 255), (110, 210, 255)

# TikTok/Reels covers these areas with its own buttons and caption: keep text out of them.
SAFE = dict(top=150, bottom=H - 420, left=60, right=W - 190)
# All text is centred on the frame (x = 540). The right-hand TikTok buttons start at SAFE["right"], so a
# centred box can be at most TEXT_W wide. caption() and pill() wrap to fit; paste() checks every overlay.
TEXT_W = 2 * (SAFE["right"] - W // 2)   # 700
LAYOUT = []   # problems found by paste(): off-centre or outside SAFE. render() writes them to <video>-layout.json
# No smash cuts (Michael, 8 Dec): inside one clip (one delivery), footage must run on continuously from the shot to
# the result. Speed it up (style.ramp) rather than cutting. While render() runs, fr() notes any jump forward of more
# than MAX_SPEED source frames between consecutive output frames of the same clip; render() writes them to the
# layout report and qa.py fails on them. Cutting between two different clips (two deliveries) is fine.
MAX_SPEED = 6
JUMPS = []
_RENDER = {"i": None, "seen": {}}


# ---------------------------------------------------------------- frames
def nframes(clip):
    return len([f for f in os.listdir(os.path.join(CLIPS, clip)) if f.endswith(".jpg")])


@functools.lru_cache(maxsize=96)
def _img(clip, i):
    i = max(0, min(int(i), nframes(clip) - 1))
    return Image.open(os.path.join(CLIPS, clip, f"f{i:04d}.jpg")).convert("RGB")


def fr(clip, i):
    """A copy of frame i of a clip (fractional i rounds down)."""
    o = _RENDER["i"]
    if o is not None:
        prev = _RENDER["seen"].get(clip)
        if prev and prev[0] == o - 1 and int(i) - prev[1] > MAX_SPEED:
            JUMPS.append((clip, prev[1], int(i), o))
        if not prev or prev[0] != o:
            _RENDER["seen"][clip] = (o, int(i))
    return _img(clip, int(i)).copy()


def meta(clip):
    return json.load(open(os.path.join(CLIPS, clip, "meta.json")))


def seq(clip, a, b, step=1.0):
    """[(clip, frame)] from a to b. step 1 = real time, 2 = twice as fast."""
    return [(clip, a + k * step) for k in range(int(round((b - a) / step)))]


def result_frame(clip):
    """First frame where the game showed its result message (meta from record_ball)."""
    m = meta(clip)
    return next((i for i, x in enumerate(m) if x and x[1]), len(m) - 1)


def zoom(im, z, cx, cy):
    """Smooth push-in on (cx, cy). Use slow eases only; no pulsing."""
    if z <= 1.001:
        return im
    w, h = W / z, H / z
    x, y = min(max(cx - w / 2, 0), W - w), min(max(cy - h / 2, 0), H - h)
    return im.resize((W, H), Image.BICUBIC, box=(x, y, x + w, y + h))


def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


_rng = np.random.default_rng(3)
_BS = 90
_ORD = np.array([[(x + y) / ((W // _BS) + (H // _BS + 1) - 2) * 0.75 + _rng.uniform(0, 0.25)
                  for x in range(W // _BS)] for y in range(H // _BS + 1)])


def wipe(a, b, t):
    """Pixel-block wipe from frame a to frame b, t from 0 to 1 (about 12 frames looks right)."""
    a = a.copy()
    d = ImageDraw.Draw(a)
    for y in range(_ORD.shape[0]):
        for x in range(_ORD.shape[1]):
            o = _ORD[y][x]
            box = (x * _BS, y * _BS, x * _BS + _BS, y * _BS + _BS)
            if o < t:
                a.paste(b.crop(box), box[:2])
            elif o < t + 0.12:
                d.rectangle([box[0], box[1], box[2] - 1, box[3] - 1], fill=GOLD if (x + y) % 2 else RED)
    return a


# ---------------------------------------------------------------- text
def _greedy(text, f, maxw):
    out, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if f.getlength(t) > maxw and cur:
            out.append(cur)
            cur = w
        else:
            cur = t
    return out + [cur]


def _wrap(text, f, maxw):
    """Wrap to the fewest lines that fit maxw, then balance them so lines are similar lengths:
    never one long line with a word left hanging underneath. Put "\n" in the text to choose the breaks
    yourself (e.g. "Your Test debut.\nFirst ball."); each line is still wrapped if it is too wide."""
    if "\n" in text:
        return [l for part in text.split("\n") for l in _wrap(part.strip(), f, maxw)]
    lines = _greedy(text, f, maxw)
    if len(lines) == 1:
        return lines
    lo, hi = max(f.getlength(w) for w in text.split()), maxw
    while hi - lo > 2:
        mid = (lo + hi) / 2
        if len(_greedy(text, f, mid)) <= len(lines):
            hi = mid
        else:
            lo = mid
    return _greedy(text, f, hi)


def caption(text, size=58, maxw=TEXT_W):
    """White rounded boxes with black text (the TikTok caption look). The whole box fits in maxw."""
    f = ImageFont.truetype(FB, size)
    lh, pad = int(size * 1.32), int(size * 0.42)
    lines = _wrap(text, f, maxw - 2 * pad)
    ws = [f.getlength(l) for l in lines]
    bw, bh = int(max(ws) + 2 * pad), lh * len(lines) + pad
    im = Image.new("RGBA", (bw, bh))
    d = ImageDraw.Draw(im)
    for i, w in enumerate(ws):
        x0 = (bw - w) / 2 - pad
        d.rounded_rectangle([x0, i * lh, x0 + w + 2 * pad, (i + 1) * lh + pad * 0.9], radius=int(size * 0.3), fill=WHITE)
    for i, (l, w) in enumerate(zip(lines, ws)):
        d.text(((bw - w) / 2, i * lh + pad * 0.45 + size * 0.08), l, font=f, fill=(18, 18, 18))
    return im


def pill(text, size=96, maxw=TEXT_W, fg=INK, bg=GOLD, minw=0):
    """Big pixel-font callout in a box with a hard drop shadow (game style). The whole box fits in maxw."""
    f = ImageFont.truetype(PX, size)
    lines = _wrap(text, f, maxw - 84)
    pad, lh = 30, int(size * 1.05)
    bw = max(int(minw), int(max(f.getlength(l) for l in lines) + 2 * pad))   # minw: make a stack of pills one width
    bh = lh * len(lines) + int(size * 0.45)
    # 12 px transparent margin on the left balances the shadow on the right, so the face of the box
    # (not box + shadow) is what sits on the centre line.
    im = Image.new("RGBA", (bw + 24, bh + 12), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([24, 12, bw + 23, bh + 11], fill=INK + (255,))
    d.rectangle([12, 0, bw + 11, bh - 1], fill=tuple(bg) + (255,))
    d.rectangle([12, 0, bw + 11, bh - 1], outline=INK + (255,), width=6)
    for i, l in enumerate(lines):
        d.text((12 + (bw - f.getlength(l)) / 2, int(size * 0.12) + i * lh), l, font=f, fill=fg)
    return im


def ptxt(text, size, fill=WHITE, shadow=10):
    """Pixel-font text with a hard shadow, no box."""
    f = ImageFont.truetype(PX, size)
    bb = f.getbbox(text)
    w, h = bb[2] - bb[0], bb[3] - bb[1]
    im = Image.new("RGBA", (w + shadow + 20, h + shadow + 20), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.text((10 - bb[0] + shadow, 10 - bb[1] + shadow), text, font=f, fill=INK + (255,))
    d.text((10 - bb[0], 10 - bb[1]), text, font=f, fill=fill)
    return im


def paste(frame, overlay, cx, cy, scale=1.0, decor=False):
    """Paste an RGBA overlay centred on (cx, cy). Text must be centred on the frame (cx = W/2) and inside
    SAFE; anything else is logged to LAYOUT and fails QA. decor=True skips the check (stickers, confetti)."""
    if not decor and scale == 1.0:
        x0, y0 = cx - overlay.width / 2, cy - overlay.height / 2
        x1, y1 = x0 + overlay.width, y0 + overlay.height
        why = []
        if abs(cx - W / 2) > 2: why.append(f"not centred (x={cx:.0f}, want {W // 2})")
        if x0 < SAFE["left"] - 13 or x1 > SAFE["right"] + 13: why.append(f"too wide ({overlay.width}px, max {TEXT_W})")
        if y0 < SAFE["top"] or y1 > SAFE["bottom"]: why.append(f"outside safe top/bottom (y {y0:.0f}-{y1:.0f})")
        if why:
            k = (overlay.width, overlay.height, round(cx), round(cy), "; ".join(why))
            if k not in LAYOUT: LAYOUT.append(k)
    if scale != 1:
        overlay = overlay.resize((max(1, int(overlay.width * scale)), max(1, int(overlay.height * scale))), Image.BICUBIC)
    frame.paste(overlay, (int(cx - overlay.width / 2), int(cy - overlay.height / 2)), overlay)
    return frame


def pop(k):
    """Scale for a callout appearing: 0.86 -> 1.02 -> 1.0 over 3 frames, then 1."""
    return [0.86, 0.95, 1.02, 1.0][min(k, 3)]


# ---------------------------------------------------------------- audio
def load_wav(path):
    """Any audio file -> mono float32 at SR, peak 1."""
    x = np.frombuffer(subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", path, "-f", "f32le",
                                               "-ac", "1", "-ar", str(SR), "-"]), np.float32).copy()
    return x / max(1e-9, np.abs(x).max())


class Mix:
    """Audio timeline in frames. put(sound, at_frame, gain)."""

    def __init__(s, nframes_):
        s.x = np.zeros(int(nframes_ / FPS * SR) + SR, np.float32)

    def put(s, y, at, g=1.0, fin=0.006, fout=0.006):
        y = np.asarray(y, np.float32).copy()
        a, b = int(fin * SR), int(fout * SR)
        if a and len(y) > a:
            y[:a] *= np.linspace(0, 1, a)
        if b and len(y) > b:
            y[-b:] *= np.linspace(1, 0, b)
        s0 = int(at / FPS * SR)
        e = min(len(s.x), s0 + len(y))
        if e > s0:
            s.x[s0:e] += y[: e - s0] * g


def music_bed(mix, track_path, nframes_, vol=0.6, start_sec=0.0, fade_out=0.6):
    """Lay a music track under the whole video, from frame 0 to the last frame (looped if short)."""
    m = load_wav(track_path)[int(start_sec * SR):]
    n = int(nframes_ / FPS * SR)
    m = np.resize(m, n)
    m[-int(fade_out * SR):] *= np.linspace(1, 0, int(fade_out * SR))
    mix.put(m, 0, vol, fin=0.002, fout=0.01)


# ---------------------------------------------------------------- render
# Michael (12 Dec): "audio for social media posting should never be piercing". Every render takes the edge off
# square-wave chiptune and sfx: a gentle low-pass and a cut to the 3-8 kHz "ear-piercing" band, before loudness.
SOFT = "lowpass=f=7000:p=2,highshelf=f=3200:g=-6,equalizer=f=4500:t=q:w=1.2:g=-4,"

def render(path, n, draw, mix, loudness=-14.0):
    """draw(i) -> PIL image for frame i. Writes an H.264/AAC mp4 at `path`, loudness-normalised."""
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    tmpv, tmpa = path + ".v.mp4", path + ".wav"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
                          "-pix_fmt", "yuv420p", tmpv], stdin=subprocess.PIPE)
    JUMPS.clear(); _RENDER["seen"] = {}
    for i in range(n):
        _RENDER["i"] = i
        p.stdin.write(draw(i).convert("RGB").resize((W, H)).tobytes())
    _RENDER["i"] = None
    p.stdin.close()
    assert p.wait() == 0
    x = mix.x[: int(n / FPS * SR)]
    x = x / max(1e-6, np.abs(x).max()) * 0.9
    w = wave.open(tmpa, "wb")
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((x * 32767).astype("<i2").tobytes()); w.close()
    st = subprocess.run(["ffmpeg", "-hide_banner", "-i", tmpa, "-af", SOFT + "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    li = float([l for l in st.splitlines() if l.strip().startswith("I:")][-1].split()[1])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmpv, "-i", tmpa, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", f"volume={loudness - li:.2f}dB,{SOFT}alimiter=limit=0.84:level=false,aresample=48000",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", path], check=True)
    os.remove(tmpv); os.remove(tmpa)
    rep = dict(ok=not LAYOUT and not JUMPS, problems=[dict(w=a, h=b, cx=c, cy=d, why=e) for a, b, c, d, e in LAYOUT],
               cuts=[dict(clip=c, frm=a, to=b, at=round(o / FPS, 2)) for c, a, b, o in JUMPS])
    json.dump(rep, open(path.rsplit(".", 1)[0] + "-layout.json", "w"), indent=1)
    print("rendered", path, f"{n / FPS:.1f}s", ("layout OK" if not LAYOUT else f"LAYOUT PROBLEMS: {rep['problems']}") + ("" if not JUMPS else f"; SMASH CUTS: {rep['cuts']}"), flush=True)
    return path


def sheet(n, draw, picks, path):
    """Contact sheet of chosen frames of a draw() function, before rendering (cheap preview)."""
    cols = 6
    s = Image.new("RGB", (cols * 270, ((len(picks) + cols - 1) // cols) * 494), "white")
    d = ImageDraw.Draw(s)
    for j, i in enumerate(picks):
        s.paste(draw(i).convert("RGB").resize((270, 480)), ((j % cols) * 270, (j // cols) * 494 + 14))
        d.text(((j % cols) * 270 + 4, (j // cols) * 494), f"{i} ({i / FPS:.1f}s)", fill="black")
    s.save(path)
    return path
