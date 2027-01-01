"""Soundtrack for a Let's Play episode: AI voice lines over soft, constant chiptune (no ducking).
Run after build.py and say.py. Paths are the ones used on 23 Dec 2026; change them at the top."""
import json, os, subprocess, sys, numpy as np, soundfile as sf
from scipy.signal import resample_poly
EP = '/home/claude/ep3'; VO = '/home/claude/ep3/vo'; RIG = '/home/claude/pcc-social/rig'; OUT = sys.argv[1]
SEED = 5127                      # music.chiptune seed (155 bpm, mixolydian). Pick a new one per episode.
MUSIC_LEVEL = 0.16               # against voice at 0.9: soft the whole way through
sys.path.insert(0, RIG); os.environ['PCC_MUSIC'] = EP + '/music/'
from pcc_rig import music
SR = 44100
tl = json.load(open(EP + '/voice/timeline.json')); total = tl['total']; n = int(total * SR)
path, info = music.chiptune(SEED, total + 0.5)
m, _ = sf.read(path); m = np.pad(m.astype(np.float32), (0, max(0, n - len(m))))[:n]
m[-int(1.5 * SR):] *= np.linspace(1, 0, int(1.5 * SR)) ** 2
vo = np.zeros(n, np.float32)
for key, t0 in tl['starts'].items():
    v, sr = sf.read(f'{VO}/{key}.wav'); v = resample_poly(v.astype(np.float32), 147, 80)   # Kokoro is 24 kHz
    a = int((t0 + (0.2 if 'cover' in key else 0.6 if 'cold' in key else 0.35)) * SR); e = min(n, a + len(v)); vo[a:e] += v[:e - a]
    nxt = [t for t in tl['starts'].values() if t > t0]
    print(key, round(a / SR, 2), 'spare before next scene', round((min(nxt) if nxt else total) - e / SR, 2))   # must stay above 0
x = vo / np.abs(vo).max() * 0.9 + m / np.abs(m).max() * MUSIC_LEVEL
sf.write(EP + '/mix.wav', x / np.abs(x).max() * 0.89, SR)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', EP + '/voice/video.mp4', '-i', EP + '/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                '-c:a', 'aac', '-b:a', '192k', '-af', 'loudnorm=I=-15:TP=-1.5:LRA=11', OUT], check=True)
