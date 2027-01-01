"""Checks a finished video before Michael sees it. Produces a report and a contact sheet for the reviewer.

  python3 -m pcc_rig.qa videos/2026-12-09-a-name.mp4

Hard fails: wrong size or frame rate, no audio, any silence over 0.3 s, black frames, length outside
8 to 25 s (35 voiced). Freezes over 1.5 s are listed for the reviewer to judge (a held result can be on purpose).
The contact sheet shows the first 2 seconds every 0.25 s, then one frame a second, with the areas TikTok
covers shaded red (on-screen text must sit outside them) and a blue centre line (every text box must be
centred on it). Text layout is also a hard check: render() logs every overlay that is off-centre, too wide
or outside the safe area to <video>-layout.json, and any entry there is a fail. So is any smash cut inside a play
(a jump forward within one clip; render() logs these too).
"""
import json, os, re, subprocess, sys
from PIL import Image, ImageDraw
from .edit import SAFE, W, H


def _probe(p):
    j = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", p]))
    v = next((s for s in j["streams"] if s["codec_type"] == "video"), {})
    a = next((s for s in j["streams"] if s["codec_type"] == "audio"), None)
    num, den = (v.get("r_frame_rate") or "0/1").split("/")
    return dict(w=v.get("width"), h=v.get("height"), fps=round(int(num) / int(den), 2), dur=float(j["format"]["duration"]), audio=bool(a))


def _filter(p, vf=None, af=None):
    cmd = ["ffmpeg", "-hide_banner", "-nostats", "-i", p] + (["-vf", vf] if vf else []) + (["-af", af] if af else []) + ["-f", "null", "-"]
    return subprocess.run(cmd, capture_output=True, text=True).stderr


def check(p, sheet_path=None):
    r = _probe(p)
    fails, notes = [], []
    if (r["w"], r["h"]) != (W, H): fails.append(f"size {r['w']}x{r['h']}, want {W}x{H}")
    if abs(r["fps"] - 30) > 0.1: fails.append(f"frame rate {r['fps']}")
    lay0 = p.rsplit(".", 1)[0] + "-layout.json"
    hook = (json.load(open(lay0)).get("hook") if os.path.exists(lay0) else None) or {}
    voiced = bool(hook.get("voiced"))
    top = 35 if voiced else 40 if 'trailer' in os.path.basename(p) else 25      # 23 Dec: a voiced short may run longer; Instagram's 16 s+ posts did best
    if not 8 <= r["dur"] <= top: fails.append(f"length {r['dur']:.1f}s (want 8 to {top})")
    # 23 Dec hook check (pcc_rig.short writes it): the headline is complete on frame 0 and the ball is released inside 2 s
    if hook:
        if not hook.get("text_on_frame0"): fails.append("hook: the first box is not complete on frame 0")
        if hook.get("release_s", 0) > 2.0: fails.append(f"hook: ball released at {hook['release_s']}s (max 2.0): trim the run-up")
    if not r["audio"]:
        fails.append("no audio")
    else:
        s = _filter(p, af="silencedetect=noise=-40dB:d=0.3")
        sil = [(float(a), float(b)) for a, b in zip(re.findall(r"silence_start: ([\d.]+)", s), re.findall(r"silence_end: ([\d.]+)", s))]
        tail = re.findall(r"silence_start: ([\d.]+)", s)
        if len(tail) > len(sil): sil.append((float(tail[-1]), r["dur"]))
        if sil: fails.append("silence (music stops) at " + ", ".join(f"{a:.1f}-{b:.1f}s" for a, b in sil))
        l = _filter(p, af="ebur128")
        li = re.findall(r"I:\s+(-?[\d.]+) LUFS", l)
        r["lufs"] = float(li[-1]) if li else None
    b = _filter(p, vf="blackdetect=d=0.1:pix_th=0.06")
    bl = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", b)
    # 12 Dec (Michael: pixel audio sounded "piercing/squealing and annoying"; never again in any post). Share of the
    # audio's energy above 1.5 kHz (of 150 Hz-10 kHz). Soft new chiptune is under 1%; old pulse-wave mixes were 4-5%.
    if r.get("audio"):
        import numpy as np, subprocess
        raw = subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", p, "-ac", "1", "-ar", "48000", "-f", "f32le", "-"])
        x = np.frombuffer(raw, np.float32); X = np.abs(np.fft.rfft(x)) ** 2; f = np.fft.rfftfreq(len(x), 1 / 48000)
        hi = 100 * X[(f > 1500) & (f < 10000)].sum() / max(1e-9, X[(f > 150) & (f < 10000)].sum())
        r["bright"] = round(float(hi), 2)
        if voiced:      # a voice has energy up there by nature: judge the music and sfx stem that render() measured
            r["bright_music"] = hi = json.load(open(lay0)).get("bright_music", hi)
        if hi > 3.0: fails.append(f"audio too bright/piercing ({hi:.1f}% above 1.5 kHz, max 3): pick softer music, lower the sfx")
    if bl: fails.append("black frames at " + ", ".join(f"{float(a):.1f}-{float(c):.1f}s" for a, c in bl))
    fz = _filter(p, vf="freezedetect=n=0.002:d=1.5")
    fs = re.findall(r"freeze_start: ([\d.]+)", fz); fe = re.findall(r"freeze_end: ([\d.]+)", fz)
    if fs: notes.append("still picture (check it's on purpose) at " + ", ".join(f"{float(a):.1f}-{float(c):.1f}s" for a, c in zip(fs, fe + [str(r['dur'])])))
    lay = p.rsplit(".", 1)[0] + "-layout.json"
    if os.path.exists(lay):
        L = json.load(open(lay))
        for q in L.get("problems", []):
            fails.append(f"text layout: {q['why']} ({q['w']}x{q['h']} box at {q['cx']},{q['cy']})")
        for c in L.get("cuts", []):
            fails.append(f"smash cut inside a play at {c['at']}s ({c['clip']} frame {c['frm']} -> {c['to']}): keep it continuous, speed it up with style.ramp")
    else:
        fails.append("no layout report (render with pcc_rig.edit.render so text centring and safe area are checked)")
    r.update(passed=not fails, fails=fails, notes=notes)
    if sheet_path:
        r["sheet"] = sheet(p, r["dur"], sheet_path)
    return r


def sheet(p, dur, path):
    times = [i * 0.25 for i in range(9)] + [float(t) for t in range(3, int(dur) + 1)]
    times = [t for t in times if t < dur - 0.05] + [dur - 0.1]
    tw, th, cols = 216, 384, 8
    s = Image.new("RGB", (cols * tw, ((len(times) + cols - 1) // cols) * (th + 18)), "white")
    d = ImageDraw.Draw(s)
    for j, t in enumerate(times):
        raw = subprocess.check_output(["ffmpeg", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", p, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"])
        if len(raw) < W * H * 3:     # 15 Dec: audio can run a frame past the video; step back to the last frame
            raw = subprocess.check_output(["ffmpeg", "-loglevel", "error", "-sseof", "-0.2", "-i", p, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"])
        im = Image.frombytes("RGB", (W, H), raw).convert("RGBA")
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); o = ImageDraw.Draw(ov)
        o.rectangle([0, SAFE["bottom"], W, H], fill=(255, 0, 0, 55)); o.rectangle([SAFE["right"], 600, W, SAFE["bottom"]], fill=(255, 0, 0, 55))
        o.rectangle([0, 0, W, SAFE["top"]], fill=(255, 0, 0, 40))
        o.line([W // 2, 0, W // 2, H], fill=(0, 200, 255, 150), width=4)   # centre line: every text box must be symmetrical about it
        im = Image.alpha_composite(im, ov).convert("RGB").resize((tw, th))
        x, y = (j % cols) * tw, (j // cols) * (th + 18)
        s.paste(im, (x, y + 18)); d.text((x + 4, y + 2), f"{t:.2f}s", fill="black")
    s.save(path)
    return path


if __name__ == "__main__":
    for v in sys.argv[1:]:
        r = check(v, v.rsplit(".", 1)[0] + "-qa.png")
        print(json.dumps(r, indent=1))
