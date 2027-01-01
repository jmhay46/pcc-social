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
# Michael, 21 Dec: everything we make uses Jersey 15, like the game. Every text helper goes through PX.
FB = FS = PX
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

VOICE_BED = 0.18   # music and sfx against a voice at 0.9: soft and constant under it, never ducking (Michael, 23 Dec)

def render(path, n, draw, mix, loudness=-14.0, voice=None):
    """draw(i) -> PIL image for frame i. Writes an H.264/AAC mp4 at `path`, loudness-normalised.
    voice: a second Mix of spoken lines (pcc_rig.voice). The music and sfx are softened as usual and laid under
    it at VOICE_BED; the voice itself is not filtered, so it stays clear."""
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
    soft = SOFT; extra = {}
    if voice is not None:
        bed = tmpa + ".bed.wav"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmpa, "-af", SOFT.rstrip(","), bed], check=True)
        m = load_wav(bed); os.remove(bed)
        X = np.abs(np.fft.rfft(m)) ** 2; f = np.fft.rfftfreq(len(m), 1 / SR)
        extra["bright_music"] = round(float(100 * X[(f > 1500) & (f < 10000)].sum() / max(1e-9, X[(f > 150) & (f < 10000)].sum())), 2)
        v = voice.x[: len(m)]; v = np.pad(v, (0, len(m) - len(v)))
        y = v / max(1e-6, np.abs(v).max()) * 0.9 + m * VOICE_BED
        y = y / max(1e-6, np.abs(y).max()) * 0.9
        w = wave.open(tmpa, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((y * 32767).astype("<i2").tobytes()); w.close()
        soft = ""
    st = subprocess.run(["ffmpeg", "-hide_banner", "-i", tmpa, "-af", soft + "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    li = float([l for l in st.splitlines() if l.strip().startswith("I:")][-1].split()[1])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmpv, "-i", tmpa, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", f"volume={loudness - li:.2f}dB,{soft}alimiter=limit=0.84:level=false,aresample=48000",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", path], check=True)
    os.remove(tmpv); os.remove(tmpa)
    rep = dict(ok=not LAYOUT and not JUMPS, problems=[dict(w=a, h=b, cx=c, cy=d, why=e) for a, b, c, d, e in LAYOUT],
               cuts=[dict(clip=c, frm=a, to=b, at=round(o / FPS, 2)) for c, a, b, o in JUMPS], **extra)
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


TT = PX   # Jersey 15 only (Michael, 21 Dec); was TikTok Sans


def native(text, size=66, maxw=TEXT_W, stroke=None, bg=False):
    """Plain on-screen text the way people type it in the TikTok editor (13 Dec, Michael: boxes and wipes look
    AI-made): Jersey 15 (was TikTok Sans until 21 Dec), white with a thin black outline, no box, sentence case. Paste with scale 1
    (no pop) so it just appears."""
    f = ImageFont.truetype(TT, size); sw = stroke or max(3, size // 14)
    lines = _wrap(text, f, maxw - 2 * sw); lh = int(size * 1.18)
    ws = [f.getbbox(l, stroke_width=sw)[2] for l in lines]; w = max(ws) + 2 * sw; h = lh * len(lines) + 2 * sw
    if bg:  # TikTok's own "text with background": black rounded box per line, white text (for busy UI screens)
        pad = int(size * 0.32); sw2 = 0
        ws = [f.getbbox(l)[2] for l in lines]; w = max(ws) + 2 * pad; h = lh * len(lines) + pad
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        for i, l in enumerate(lines):
            x0 = (w - ws[i]) / 2 - pad
            d.rounded_rectangle([x0, i * lh, x0 + ws[i] + 2 * pad, (i + 1) * lh + pad * 0.9], int(size * 0.28), fill=(0, 0, 0, 225))
        for i, l in enumerate(lines):
            d.text(((w - ws[i]) / 2, i * lh + pad * 0.45), l, font=f, fill=(255, 255, 255, 255))
        return im
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, l in enumerate(lines):
        d.text(((w - ws[i]) / 2, sw + i * lh), l, font=f, fill=(255, 255, 255, 255), stroke_width=sw, stroke_fill=(0, 0, 0, 255))
    return im


# ---------------------------------------------------------------- 13 Dec: one pixel panel (Michael: "pixel text in
# pixel rectangle with pixel shadow... just not separate boxes"). One box for the whole message, stepped (notched)
# corners, 6 px ink border, a 4 px light bevel inside the top edge, a hard 12 px ink shadow. Lines can differ in
# size and colour: [("INDIA NEED 1", 92, INK), ("2 WICKETS LEFT", 64, RED)].
PANEL_BG = (250, 246, 232)
PRED = (194, 74, 62)


def panel(lines, bg=PANEL_BG, maxw=TEXT_W, pad=34, gap=8, chars=None, box=None, minw=0):
    fs = [(ImageFont.truetype(PX, s), t, s, c) for t, s, c in lines]
    rows = []
    for f, t, s, c in fs:
        for l in _wrap(t, f, maxw - 2 * pad - 24):
            rows.append((f, l, s, c))
    bw = int(max(f.getlength(l) for f, l, s, c in rows) + 2 * pad)
    bw = max(bw, int(minw))   # 23 Dec: a dialog box as wide as the tag above it
    bh = int(sum(s * 1.0 for f, l, s, c in rows) + gap * (len(rows) - 1) + pad * 1.3)
    fw, fh = bw, bh
    resize = box
    if resize: bw, bh = int(resize[0]), int(resize[1])     # draw the box at another size (dialog-box resize); text hidden
    sh, n, B = 12, 6, 6
    im = Image.new("RGBA", (bw + 2 * sh, bh + sh), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    def box(x, y, col):  # rectangle with one notched pixel step at each corner
        d.rectangle([x + n, y, x + bw - 1 - n, y + bh - 1], fill=col); d.rectangle([x, y + n, x + bw - 1, y + bh - 1 - n], fill=col)
    x0 = sh
    box(x0 + sh, sh, INK + (255,))                    # shadow
    box(x0, 0, INK + (255,))                          # border
    d.rectangle([x0 + B + n // 2, B, x0 + bw - 1 - B - n // 2, bh - 1 - B], fill=tuple(bg) + (255,))
    d.rectangle([x0 + B, B + n // 2, x0 + bw - 1 - B, bh - 1 - B - n // 2], fill=tuple(bg) + (255,))
    hi = tuple(min(255, v + 18) for v in bg) if sum(bg) < 600 else (255, 255, 255)
    d.rectangle([x0 + B + n, B + 2, x0 + bw - 1 - B - n, B + 5], fill=hi + (255,))     # bevel
    lo = tuple(max(0, int(v * 0.82)) for v in bg)
    d.rectangle([x0 + B + n, bh - 1 - B - 5, x0 + bw - 1 - B - n, bh - 1 - B - 2], fill=lo + (255,))
    if resize: return im
    y = pad * 0.62; left = 10 ** 9 if chars is None else chars
    for f, l, s, c in rows:
        if left <= 0: break
        d.text((x0 + (bw - f.getlength(l)) / 2, y - s * 0.1), l[:left], font=f, fill=c); y += s + gap; left -= len(l)
    return im


def panel_size(lines, **kw):
    kw.pop('chars', None); kw.pop('box', None); im = panel(lines, **kw); return im.width - 24, im.height - 12     # box size without the shadow


def dialog(prev, cur, k, steps=(0.3, 0.62, 0.86, 1.0), cps=3, **kw):
    """RPG dialog-box animation (13 Dec, Michael didn't like the snap-in): the box opens (or resizes from the
    previous message's box) over 4 stepped frames with no text, then the text types on at cps characters a frame.
    Lines the previous message already showed stay put and only the new lines type on; if the box size doesn't
    change, there's no resize."""
    W, H = panel_size(cur, **kw)
    same = 0
    if prev:
        while same < min(len(prev), len(cur)) and prev[same] == cur[same]: same += 1
        pw, ph = panel_size(prev, **kw)
    else:
        pw, ph = W * 0.15, H * 0.5
    n = 0 if prev and (abs(pw - W) < 4 and abs(ph - H) < 4) else len(steps)
    if k < n:
        t = steps[k]; return panel(cur, box=(pw + (W - pw) * t, ph + (H - ph) * t), **kw)
    kept = sum(len(t) for t, _, _ in cur[:same]) if n == 0 else 0
    return panel(cur, chars=kept + (k - n + 1) * cps, **kw)


def snap(k):
    """Stepped entrance for a panel (no smooth easing): squashed, overshoot, settled. Returns (sx, sy)."""
    return [(1.06, 0.55), (0.97, 1.08), (1.0, 1.0)][min(k, 2)]


def paste_snap(frame, ov, cx, cy, k):
    sx, sy = snap(k)
    if (sx, sy) != (1.0, 1.0):
        ov = ov.resize((max(1, int(ov.width * sx)), max(1, int(ov.height * sy))), Image.NEAREST)
        frame.paste(ov, (int(cx - ov.width / 2), int(cy - ov.height / 2)), ov)
        return frame
    return paste(frame, ov, cx, cy)


def mosaic(im, block):
    """Pixelate a frame (for the pixel-dissolve cut between clips)."""
    if block <= 1: return im
    w, h = im.size
    return im.resize((max(1, w // block), max(1, h // block)), Image.NEAREST).resize((w, h), Image.NEAREST)



def cta_card(head, sub, url, foot, head_col=PRED, url_col=(232, 182, 40), reveal=99, w=684, sub_px=52, foot_px=32):
    """End card (13 Dec, Michael: 'better end card, make the website bigger, more CTA'). Same pixel panel look:
    cream, notched corners, ink border, hard shadow. Headline, a short call to action, the web address big on
    its own ink 'button' with a pixel arrow, and a small footer. reveal = how many of the 4 rows are drawn
    (for a row-by-row reveal); the button is row 3."""
    fh, fs, fu, ff = (ImageFont.truetype(PX, z) for z in (92, sub_px, 58, foot_px))   # foot_px: 26 Dec, a bigger App Store line   # sub_px: smaller for a long second line (18 Dec)
    pad, gap = 40, 22
    uw = fu.getlength(url); bw_btn, bh_btn = int(uw + 120), 112
    rows_h = 92 + gap + 52 + gap * 2 + bh_btn + gap + foot_px + 2
    bw, bh = w, int(rows_h + pad * 2)
    sh, n, B = 14, 8, 8
    im = Image.new("RGBA", (bw + sh, bh + sh), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    def notch(x, y, ww, hh, col, nn=n):
        d.rectangle([x + nn, y, x + ww - 1 - nn, y + hh - 1], fill=col); d.rectangle([x, y + nn, x + ww - 1, y + hh - 1 - nn], fill=col)
    notch(sh, sh, bw, bh, INK + (255,)); notch(0, 0, bw, bh, INK + (255,)); notch(B, B, bw - 2 * B, bh - 2 * B, PANEL_BG + (255,), n - 2)
    d.rectangle([B + n, B + 2, bw - B - n, B + 6], fill=(255, 255, 255, 255))
    y = pad
    def ctext(t, f, col, yy): d.text(((bw - f.getlength(t)) / 2, yy), t, font=f, fill=col)
    if reveal >= 1: ctext(head, fh, head_col, y - 10)
    y += 92 + gap
    if reveal >= 2: ctext(sub, fs, INK, y - 6)
    y += 52 + gap * 2
    if reveal >= 3:
        bx = (bw - bw_btn) // 2
        notch(bx + 8, y + 8, bw_btn, bh_btn, (0, 0, 0, 255), 6)                    # button shadow
        notch(bx, y, bw_btn, bh_btn, INK + (255,), 6)
        d.rectangle([bx + 10, y + 6, bx + bw_btn - 10, y + 9], fill=(70, 66, 84, 255))   # bevel
        tx = bx + 34; d.text((tx, y + (bh_btn - 64) / 2 - 8), url, font=fu, fill=url_col)
        ax = int(tx + uw + 22); ay = int(y + bh_btn / 2)                               # pixel arrow
        for i, k in enumerate(range(0, 30, 6)):
            d.rectangle([ax + k, ay - 15 + k // 2 + i * 0, ax + k + 5, ay + 15 - k // 2], fill=url_col)
    y += bh_btn + gap
    if reveal >= 4: ctext(foot, ff, INK, y - 4)
    return im
