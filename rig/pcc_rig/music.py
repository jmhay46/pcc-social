"""Music and sound effects. Only the game's own music, or new chiptune made here; never copyrighted audio.

Variety rule (Michael): don't keep using the same few songs. pick() never repeats a track used in the
last 14 videos (stats/music-used.csv), mixes game tracks with brand-new chiptune, and logs what it picked.
"""
import asyncio, base64, csv, datetime, os, random, wave
import numpy as np

SR = 44100
OUT = os.environ.get("PCC_MUSIC", "/tmp/rig/music/")
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # repo root
LOG = os.path.join(ROOT, "stats", "music-used.csv")
NO_REPEAT = 14

_HOOK = """()=>{const o=OfflineAudioContext.prototype.startRendering;OfflineAudioContext.prototype.startRendering=function(){return o.call(this).then(b=>{window.__buf=b;return b})}}"""
_DUMP = """()=>{const b=window.__buf;const n=b.length,a=b.getChannelData(0),c=b.numberOfChannels>1?b.getChannelData(1):a;const i=new Int16Array(n);for(let k=0;k<n;k++)i[k]=Math.max(-1,Math.min(1,(a[k]+c[k])/2))*32767;const u=new Uint8Array(i.buffer);let s='';for(let k=0;k<u.length;k+=32768)s+=String.fromCharCode.apply(null,u.subarray(k,k+32768));return btoa(s)}"""
SFX = {"bat": "audio.knock(1,.9)", "swing": "audio.swing()", "stumps": "audio.stumps()", "six": "audio.crowd('roar')",
       "groan": "audio.crowd('groan')", "cheer": "audio.crowd('cheer')", "ooh": "audio.crowd('ooh')", "applause": "audio.crowd('applause')"}


def _save(path, b64):
    x = np.frombuffer(base64.b64decode(b64), np.int16)
    _write(path, x.astype(np.float32) / 32767)


def _write(path, x):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    w = wave.open(path, "wb")
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes()); w.close()


async def _render_game(secs=40):
    from playwright.async_api import async_playwright
    from .record import boot
    out = {}
    async with async_playwright() as p:
        b, pg, errs = await boot(p)
        await pg.evaluate(_HOOK)
        tracks = await pg.evaluate("()=>audio.musTracks().map(t=>[t.name,t.bpm,t.mode])")
        for i, (name, bpm, mode) in enumerate(tracks):
            await pg.evaluate(f"()=>audio.musicTest({i},{secs})")
            path = os.path.join(OUT, f"game-{i:02d}.wav")
            _save(path, await pg.evaluate(_DUMP))
            out[f"game-{i:02d}"] = dict(path=path, name=name, bpm=bpm, mode=mode)
        await b.close()
        for n, call in SFX.items():
            b, pg, errs = await boot(p)
            await pg.evaluate(_HOOK)
            await pg.evaluate("()=>{window.__off=null;window.AudioContext=window.webkitAudioContext=function(){return window.__off=new OfflineAudioContext(2,44100*5,44100)}}")
            await pg.evaluate("()=>{audio.unlock()}")
            await pg.evaluate(f"()=>{{const c=window.__off;if(!c)return;c.suspend(.1).then(()=>{{{call};c.resume()}});return c.startRendering().then(()=>1)}}")
            try:
                _save(os.path.join(OUT, f"sfx-{n}.wav"), await pg.evaluate(_DUMP))
            except Exception as e:  # a missing sound shouldn't stop the run
                print("sfx", n, "failed:", str(e)[:120])
            await b.close()
    return out


def game_tracks(secs=40, fresh=False):
    """Every music track in the dev build, rendered once per machine (cached in OUT, about 2 minutes
    the first time). Returns {id: info}. The game has 13 tracks (Dec 2026)."""
    import json
    idx = os.path.join(OUT, "game-index.json")
    if not fresh and os.path.exists(idx):
        d = json.load(open(idx))
        if all(os.path.exists(v["path"]) for v in d.values()):
            return d
    d = asyncio.run(_render_game(secs))
    json.dump(d, open(idx, "w"), indent=1)
    return d


def sfx(name):
    """Path of a game sound effect (bat, swing, stumps, six, groan, cheer, ooh, applause). Run game_tracks() first."""
    return os.path.join(OUT, f"sfx-{name}.wav")


# ---------------------------------------------------------------- new chiptune
SCALES = {"major": [0, 2, 4, 5, 7, 9, 11], "minor": [0, 2, 3, 5, 7, 8, 10], "dorian": [0, 2, 3, 5, 7, 9, 10],
          "mixolydian": [0, 2, 4, 5, 7, 9, 10]}
PROGS = [[0, 5, 3, 4], [0, 3, 4, 4], [0, 4, 5, 3], [5, 3, 0, 4], [0, 6, 5, 4], [0, 3, 0, 4], [0, 5, 1, 4], [0, 2, 3, 4]]


def chiptune(seed, seconds=30):
    """A new chiptune track from a seed: key, mode, tempo, chords, melody, arp and drum pattern all vary.
    Same seed -> same track. Returns (path, info)."""
    r = random.Random(seed)
    rng = np.random.default_rng(seed)
    mode = r.choice(list(SCALES))
    sc = SCALES[mode]
    root = r.randint(45, 56)
    bpm = r.choice([124, 128, 132, 136, 140, 145, 150, 155])
    prog = r.choice(PROGS)
    # 12 Dec (Michael: pixel music was "piercing/squealing"): no thin pulse waves any more. Lead and arp are soft
    # triangle/sine tones an octave lower, hats are quieter, no tanh drive, and the mix is low-passed at the end.
    lead_mix = r.choice([0.35, 0.5, 0.65])   # sine vs triangle in the lead: still varies by seed
    arp_pat = r.choice([[0, 1, 2, 1], [0, 1, 2, 3], [0, 2, 1, 2], [2, 1, 0, 1], [0, 0, 1, 2]])
    swing = r.choice([0, 0, 0.08])
    B = 60 / bpm; S = B / 4
    bars = int(np.ceil(seconds / (4 * B))) + 1
    L = int(bars * 4 * B * SR) + SR
    lead, bass, arp, drm = (np.zeros(L, np.float32) for _ in range(4))

    def hz(m): return 440 * 2 ** ((m - 69) / 12)
    def sq(f, t, d=0.5): return np.where((f * t) % 1 < d, 1.0, -1.0)
    def tri(f, t): return 2 * np.abs(2 * ((f * t) % 1) - 1) - 1
    def soft(f, t, w): return w * np.sin(2 * np.pi * f * t) + (1 - w) * tri(f, t)
    def env(n, a=0.002, rel=0.08, sus=0.6):
        t = np.arange(n) / SR
        e = (np.minimum(1, t / a) * (np.exp(-t / rel) * (1 - sus) + sus)).astype(np.float32)
        k = min(n, int(0.006 * SR)); e[-k:] *= np.linspace(1, 0, k)
        return e
    def put(buf, x, t0):
        i = int(t0 * SR); e = min(len(buf), i + len(x))
        if e > i: buf[i:e] += x[: e - i]
    def deg(d, octv=0):  # scale degree -> midi
        return root + 12 * octv + sc[d % 7] + 12 * (d // 7)

    # a 2-bar motif, repeated with variation: catchy but new each seed
    motif = []  # (step 0..31 over two bars, scale degree, length in steps)
    d, k = r.choice([0, 2, 4]), 0
    while k < 32:
        ln = r.choice([1, 2, 2, 2, 3, 4])
        if r.random() < 0.8:
            d = max(-2, min(9, d + r.choice([-2, -1, -1, 0, 1, 1, 2, 3])))
            motif.append((k, d, ln))
        k += ln
    intro = r.choice([1, 2])
    kick = r.choice([[0, 8], [0, 8, 10], [0, 6, 8], [0, 4, 8, 12]])
    for bar in range(bars):
        t0 = bar * 4 * B
        ch = prog[bar % 4]
        chord = [deg(ch), deg(ch + 2), deg(ch + 4)]
        for k in range(16):
            sw = swing * S if k % 2 else 0
            n = int(S * SR * 0.92); t = np.arange(n) / SR
            m = chord[arp_pat[k % 4] % 3] + 12 * ((k // 8) % 2)
            put(arp, 0.16 * soft(hz(m), t, 0.7) * env(n, a=0.004, rel=0.05, sus=0.12), t0 + k * S + sw)
        for k in range(8):
            n = int(2 * S * SR * 0.9); t = np.arange(n) / SR
            m = chord[0] - 12 + (12 if k % 2 else 0)
            put(bass, 0.4 * tri(hz(m), t) * env(n, rel=0.18, sus=0.6), t0 + k * 2 * S)
        if bar >= intro:
            half = (bar % 2) * 16
            shift = 0 if (bar // 4) % 2 == 0 else 2
            for (k, dd, ln) in motif:
                if not half <= k < half + 16:
                    continue
                n = int(ln * S * SR * 0.95); t = np.arange(n) / SR
                vib = 1 + 0.006 * np.sin(2 * np.pi * 6 * t)
                put(lead, 0.26 * soft(hz(deg(dd + shift, 0)) * vib, t, lead_mix) * env(n, a=0.008, rel=0.25, sus=0.5), t0 + (k - half) * S)
        full = bar >= intro
        for k in range(16):
            tt = t0 + k * S
            if k in kick and (full or k == 0):
                n = int(0.18 * SR); t = np.arange(n) / SR; f = 150 * np.exp(-t * 30) + 45
                put(drm, 0.85 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 14), tt)
            if full and k in (4, 12):
                n = int(0.14 * SR); put(drm, 0.3 * rng.uniform(-1, 1, n) * np.exp(-np.arange(n) / SR * 22), tt)
            if k % 2 == 0:
                n = int(0.03 * SR); put(drm, (0.05 if k % 4 == 2 else 0.03) * rng.uniform(-1, 1, n) * np.exp(-np.arange(n) / SR * 90), tt)
    from scipy.signal import butter, sosfilt
    mix = sosfilt(butter(2, 4200, fs=SR, output='sos'), lead + bass + arp + drm).astype(np.float32)
    mix = mix / max(1e-6, np.abs(mix).max()) * 0.8
    mix = mix[: int(seconds * SR)]
    mix[-int(0.5 * SR):] *= np.linspace(1, 0, int(0.5 * SR))
    path = os.path.join(OUT, f"chip-{seed}.wav")
    _write(path, mix)
    return path, dict(name=f"chip-{seed}", bpm=bpm, mode=mode, key=root)


# ---------------------------------------------------------------- variety
def recent(n=NO_REPEAT):
    if not os.path.exists(LOG):
        return []
    rows = list(csv.DictReader(open(LOG, encoding="utf-8")))
    return [r["track"] for r in rows[-n:]]


def bright(path):
    """% of a track's energy above 1.5 kHz (of 150 Hz-10 kHz): how piercing it sounds. Soft chiptune is under 1."""
    w = wave.open(path); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32); sr = w.getframerate()
    X = np.abs(np.fft.rfft(x)) ** 2; f = np.fft.rfftfreq(len(x), 1 / sr)
    return 100 * X[(f > 1500) & (f < 10000)].sum() / max(1e-9, X[(f > 150) & (f < 10000)].sum())


def pick(video, mood=None, prefer="any"):
    """Choose music for a video and log it. prefer: 'game', 'chip' or 'any'.
    Game tracks not used in the last 14 videos come first half the time; otherwise a brand-new chiptune.
    mood='fast' leans to tracks at 140 bpm or more, 'calm' to under 130. Returns (path, info)."""
    used = set(recent())
    tracks = {}
    try:
        tracks = game_tracks()
    except Exception as e:
        print("game music unavailable:", str(e)[:120])
    # 12 Dec: only the game's softer tracks (brightness <= 4, see bright()); the rest squeal on phone speakers
    tracks = {k: v for k, v in tracks.items() if bright(v["path"]) <= 4.0}
    free = {k: v for k, v in tracks.items() if k not in used}
    if mood == "fast":
        free = {k: v for k, v in free.items() if (v.get("bpm") or 0) >= 140} or free
    elif mood == "calm":
        free = {k: v for k, v in free.items() if (v.get("bpm") or 999) < 130} or free
    use_game = free and (prefer == "game" or (prefer == "any" and random.random() < 0.5))
    if use_game:
        k = random.choice(sorted(free))
        path, info = free[k]["path"], dict(free[k], name=k)
    else:
        seed = random.randint(1000, 999999)
        while f"chip-{seed}" in used:
            seed += 1
        path, info = chiptune(seed)
        if mood == "fast" and info["bpm"] < 140 or mood == "calm" and info["bpm"] >= 130:
            for s2 in range(seed + 1, seed + 40):
                p2, i2 = chiptune(s2)
                if (mood == "fast") == (i2["bpm"] >= 140):
                    os.remove(path); path, info = p2, i2; break
                os.remove(p2)
    new = not os.path.exists(LOG)
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    with open(LOG, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["date", "video", "track", "bpm", "mode"])
        w.writerow([datetime.date.today().isoformat(), video, info["name"], info.get("bpm", ""), info.get("mode", "")])
    print("music for", video, "->", info["name"], info.get("bpm"), "bpm", info.get("mode"), flush=True)
    return path, info
