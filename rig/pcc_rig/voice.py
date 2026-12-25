"""AI voice lines for shorts and Let's Play (23 Dec 2026). One narrator for everything we voice, so the
account has a recognisable voice: Kokoro `bm_george` (offline, British male; Kokoro has no Australian voice),
speed 1.1, the voice Michael picked for Let's Play episode 1.

  from pcc_rig import voice
  wav, secs = voice.say("He's waited five hours for this.", "/tmp/rig/vo/duck-1.wav")

Model files (120 MB, not kept in the repo) are fetched once per session from the kokoro-onnx GitHub release
into /tmp/kokoro (set PCC_KOKORO to move them). `python3 -m pcc_rig.voice "some words"` speaks a test line.

Writing for the voice (Michael, 23 Dec): casual, a bit snarky and fun, commentary-like, lightly Australian
in wording, not overdone. Keep a line under about 2.4 s (7 or 8 words) if it has to finish before the ball
is bowled. Spell numbers the way they are said ("ninety nine", "sixty one overs").
"""
import os, subprocess, sys

DIR = os.environ.get("PCC_KOKORO", "/tmp/kokoro")
REL = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"
FILES = {"kokoro.onnx": "kokoro-v1.0.int8.onnx", "voices.bin": "voices-v1.0.bin"}
VOICE = "bm_george"
SPEED = 1.1
# Words the voice gets wrong, and how to write them so it says them right (add to this as they turn up)
SAY_AS = {"mistimed": "miss timed", "Phillipe": "Fillipy"}      # Let's Play episode 2 notes, 23 Dec
_K = None


def setup():
    """Install kokoro-onnx and fetch the model files if they are not there yet."""
    try:
        import kokoro_onnx, soundfile  # noqa: F401
    except ImportError:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "--break-system-packages", "-q", "kokoro-onnx", "soundfile"])
    os.makedirs(DIR, exist_ok=True)
    for local, remote in FILES.items():
        p = os.path.join(DIR, local)
        if not os.path.exists(p) or os.path.getsize(p) < 1_000_000:
            subprocess.check_call(["curl", "-sL", "-o", p, REL + remote])
    return DIR


def _k():
    global _K
    if _K is None:
        setup()
        from kokoro_onnx import Kokoro
        _K = Kokoro(os.path.join(DIR, "kokoro.onnx"), os.path.join(DIR, "voices.bin"))
    return _K


def say(text, out, voice=VOICE, speed=SPEED, lang="en-gb"):
    """Speak `text` to a wav at `out`. Returns (path, seconds). Cached: the same words are not voiced twice."""
    import soundfile as sf
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    stamp = out + ".txt"
    for a, b in SAY_AS.items():
        text = text.replace(a, b).replace(a.capitalize(), b.capitalize())
    key = f"{voice}|{speed}|{text}"
    if os.path.exists(out) and os.path.exists(stamp) and open(stamp).read() == key:
        info = sf.info(out)
        return out, info.frames / info.samplerate
    s, sr = _k().create(text, voice=voice, speed=speed, lang=lang)
    sf.write(out, s, sr)
    open(stamp, "w").write(key)
    return out, len(s) / sr


if __name__ == "__main__":
    p, d = say(" ".join(sys.argv[1:]) or "Padded up since breakfast. Out first ball.", "/tmp/rig/vo/test.wav")
    print(p, round(d, 2), "s")
