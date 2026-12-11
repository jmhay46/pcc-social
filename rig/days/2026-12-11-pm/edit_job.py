# B: "POV: you get the job done". Paddy Cummerford (the game's spoofed AUS captain-quick): a real fifty-bringing boundary,
# a real ball he bowls that hits the stumps, and a real diving catch. Each play continuous (ramped), no smash cuts.
import sys, os
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import edit as E, music as M, style as S
OUT = "/home/claude/pcc-social/videos/"; CX = E.W / 2
name = "2026-12-11-e-job-done"   # v2 (Michael 21:35): wicket beat = the no-ball catch, "not quite"; fmt = "POV text over three plays (bat, ball, field)"
PREV = os.environ.get("PREVIEW")
CREAM = (250, 246, 232); GREEN = (120, 200, 90)
def ph(c): return [x[0] if x else None for x in E.meta(c)]
def fit(c, a, b, n, **kw):
    while True:
        try: return S.ramp(c, a, b, n, **kw)
        except ValueError: n += 1
def play(c, tail, runup_n=14):
    p = ph(c); a = p.index("runup"); b = p.index("ball"); r = E.result_frame(c)
    fs = fit(c, a, b, runup_n, hold_start=0.0, hold_end=0.1) + E.seq(c, b, b + p.count("ball"))
    if "field" in p:
        f = p.index("field"); fs += fit(c, f, r, 20, hold_start=0.25, hold_end=0.3)
    fs += E.seq(c, r, r + tail)
    return fs, r
CLIPS = ["cb_fifty", "cb_nb", "cb_catch"]
NB_CATCH = 118   # frame where the fielder takes the no-ball catch (checked on stills)
beats = []
for c in CLIPS:
    if c == "cb_nb":
        p = ph(c); a = p.index("runup"); b = p.index("ball"); f = p.index("field"); r = E.result_frame(c)
        fs = fit(c, a, b, 14, hold_start=0.0, hold_end=0.1) + E.seq(c, b, f) + E.seq(c, f, NB_CATCH + 8) + fit(c, NB_CATCH + 8, r, 14, hold_start=0.1, hold_end=0.2) + E.seq(c, r, r + 48)
    else:
        fs, r = play(c, {"cb_fifty": 32, "cb_catch": 62}[c])
    beats.append((c, fs, r))
if PREV or not os.environ.get("ST"): st = {"transition": os.environ.get("TR", "iris"), "ending": os.environ.get("END", "ribbon")}
else: st = S.pick(name, fmt)
end = S.ENDINGS[st["ending"]](cta=None)
WP = 6; T = S.TRANSITIONS[st["transition"]]
fl = []
for k, (c, A, r) in enumerate(beats):
    if k: fl += [("w", fl[-1][1], A[0], j) for j in range(WP)]
    fl += [("v", x, k, j, c, r) for j, x in enumerate(A)]
n_v = len(fl); fl += [("e", None, j) for j in range(end.n)]
LBL = {"cb_fifty": "FIFTY WITH THE BAT", "cb_nb": "WICKET WITH THE BALL", "cb_catch": "SCREAMER IN THE FIELD"}
wmax = max(E.pill(t, 66).width for t in LBL.values()) - 24
TICK = {c: E.pill(LBL[c], 66, minw=wmax, bg=GREEN) for c in LBL}
WAIT = {c: E.pill(LBL[c], 66, minw=wmax, bg=CREAM) for c in LBL}
NOPE = E.pill("NO BALL. NOT QUITE.", 66, minw=wmax, bg=(236, 96, 80))
w0 = max(E.pill("POV:", 80).width, E.pill("YOU GET THE JOB DONE", 80).width) - 24
hook = [E.pill("POV:", 80, minw=w0, bg=CREAM), E.pill("YOU GET THE JOB DONE", 80, minw=w0)]
done = E.pill("JOB (MOSTLY) DONE.", 78)
def stack(im, pills, js, y):
    h = sum(p.height for p in pills) + 12 * (len(pills) - 1); yy = y - h / 2
    for p, j in zip(pills, js): E.paste(im, p, CX, yy + p.height / 2, E.pop(j)); yy += p.height + 12
def draw(i):
    f = fl[i]
    if f[0] == "v":
        _, x, k, j, c, r = f
        src = x[1]
        im = E.fr(*x)
        if c == "cb_nb":      # push in on the catch, back out before the NO BALL call
            t = min(1, max(0, (src - 98) / 12)) if src < 126 else max(0, 1 - (src - 126) / 12)
            im = E.zoom(im, 1 + 0.6 * E.ease(t), 430, 900)
        if c == "cb_catch":   # smooth push-in on the diving catch, held
            p = ph(c); fa = p.index("field"); t = min(1, max(0, (src - fa - 22) / 16))
            im = E.zoom(im, 1 + 0.6 * E.ease(t), 560, 880)
        if k == 0 and j < 40: stack(im, hook, [j, max(0, j - 4)], 1270); return im
        # checklist: earlier beats ticked (green); this beat cream until its result, then green
        pills, js = [], []
        for kk in range(k + 1):
            cc = beats[kk][0]; rr = beats[kk][2]
            if cc == "cb_nb":
                live_ = kk == k
                if live_ and src < NB_CATCH: pills.append(WAIT[cc]); js.append(j)
                elif live_ and src < rr: pills.append(TICK[cc]); js.append(int(src - NB_CATCH))
                else: pills.append(NOPE); js.append(int(src - rr) if live_ else 9)
                continue
            got = kk < k or src >= rr
            pills.append(TICK[cc] if got else WAIT[cc]); js.append(9 if kk < k else (int(src - rr) if got else j))
        if k == len(beats) - 1 and src >= r + 14: pills.append(done); js.append(int(src - r - 14))
        stack(im, pills, js, 1488 - (sum(p.height for p in pills) + 12 * (len(pills) - 1)) / 2)
        if st["ending"] == "ribbon" and i >= n_v - 50: pass
        return im
    if f[0] == "w": return T(draw_raw(fl[i - 1 - f[3]]), E.fr(*f[2]), (f[3] + 1) / WP)
    if "l" not in G: G["l"] = draw(n_v - 1)
    return end.frame(f[2], G["l"])
def draw_raw(f): return draw(fl.index(f))
G = {}
n = len(fl)
os.makedirs("/tmp/run", exist_ok=True)
E.sheet(n, draw, list(range(0, n, max(1, n // 23)))[:23] + [n - 1], f"/tmp/run/{name}-preview.png")
print("frames", n, n / 30, st, CLIPS)
if PREV: sys.exit()
if os.environ.get("TRACK"): track, info = os.environ["TRACK"], {"name": os.path.basename(os.environ["TRACK"])}
else: track, info = M.pick(name, "fast")
mix = E.Mix(n); E.music_bed(mix, track, n, vol=0.6)
for i, f in enumerate(fl):
    if f[0] != "v" or f[3] == 0: continue
    c, src, r = f[4], f[1][1], f[5]
    if fl[i - 1][0] == "v" and fl[i - 1][1][1] < r <= src:
        mix.put(E.load_wav(M.sfx({"cb_fifty": "six", "cb_nb": "groan", "cb_catch": "cheer"}[c])), i, 0.6)
E.render(OUT + name + ".mp4", n, draw, mix)
print("STYLE", st, "TRACK", info["name"])
