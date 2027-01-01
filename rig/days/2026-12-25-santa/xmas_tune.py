# 25 Dec (Michael: "make the chiptune more Christmas-esque"): a new chiptune arrangement of Jingle Bells' chorus
# (James Lord Pierpont, 1857: public domain), written note by note here, with sleigh bells and a bell countermelody.
# Same soft tones as music.chiptune (sine/triangle, low-passed) so it isn't piercing.
import sys, os, numpy as np; sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import music as M
SR = M.SR
BPM = 156; Q = 60 / BPM
# (midi, beats); C major, melody around C5
E, F, G, C, D, Cl = 76, 77, 79, 72, 74, 72
A1 = [(E,1),(E,1),(E,2), (E,1),(E,1),(E,2), (E,1),(G,1),(C,1.5),(D,.5), (E,4)]
A2 = [(F,1),(F,1),(F,1.5),(F,.5), (F,1),(E,1),(E,1),(E,.5),(E,.5)]
B1 = [(E,1),(D,1),(D,1),(E,1), (D,2),(G,2)]
B2 = [(G,1),(G,1),(F,1),(D,1), (C,4)]
MEL = A1 + A2 + B1 + A1 + A2 + B2
CHORDS = ["C","C","C","C","F","C","G7","G","C","C","C","C","F","C","G","C"]
ROOT = {"C": 48, "F": 53, "G": 43, "G7": 43}
TRI = {"C": [60, 64, 67], "F": [60, 65, 69], "G": [59, 62, 67], "G7": [59, 62, 65]}
def hz(m): return 440 * 2 ** ((m - 69) / 12)
def tri(f, t): return 2 * np.abs(2 * ((f * t) % 1) - 1) - 1
def soft(f, t, w): return w * np.sin(2 * np.pi * f * t) + (1 - w) * tri(f, t)
def env(n, a=0.004, rel=0.2, sus=0.5):
    t = np.arange(n) / SR; e = np.minimum(1, t / a) * (np.exp(-t / rel) * (1 - sus) + sus)
    k = min(n, int(0.006 * SR)); e[-k:] *= np.linspace(1, 0, k); return e.astype(np.float32)
def make(seconds=20, path=None):
    rng = np.random.default_rng(1857)
    L = int((seconds + 2) * SR); lead, bass, arp, bell, drm = (np.zeros(L, np.float32) for _ in range(5))
    def put(b, x, t0):
        i = int(t0 * SR); e = min(len(b), i + len(x))
        if e > i: b[i:e] += x[:e - i]
    intro = 4 * Q   # one bar of sleigh bells and bass first
    # melody, looped
    t = intro
    while t < seconds:
        for m, b in MEL:
            n = int(b * Q * SR * 0.92); tt = np.arange(n) / SR
            vib = 1 + 0.005 * np.sin(2 * np.pi * 6 * tt)
            put(lead, 0.3 * soft(hz(m) * vib, tt, 0.55) * env(n, rel=0.3, sus=0.55), t)
            t += b * Q
            if t >= seconds: break
    bars = int(seconds / (4 * Q)) + 2
    for bar in range(bars):
        t0 = bar * 4 * Q; ch = CHORDS[(bar - 1) % 16] if bar >= 1 else "C"
        r = ROOT[ch]
        for k in range(4):   # oom-pah bass: root, fifth
            n = int(Q * SR * 0.85); tt = np.arange(n) / SR
            put(bass, 0.42 * tri(hz(r + (7 if k % 2 else 0)), tt) * env(n, rel=0.15, sus=0.4), t0 + k * Q)
        for k in range(8):   # off-beat chord stabs
            if k % 2 == 1:
                n = int(Q / 2 * SR * 0.8); tt = np.arange(n) / SR
                x = sum(soft(hz(m), tt, 0.8) for m in TRI[ch]) / 3
                put(arp, 0.16 * x * env(n, rel=0.06, sus=0.1), t0 + k * Q / 2)
        if bar >= 1 and bar % 2 == 1:   # a glockenspiel-like bell on the 'and' of beat 4: chord top, an octave up
            n = int(1.2 * SR); tt = np.arange(n) / SR
            m = TRI[ch][2] + 12
            put(bell, 0.12 * (np.sin(2 * np.pi * hz(m) * tt) + 0.3 * np.sin(2 * np.pi * hz(m) * 2.76 * tt)) * np.exp(-tt * 4), t0 + 3.5 * Q)
        for k in range(8):   # sleigh bells: short shaken noise on every eighth, accent on the beat
            n = int(0.06 * SR); tt = np.arange(n) / SR
            x = rng.uniform(-1, 1, n) * np.exp(-tt * 60) * (0.07 if k % 2 == 0 else 0.045)
            put(drm, x, t0 + k * Q / 2)
        if bar >= 1:
            for k in (0, 2):   # soft kick
                n = int(0.16 * SR); tt = np.arange(n) / SR; f = 140 * np.exp(-tt * 30) + 45
                put(drm, 0.7 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 14), t0 + k * Q)
    from scipy.signal import butter, sosfilt
    bells = sosfilt(butter(2, [2500, 6000], btype="band", fs=SR, output="sos"), drm * 0).astype(np.float32)
    mix = sosfilt(butter(2, 4200, fs=SR, output="sos"), lead + bass + arp + bell + drm).astype(np.float32)
    mix = mix / max(1e-6, np.abs(mix).max()) * 0.8
    mix = mix[:int(seconds * SR)]; mix[-int(0.6 * SR):] *= np.linspace(1, 0, int(0.6 * SR))
    path = path or os.path.join(M.OUT, "xmas-jingle-1.wav")
    M._write(path, mix); return path, dict(name="xmas-jingle-1", bpm=BPM, mode="major", key=60)
if __name__ == "__main__":
    p, i = make(); print(p, i, "bright", M.bright(p))
