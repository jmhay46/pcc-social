# "POV: You're Jack Clayton" (Michael, 11 Dec): cap scene -> four real boundaries -> three blocks on 96 -> the hundred.
# Cap: Road to Glory level 25 cutscene (story player "Jack Clayson"), frames 630-765, ramped.
# Innings: seeded exhibition Test AUS v NZ (found_100.json), No.3 renamed "Jack Clayson" in the Editor.
# Only text: the POV caption. Each delivery continuous (ramped); cuts/transitions only between deliveries.
import sys, os
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import edit as E, music as M, style as S
OUT = "/home/claude/pcc-social/videos/"; CX = E.W / 2
name = "2026-12-11-c-pov-jack-clayton"; fmt = "POV text (real story, game moments)"
PREV = os.environ.get("PREVIEW")
if PREV: st = {"transition": os.environ.get("TR", "push"), "ending": os.environ.get("END", "ribbon")}
else: st = S.pick(name, fmt, **({"transition": os.environ["TR"]} if os.environ.get("TR") else {}), **({"ending": os.environ["END"]} if os.environ.get("END") else {}))
POV = E.caption("POV: You're Jack Clayton", int(os.environ.get("CS", "52")))
POV_Y = int(os.environ.get("PY", "300"))
ZC = (1.0, 540, 960)
def ramp2(c, a, b, top=5.5):
    """Continuous fast-forward a..b: eases up to top x (max 6 source frames a frame), eases back down at the end."""
    up = [1.5, 2.5, 3.8, 5.0]; down = [4.0, 2.6, 1.6, 1.0]
    span = b - a; mid = span - sum(up) - sum(down)
    if mid < 0: return [(c, a + k) for k in range(int(span))]
    sp = up + [top] * int(mid // top) + [mid - top * int(mid // top)] + down
    sp = [x for x in sp if x > 0.01]
    pos, out = a, []
    for x in sp: out.append((c, float(min(pos, b - 1)))); pos += x
    return out
def ph(c): return [x[0] if x else None for x in E.meta(c)]

def shot(c, pre=2, n_fly=22, hold=15):
    p = ph(c); b = p.index("ball"); f = p.index("field"); r = E.result_frame(c)
    return E.seq(c, b - pre, f + 4) + ramp2(c, f + 4, r) + E.seq(c, r, r + hold), r

def block(c, full, pre=4, hold=8):
    p = ph(c); b = p.index("ball"); f = p.index("field"); r = E.result_frame(c)
    if not full: return E.seq(c, b - pre, f + 8), r
    return E.seq(c, b - pre, f + 4) + ramp2(c, f + 4, r) + E.seq(c, r, r + hold), r

segs = [("cap", S.ramp("cap", 676, 768, 78, hold_start=0.2, hold_end=0.3), None)]
for k in range(4): fs, r = shot(f"jc_{k}"); segs.append(("shot", fs, r))
for k in range(4, 6): fs, r = block(f"jc_{k}", k == 4); segs.append(("block", fs, r))
c = "jc_7"; p = ph(c); b = p.index("ball"); f = p.index("field"); r = E.result_frame(c)
HOLD = int(os.environ.get("HOLD", "66"))
segs.append(("hundred", E.seq(c, b - 8, f + 4) + S.ramp(c, f + 4, r, max(24, int((r - f - 4) / 2.8) + 2), hold_start=0.08, hold_end=0.15) + E.seq(c, r, r + HOLD), r))

T = S.TRANSITIONS[st["transition"]] if st["transition"] in S.TRANSITIONS and st["transition"] != "cut" else None
WP = 6
fl = []
for k, (kind, frames, r) in enumerate(segs):
    if k and T: fl += [("w", segs[k - 1][1][-1], frames[0], j, k) for j in range(WP)]
    fl += [("v", x, k, j) for j, x in enumerate(frames)]
n_v = len(fl)
end = S.ENDINGS[st["ending"]](cta=None)
fl += [("e", None, j) for j in range(end.n)]

def img(k, x):
    im = E.fr(*x)
    return E.zoom(im, *ZC) if segs[k][0] == "cap" else im
def draw(i):
    f = fl[i]
    if f[0] == "e":
        return end.frame(f[2], draw(n_v - 1))
    if f[0] == "w":
        k = f[4]; im = T(img(k - 1, f[1]), img(k, f[2]), (f[3] + 1) / WP)
    else:
        im = img(f[2], f[1])
    E.paste(im, POV, CX, POV_Y)
    if st["ending"] == "ribbon" and i >= n_v - 54: end.overlay(im, i - (n_v - 54))
    return im
n = len(fl)
os.makedirs("/tmp/run", exist_ok=True)
E.sheet(n, draw, list(range(0, n, max(1, n // 23)))[:23] + [n - 1], f"/tmp/run/{name}-preview.png")
if PREV: print("preview", st, n, n / 30, [(s[0], len(s[1])) for s in segs]); sys.exit()
mix = E.Mix(n)
if os.environ.get("TRACK"):
    tn = os.environ["TRACK"]; track, info = (M.chiptune(int(tn[5:]))[0] if tn.startswith("chip-") else M.game_tracks()[tn]["path"]), {"name": tn}
else:
    track, info = M.pick(name, mood="fast")
E.music_bed(mix, track, n, vol=0.55)
def at(k, src):
    return next(i for i, f in enumerate(fl) if f[0] == "v" and f[2] == k and f[1][1] >= src)
for k, (kind, frames, r) in enumerate(segs):
    if kind == "cap": continue
    c = frames[0][0]; p = ph(c); bb = p.index("ball")
    hit = next((j for j in range(bb, len(p)) if p[j] == "field"), bb + 12)
    mix.put(E.load_wav(M.sfx("bat")), at(k, hit), 0.55)
    if kind in ("shot", "hundred"): mix.put(E.load_wav(M.sfx("six" if kind == "shot" and k in (1, 4) else "cheer")), at(k, r), 0.5)
    if kind == "hundred": mix.put(E.load_wav(M.sfx("applause")), at(k, r + 6), 0.6)
E.render(OUT + name + ".mp4", n, draw, mix)
print("STYLE", st, "TRACK", info["name"], "frames", n, n / 30)
