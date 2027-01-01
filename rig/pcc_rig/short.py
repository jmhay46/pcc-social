"""Spec-driven shorts (23 Dec 2026): one small dict per video instead of a hand-written edit script.

Built from the 23 Dec review of every post (docs: learnings.md "23 Dec review"). It keeps the approved look
(template_v9: full-size footage, one cream pixel box in the batting view's empty grass, 8-frame soft blends,
a closing line over the dimmed last frame, no end card) and changes how a video opens and what it can carry:

  * Hook first. The video starts `pre` frames before the ball is released (bowler already running in) and the
    first box is complete on frame 0: no opening animation, no typing. Later boxes show their first line at
    once and type the rest, as before.
  * Optional AI voice (pcc_rig.voice, the Let's Play narrator). `say` on a beat is spoken from the beat's first
    frame, `say_after` from its result, `outro_say` over the closing line. Music stays soft and constant under
    the voice (Michael, 23 Dec). A fixed "VOICED BY AI" tag sits on the box. The box text is the subtitle, so
    the video still works with the sound off.
  * Sound effects are placed from the game's own result (bat, stumps, cheer, groan).
  * The layout report gains a `hook` block that qa.py checks (text on frame 0, ball released inside 2 s).

    from pcc_rig import short
    short.build({
      "name": "out-on-99", "out": "library",
      "beats": [{"clip": "lib-99-bowled-b1", "pre": 40, "hold": 54,
                 "lines": [("99 NOT OUT", 64, "ink"), ("ONE MORE RUN", 54, "red")]}],
      "outro": [("OUT FOR 99", 60, "ink"), ("NOBODY SPOKE AT TEA", 48, "red")],
    })                       # add sheet=True for a contact sheet at /tmp/<name>_sheet.png instead of a render

Beat keys: clip, lines, pre (frames kept before release, default 40), hold (frames after the result, default 45),
flight (frames the field view is squeezed into, default 30), cy (box centre, default 1400; backyard 1370,
lane 1270), say, say_after. fx (optional function(image, clip frame, view) that draws a mark on the
footage under the box, e.g. the tapped button in a how-to; days/2026-12-24-howto-six/howto.py). Colours: "ink", "red", "gold", "blue", "green", "mag" or an (r, g, b).
"""
import json, os
from . import edit as E, music as M, style as S

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CX = E.W / 2
COL = {"ink": E.INK, "red": (194, 74, 62), "gold": (232, 182, 40), "blue": (40, 96, 170), "green": (38, 122, 70),
       "mag": (205, 0, 115)}
KW = dict(pad=18)
TR, FADE = 8, 4
VO_DIR = "/tmp/rig/vo/"


def _col(c):
    return COL[c] if isinstance(c, str) else tuple(c)


def _lines(ls):
    return [(t, z, _col(c)) for t, z, c in ls]


def _phases(clip):
    p = [x[0] for x in E.meta(clip)]
    ball = p.index("ball"); res = p.index("result")
    field = p.index("field") if "field" in p else None
    run = p.index("runup") if "runup" in p else 0      # never start before the run-up: the 'wait' frames show the bowler card
    return ball, field, res, len(p), run


def _ramp(c, a, b, n):
    if b - a <= n: return E.seq(c, a, b)
    while True:
        try: return S.ramp(c, a, b, n, 0.2, 0.2)
        except ValueError: n += 2


def _sfx_for(clip, res):
    m = E.meta(clip)[min(res + 2, len(E.meta(clip)) - 1)]
    call = (m[1] or "").upper()
    if "BOWLED" in call: return [("stumps", 0, 0.35), ("groan", 10, 0.22)]
    if "SIX" in call: return [("six", 4, 0.3)]
    if "FOUR" in call: return [("cheer", 4, 0.28)]
    if "OUT" in call or "CAUGHT" in call or "LBW" in call or "STUMPED" in call: return [("ooh", 0, 0.3), ("groan", 12, 0.2)]
    return []


def _music(name, seed=None):
    """New chiptune at 150 bpm or more (the look rule; music.pick's "fast" starts at 140), never one used in the last
    14 videos, logged to stats/music-used.csv the way music.pick logs."""
    import csv, datetime, random
    used = set(M.recent())
    while True:
        s = seed or random.randint(1000, 999999)
        if not seed and f"chip-{s}" in used: continue
        path, info = M.chiptune(s)
        if seed or info["bpm"] >= 150: break
        os.remove(path)
    new = not os.path.exists(M.LOG)
    with open(M.LOG, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new: w.writerow(["date", "video", "track", "bpm", "mode"])
        w.writerow([datetime.date.today().isoformat(), name, info["name"], info.get("bpm", ""), info.get("mode", "")])
    print("music for", name, "->", info["name"], info.get("bpm"), "bpm", info.get("mode"), flush=True)
    return path, info


def build(spec, sheet=False):
    name = spec["name"]; beats = spec["beats"]; voiced = any(b.get("say") or b.get("say_after") for b in beats) or bool(spec.get("outro_say"))
    vo = []          # (frame, wav path)
    if voiced:
        from . import voice as V
    flat = []; starts = []; TL = []; sfx = []; hook = {}
    for k, b in enumerate(beats):
        c = b["clip"]; ball, field, res, n, run = _phases(c)
        pre = min(b.get("pre", 40), ball - run); hold = b.get("hold", 45)
        t0 = len(flat); starts.append(t0)
        if not b.get("keep_box") and not b.get("nobox"): TL.append((t0, _lines(b["lines"]), b.get("cy", 1400)))   # 26 Dec keep_box: the last box stays up into this ball
        if k == 0: hook = dict(release_s=round(pre / E.FPS, 2))
        if b.get("say"):
            p, d = V.say(b["say"], f"{VO_DIR}{name}-{k}a.wav"); vo.append((t0 + 2, p, d))
        if field is not None:
            flat += [(f, "field" if b.get("nobox") else "bat") for f in E.seq(c, ball - pre, field)]   # 27 Dec nobox: no text on this ball (e.g. the bowling view, which has no empty space)
            if b.get("bat_sfx", True): sfx.append((len(flat) - 1, "bat", 0.25))
            flat += [(f, "field") for f in _ramp(c, field, res, b.get("flight", 30))]
            view = "res"
        else:
            flat += [(f, "bat") for f in E.seq(c, ball - pre, res)]
            if b.get("bat_sfx", True) and not (E.meta(c)[min(res + 2, n - 1)][1] or "").upper().startswith("BOWLED"):
                sfx.append((len(flat) - 2, "bat", 0.3))
            view = "bat"
        r0 = len(flat)
        if b.get("after"):      # 25 Dec: the box steps to new lines from the result (e.g. the batter's excuse after he's bowled)
            TL.append((r0 + b.get("after_dt", 6), _lines(b["after"]), b.get("cy", 1400)))
        for dt, ls in b.get("steps", []):   # 26 Dec: more steps from the result while the footage runs on (no freeze under the last line)
            TL.append((r0 + dt, _lines(ls), b.get("cy", 1400)))
        for nm, dt, g in _sfx_for(c, res): sfx.append((r0 + dt, nm, g))
        if b.get("say_after"):
            p, d = V.say(b["say_after"], f"{VO_DIR}{name}-{k}b.wav"); vo.append((r0 + 4, p, d))
            hold = max(hold, int(d * E.FPS) + 10)
        hold = min(hold, n - 1 - res)
        flat += [(f, view) for f in E.seq(c, res, res + hold)]
    END = len(flat)
    outro = _lines(spec["outro"]) if spec.get("outro") else None
    ON = spec.get("outro_hold", 66) if outro else 0
    if spec.get("outro_say"):
        p, d = V.say(spec["outro_say"], f"{VO_DIR}{name}-out.wav"); vo.append((END + 4, p, d))
    free = 0                                    # the closing line stays up until the last spoken word is out
    for f, p, d in vo: free = max(f, free) + int(d * E.FPS) + 5
    if vo and outro: ON = max(ON, free - END + 12)
    CN = spec.get("card_frames", 0)     # 25 Dec: optional closing card drawn by spec['card'](k) after the closing line
    N = END + ON + CN
    views = [v for _, v in flat]
    # the closing box never covers the game's own result call: in the batting view it takes the dialog box's place in
    # the grass; after a field view it sits in the empty band between the scoreboard and the top of the ground
    OCY = spec.get("outro_cy", TL[-1][2] if views[-1] == "bat" else 450)
    TAG = E.panel([("VOICED BY AI", 34, COL["gold"])], bg=E.INK, pad=14) if voiced and spec.get("tag", True) else None   # tag=False: Michael, 24 Dec, how-to video
    if spec.get("flag"):   # 26 Dec: fixed FLASHBACK tag for a recreated moment (13 Dec look: ink, gold text, never animated)
        TAG = E.panel([(spec["flag"], 34, COL["gold"])], bg=E.INK, pad=14)

    def alpha(i):
        if views[i] != "bat": return 0
        d = min((abs(i - j) for j in range(max(0, i - FADE), min(END, i + FADE + 1)) if views[j] != "bat"), default=99)
        return 1.0 if d > FADE else d / (FADE + 1)

    def seg_of(i): return max(k for k, s in enumerate(starts) if s <= i)

    def box(i):
        n = max(j for j, (s, _, _) in enumerate(TL) if s <= i); s, ls, cy = TL[n]
        chars = None if n == 0 else len(ls[0][0]) + 2 * max(0, i - s - 2)
        o = E.panel(ls, chars=chars, minw=(TAG.width - 24) if TAG else 0, **KW)
        return o, cy

    def draw(i):
        if CN and i >= END + ON:
            k = i - END - ON; c = spec["card"](k)
            return E.Image.blend(draw(END + ON - 1), c, (k + 1) / TR) if k < TR else c   # soft blend into the card
        if i >= END:
            g = E.fr(*flat[-1][0]).convert("RGB"); k = i - END
            dim = E.Image.new("RGB", g.size, (12, 10, 18)); D = spec.get("outro_dim", 4)     # 25 Dec: a slower dim keeps the picture changing under the closing line
            g = E.Image.blend(g, dim, [0.2, 0.38, 0.52, 0.6][min(k, 3)] if D <= 4 else 0.6 * min(1, (k + 1) / D))
            o = E.panel(outro, chars=len(outro[0][0]) + max(0, k - 2) * 2, minw=(TAG.width - 24) if TAG else 0, **KW)
            E.paste(g, o, CX, OCY)
            if TAG: E.paste(g, TAG, CX, OCY - (o.height - 12) / 2 - (TAG.height - 12) / 2 + 2)   # 26 Dec: the fixed tag (FLASHBACK or VOICED BY AI) stays on the closing box
            return g
        g = E.fr(*flat[i][0]).convert("RGB")
        si = seg_of(i); k = i - starts[si]
        if si > 0 and k < TR // 2:
            g = E.Image.blend(E.fr(*flat[starts[si] - 1][0]).convert("RGB"), g, 0.5 + (k + 1) / TR)
        nxt = starts[si + 1] if si + 1 < len(starts) else None
        if nxt and nxt - i <= TR // 2:
            j = TR // 2 - (nxt - i) + 1; g = E.Image.blend(g, E.fr(*flat[nxt][0]).convert("RGB"), j / TR)
        if i - starts[si] >= TR // 2 and not (nxt and nxt - i <= TR // 2) and beats[si].get("fx"):
            beats[si]["fx"](g, flat[i][0][1], views[i])      # the beat's own marks on the footage (e.g. the tapped button)
        a = alpha(i)
        if a > 0:
            o, cy = box(i)
            layer = E.Image.new("RGBA", g.size, (0, 0, 0, 0))
            E.paste(layer, o, CX, cy)
            if TAG: E.paste(layer, TAG, CX, cy - (o.height - 12) / 2 - (TAG.height - 12) / 2 + 2)
            if a < 1: layer.putalpha(layer.getchannel("A").point(lambda v: int(v * a)))
            g = g.convert("RGBA"); g.alpha_composite(layer); g = g.convert("RGB")
        return g

    secs = N / E.FPS
    # voice lines never overlap: each starts at its anchor or 5 frames after the line before it, whichever is later
    sched = []; free = 0
    for f, p, d in vo:
        at = max(f, free); sched.append((at, p, d, at - f)); free = at + int(d * E.FPS) + 5
    vo = [(a, p, d) for a, p, d, _ in sched]
    print(name, N, f"{secs:.1f}s", "starts", starts, "end", END, "voiced" if voiced else "", [(a, round(d, 2)) for a, _, d in vo])
    for a, p, d, late in sched:
        if late > 12: print(f"  VOICE LATE: {os.path.basename(p)} starts {late} frames after its cue (frame {a}): shorten the line before it or lengthen the hold")
    if vo and vo[-1][0] + vo[-1][2] * E.FPS > N - 6: print(f"  VOICE RUNS OFF THE END by {vo[-1][0] + vo[-1][2] * E.FPS - N + 6:.0f} frames: raise outro_hold")
    if sheet:
        picks = sorted(set([0, 8, 20] + [s + d for s in starts for d in (0, 30)] + [i for i in range(0, N, 22)] + [END - 1, N - 1]))
        return E.sheet(N, draw, [p for p in picks if 0 <= p < N][:30], f"/tmp/{name}_sheet.png")
    if spec.get("music_file"): path, info = spec["music_file"], spec.get("music_info", {})   # 25 Dec: a track made for this video
    else: path, info = _music(name, spec.get("music_seed"))
    mix = E.Mix(N); E.music_bed(mix, path, N, vol=0.5 if voiced else 0.7)
    for f, nm, g in sfx:
        p = M.sfx(nm)
        if os.path.exists(p): mix.put(E.load_wav(p), f, g * (0.7 if voiced else 1))
    vmix = None
    if voiced:
        vmix = E.Mix(N)
        for f, p, d in vo: vmix.put(E.load_wav(p), f, 1.0)
    out = os.path.join(ROOT, spec.get("out", "videos"), name + ".mp4")
    E.render(out, N, draw, mix, voice=vmix)
    lay = out.rsplit(".", 1)[0] + "-layout.json"
    rep = json.load(open(lay))
    rep["hook"] = dict(hook, text_on_frame0=True, voiced=voiced, seconds=round(secs, 1), music=info.get("name"))
    json.dump(rep, open(lay, "w"), indent=1)
    return out
