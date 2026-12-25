"""Variety: transitions, endings, continuous plays, and a picker so videos don't all look the same.

Michael (8 Dec, after test 2): every video had the same pixel wipes, structure and end card. Mix it up:
different transitions, different endings (not every video needs the full end card), different formats.
And no smash cuts: once the bat hits the ball, keep it continuous to the result; speed it up instead of cutting.

    from pcc_rig import style as S
    st = S.pick("2026-12-09-a-name")             # {'transition': 'iris', 'ending': 'stamp'}; logged, no repeats
    T = S.TRANSITIONS[st["transition"]]           # T(a_img, b_img, t) for t in 0..1 (about 10 frames)
    play = S.ramp("clip", a, b, 60)               # a..b continuous in 60 output frames, sped up in the middle
    end = S.ENDINGS[st["ending"]](cta="...")      # end.n frames; end.frame(k, last_gameplay_img)

Smash cuts are checked: during render(), edit.fr() notes every jump forward inside one clip of more than
MAX_SPEED source frames between consecutive output frames, and render() writes it to <video>-layout.json,
which qa.py fails on. Cutting between two different deliveries (different clips) is fine.
"""
import csv, datetime, math, os, random
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance
from . import edit as E

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LOG = os.path.join(ROOT, "stats", "style-used.csv")
MAX_SPEED = E.MAX_SPEED


# ---------------------------------------------------------------- continuous plays
def ramp(clip, a, b, n_out, hold_start=0.25, hold_end=0.25):
    """Frames a..b of a clip, continuous, squeezed into n_out output frames. Real speed for the first and last
    part (the shot and the result read naturally), sped up smoothly in between. Never skips more than
    MAX_SPEED source frames per output frame; raises if n_out is too short for that."""
    span = b - a
    if span <= n_out:
        return [(clip, a + k) for k in range(int(span))]
    t = np.arange(n_out) / max(1, n_out - 1)
    lo, hi = hold_start, 1 - hold_end
    u = np.clip((t - lo) / max(1e-6, hi - lo), 0, 1)
    bump = np.sin(np.pi * u) ** 2 * ((t > lo) & (t < hi))
    U = bump.sum()
    S = 1 + (span - n_out) / max(1e-6, U)
    if S > MAX_SPEED:
        raise ValueError(f"ramp {clip} {a}-{b} into {n_out} frames needs {S:.1f}x; give it more frames")
    sp = 1 + (S - 1) * bump
    pos = a + np.concatenate([[0], np.cumsum(sp)[:-1]])
    return [(clip, float(min(p, b - 1))) for p in pos]


# ---------------------------------------------------------------- transitions (no flashes, no zoom-blur)
def _ease(t):
    return E.ease(t)


def pixel(a, b, t):
    """The house pixel-block wipe."""
    return E.wipe(a, b, t)


def push(a, b, t):
    """New frame pushes the old one out to the left."""
    x = int(round(_ease(t) * E.W))
    im = Image.new("RGB", (E.W, E.H))
    im.paste(a.crop((x, 0, E.W, E.H)), (0, 0)); im.paste(b.crop((0, 0, x, E.H)), (E.W - x, 0))
    return im


def rise(a, b, t):
    """New frame slides up from the bottom over the old one, like the next video in a feed."""
    y = int(round((1 - _ease(t)) * E.H))
    im = a.copy(); im.paste(b.crop((0, 0, E.W, E.H - y)), (0, y))
    return im


def iris(a, b, t):
    """A pixel-stepped circle opens from the centre to show the new frame."""
    r = _ease(t) * math.hypot(E.W, E.H) / 2
    r = int(r // 30 * 30)
    m = Image.new("L", (E.W // 30 + 1, E.H // 30 + 1), 0)
    d = ImageDraw.Draw(m); c = (E.W / 60, E.H / 60); rr = r / 30
    d.ellipse([c[0] - rr, c[1] - rr, c[0] + rr, c[1] + rr], fill=255)
    m = m.resize((m.width * 30, m.height * 30), Image.NEAREST).crop((0, 0, E.W, E.H))
    return Image.composite(b, a, m)


def blinds(a, b, t):
    """Horizontal bands open top to bottom in turn, chunky like a scoreboard flip."""
    im = a.copy(); n = 16; bh = E.H / n
    for j in range(n):
        tj = max(0.0, min(1.0, t * 1.6 - j / n * 0.6))
        h = int(bh * _ease(tj))
        if h > 0:
            y0 = int(j * bh)
            im.paste(b.crop((0, y0, E.W, y0 + h)), (0, y0))
    return im


def cut(a, b, t):
    """Hard cut. Only between two separate plays (different deliveries), never inside one."""
    return b


TRANSITIONS = {"pixel": pixel, "push": push, "rise": rise, "iris": iris, "blinds": blinds, "cut": cut}


# ---------------------------------------------------------------- endings
class Card:
    """The full designed end card (endcard.EndCard), about 3 s."""
    n = 90

    def __init__(s, cta=None, enter="pixel"):
        from .endcard import EndCard
        s.card, s.enter = EndCard(cta=cta), TRANSITIONS[enter]

    def frame(s, k, last):
        return s.enter(last, s.card.frame(k), (k + 1) / 12) if k < 12 else s.card.frame(k)


class Stamp:
    """Short: the last gameplay frame dims and the icon, PLAY FREE and the web address stamp on. About 2 s."""
    n = 60

    def __init__(s, cta=None, enter=None):
        from .endcard import ICON
        ic = Image.open(ICON).convert("RGBA").resize((220, 220), Image.NEAREST)
        s.icon = Image.new("RGBA", (244, 244), (0, 0, 0, 0))
        ImageDraw.Draw(s.icon).rounded_rectangle([0, 0, 243, 243], 36, fill=(250, 246, 232, 255)); s.icon.alpha_composite(ic, (12, 12))
        s.play = E.pill("PLAY FREE", 120)
        s.url = E.pill("PIXELCRICKETCLUB.COM", 64, bg=(250, 246, 232))
        s.cta = E.caption(cta, 58) if cta else None
        s._dim = None

    def frame(s, k, last):
        if s._dim is None: s._dim = ImageEnhance.Brightness(last).enhance(0.4)
        im = ImageEnhance.Brightness(last).enhance(1 - 0.6 * min(1, k / 8)) if k < 8 else s._dim.copy()
        y = 640
        if s.cta is not None and k >= 2: E.paste(im, s.cta, E.W / 2, y - 122 - 40 - s.cta.height / 2, E.pop(k - 2))
        if k >= 4: E.paste(im, s.icon, E.W / 2, y + (int(math.sin(k * 0.15) * 5)), E.pop(k - 4), decor=True)
        if k >= 9: E.paste(im, s.play, E.W / 2, y + 250, E.pop(k - 9))
        if k >= 14: E.paste(im, s.url, E.W / 2, y + 400, E.pop(k - 14))
        return im


class Ribbon:
    """No separate ending: the last stretch of gameplay carries a small web-address ribbon, and the video ends
    on the action. n = 0; call overlay(im, k) on the last ~60 gameplay frames yourself."""
    n = 0

    def __init__(s, cta=None, enter=None):
        s.url = E.pill("PLAY FREE: PIXELCRICKETCLUB.COM", 50, bg=(250, 246, 232))

    def overlay(s, im, k):
        E.paste(im, s.url, E.W / 2, E.SAFE["bottom"] - s.url.height / 2 - 10, E.pop(k))
        return im

    def frame(s, k, last):
        return last


class Nothing:
    """Ends on the payoff. The link is in the bio and the caption does the asking."""
    n = 0

    def __init__(s, cta=None, enter=None):
        pass

    def frame(s, k, last):
        return last


ENDINGS = {"card": Card, "stamp": Stamp, "ribbon": Ribbon, "none": Nothing}

# Formats to pitch from (see WORKFLOW step 4). Not the same format as either of the last two videos.
FORMATS = ["question (genuinely open; never 'X or out?' ball-outcome guesses)", "challenge / can you", "relatable fail", "explainer / how it works",
           "single take, no edits", "split screen (two takes side by side)", "POV text over one play",
           "countdown or list", "story-mode moment", "feature reveal (kit bag, bowling, career)"]


# ---------------------------------------------------------------- picker
def recent(n=4):
    if not os.path.exists(LOG):
        return []
    return list(csv.DictReader(open(LOG, encoding="utf-8")))[-n:]


def pick(video, fmt="", transition=None, ending=None, avoid=2):
    """Choose a transition and an ending not used by either of the last `avoid` videos (log in
    stats/style-used.csv). Pass transition= or ending= to force one (say why in the log). Logs the choice."""
    last = recent(avoid)
    used_t = {r["transition"] for r in last}; used_e = {r["ending"] for r in last}
    if transition is None:
        transition = random.choice([t for t in TRANSITIONS if t not in used_t and t != "cut"] or ["pixel"])
    if ending is None:
        # weights: the full card still most often, but never twice in a row
        opts = [e for e in ENDINGS if e not in used_e] or list(ENDINGS)
        ending = random.choices(opts, [{"card": 3, "stamp": 3, "ribbon": 2, "none": 2}[e] for e in opts])[0]
    new = not os.path.exists(LOG)
    with open(LOG, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new: w.writerow(["date", "video", "format", "transition", "ending"])
        w.writerow([datetime.date.today().isoformat(), video, fmt, transition, ending])
    print("style for", video, "->", transition, "/", ending, flush=True)
    return dict(transition=transition, ending=ending)
