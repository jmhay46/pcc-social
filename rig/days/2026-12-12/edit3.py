# 12 Dec (Michael, in the Project chat): three videos. A = Big Bash prediction (Renegades v Scorchers, Chennai opener),
# B = NZ drought (last wicket in Perth), C = Day 1 of trying to hit 6 sixes in an over. Moments from rig/scenes/*.json.
#   python3 edit3.py A|B|C [preview]
import sys, os
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import edit as E, music as M, style as S
OUT = "/home/claude/pcc-social/videos/"; CX = E.W / 2
CREAM = (250, 246, 232); RED = (200, 16, 46); ORANGE = (243, 112, 33); WHITE = (255, 255, 255); BLACK = (20, 20, 24)
NZB = (24, 24, 28)
which = sys.argv[1]; PREV = len(sys.argv) > 2

def ph(c): return [x[0] for x in E.meta(c)]
def fit(c, a, b, n, **kw):
    while True:
        try: return S.ramp(c, a, b, n, **kw)
        except ValueError: n += 1

def ball(c, runup=24, field=34, hold=40, skip_runup=False):
    """One delivery, continuous: run-up (sped), ball, field (sped), result held. Returns (frames, index of result)."""
    p = ph(c); a = p.index("runup"); b = p.index("ball"); r = E.result_frame(c)
    a = max(a, b - runup)   # the last part of the run-up only, real speed (the new-bowler / field cards are gone by then)
    fs = [] if skip_runup else E.seq(c, a, b)
    if "field" in p:
        f = p.index("field"); fs += E.seq(c, b, f) + fit(c, f, r, field, hold_start=0.15, hold_end=0.1)
    else:
        fs += E.seq(c, b, r)
    k = len(fs); fs += E.seq(c, r, min(r + hold, len(p)))
    return fs, k

def stack(im, pills, j, y):
    h = sum(p.height for p in pills) + 14 * (len(pills) - 1); yy = y - h / 2
    for p in pills: E.paste(im, p, CX, yy + p.height / 2, E.pop(j)); yy += p.height + 14

# each segment: frames + list of (from_k, to_k, pills, y) overlays (k = frame within the segment) + sfx [(k, name, vol)]
segs = []
if which == "A":
    name, fmt, cta = "2026-12-12-a-bbl-prediction", "countdown or list", "Who wins tonight?"
    w = 0
    hook = [E.pill("BIG BASH PREDICTION", 84), E.pill("RENEGADES v SCORCHERS", 60, bg=CREAM), E.pill("LIVE FROM CHENNAI", 54, bg=ORANGE)]
    w = max(p.width for p in hook) - 24
    hook = [E.pill("BIG BASH PREDICTION", 84, minw=w), E.pill("RENEGADES v SCORCHERS", 60, bg=CREAM, minw=w), E.pill("FIRST BBL GAME IN INDIA", 54, bg=ORANGE, minw=w)]
    f1, k1 = ball("bbl-marsh-50-b1", runup=14, field=40, hold=48)
    segs.append((f1, [(0, k1 - 12, hook, 1180), (k1 + 2, len(f1), [E.pill("MITCH MARSH: 50", 90, bg=ORANGE)], 1260)], [(k1, "cheer", 0.5)]))
    f2, k2 = ball("bbl-rahmon-3-b1", runup=24, hold=42)
    segs.append((f2, [(0, k2, [E.pill("MUSTAFIZUR ON 2 WICKETS", 60, bg=CREAM)], 1240), (k2 + 2, len(f2), [E.pill("MUSTAFIZUR: 3 WICKETS", 70, fg=WHITE, bg=RED)], 1260)], [(k2, "stumps", 0.6)]))
    f3, k3 = ball("bbl-sutherlund-last-ball-b1", runup=30, field=30, hold=48)
    segs.append((f3, [(0, k3, [E.pill("LAST BALL. NEED 6.", 72, bg=CREAM)], 1240),
                     (k3 + 2, len(f3), [E.pill("SUTHERLAND SIX!", 84, fg=WHITE, bg=RED), E.pill("RENEGADES WIN", 72)], 1240)], [(k3, "six", 0.6), (k3 + 4, "cheer", 0.5)]))
    music_mood = "fast"
elif which == "B":
    name, fmt, cta = "2026-12-12-b-nz-drought", "POV text over one play", "NZ fans, is this the series?"
    hook = [E.pill("NZ'S LAST TEST WIN IN AUSTRALIA:", 64, bg=CREAM), E.pill("2011", 120)]
    w = max(p.width for p in hook) - 24
    hook = [E.pill("NZ'S LAST TEST WIN IN AUSTRALIA:", 64, bg=CREAM, minw=w), E.pill("2011", 120, minw=w)]
    f1, k1 = ball("nz-drought-last-wicket-b1", runup=40, hold=14)
    segs.append((f1, [(0, len(f1), hook, 1150)], []))
    f2, k2 = ball("nz-drought-last-wicket-b2", runup=42, hold=64)
    segs.append((f2, [(0, k2, [E.pill("ONE WICKET TO WIN", 72, fg=WHITE, bg=NZB)], 1240),
                     (k2 + 4, k2 + 26, [E.pill("15 YEARS LATER…", 80, bg=CREAM)], 1260),
                     (k2 + 26, len(f2), [E.pill("15 YEARS LATER…", 80, bg=CREAM), E.pill("NZ WIN IN AUSTRALIA", 66, fg=WHITE, bg=NZB)], 1260)],
                 [(k2, "bat", 0.5), (k2 + 3, "cheer", 0.5)]))
    music_mood = "tense"
else:
    name, fmt, cta = "2026-12-12-c-six-sixes-day1", "challenge / can you", "Can he do it on Day 2?"
    hook = [E.pill("DAY 1", 110), E.pill("TRYING TO HIT 6 SIXES IN AN OVER", 60, bg=CREAM)]
    w = max(p.width for p in hook) - 24
    hook = [E.pill("DAY 1", 110, minw=w), E.pill("TRYING TO HIT 6 SIXES IN AN OVER", 60, bg=CREAM, minw=w)]
    for i in range(4):
        c = f"six-sixes-day1-b{i + 1}"
        fr_, k = ball(c, runup=22, field=28, hold=30 if i < 3 else 60)
        ov = []
        if i == 0: ov.append((0, k, hook, 1180))
        elif i < 3: ov.append((0, k, [E.pill(f"{i}/6", 100)], 1300))
        if i < 3:
            ov.append((k + 2, len(fr_), [E.pill(f"{i + 1}/6", 130)], 1260)); sfx = [(k, "six", 0.35)]
        else:
            ov.append((0, k, [E.pill("3/6", 100)], 1300))
            ov.append((k + 2, k + 30, [E.pill("CAUGHT AT LONG-OFF", 70, fg=WHITE, bg=RED)], 1260))
            ov.append((k + 30, len(fr_), [E.pill("3/6", 100), E.pill("DAY 2 TOMORROW", 70, bg=CREAM)], 1260)); sfx = [(k, "groan", 0.6)]
        segs.append((fr_, ov, sfx))
    music_mood = "fast"

END_ = "card" if which == "B" else "stamp"
st = {"transition": os.environ.get("TR", "push"), "ending": END_} if PREV else S.pick(name, fmt, ending=END_)
end = S.ENDINGS[st["ending"]](cta=cta)
WP = 6; T = S.TRANSITIONS[st["transition"]]
fl = []; sounds = []
for si, (frs, ov, sfx) in enumerate(segs):
    if si: fl += [("w", fl[-1][1], frs[0], j) for j in range(WP)]
    base = len(fl)
    fl += [("v", x, si, j) for j, x in enumerate(frs)]
    sounds += [(base + k, s_, v) for k, s_, v in sfx]
n_v = len(fl); fl += [("e", None, j) for j in range(end.n)]
G = {}
def draw(i):
    f = fl[i]
    if f[0] == "v":
        _, x, si, j = f; im = E.fr(*x)
        for a, b, pills, y in segs[si][1]:
            if a <= j < b: stack(im, pills, j - a, y)
        return im
    if f[0] == "w": return T(E.fr(*f[1]), E.fr(*f[2]), (f[3] + 1) / WP)
    if "l" not in G: G["l"] = draw(n_v - 1)
    return end.frame(f[2], G["l"])
n = len(fl)
os.makedirs("/tmp/run", exist_ok=True)
E.sheet(n, draw, list(range(0, n, max(1, n // 23)))[:23] + [n - 1], f"/tmp/run/{name}-preview.png")
print("frames", n, round(n / 30, 1), st)
if PREV: sys.exit()
track, info = M.pick(name, music_mood, prefer="game" if which == "C" else "any")
mix = E.Mix(n); E.music_bed(mix, track, n, vol=0.6)
for k, s_, v in sounds: mix.put(E.load_wav(M.sfx(s_)), k, v)
E.render(OUT + name + ".mp4", n, draw, mix)
print("STYLE", st, "TRACK", info.get("name"))
