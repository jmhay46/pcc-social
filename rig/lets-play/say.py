"""Voice every line of an episode script with the shared narrator (pcc_rig.voice: Kokoro bm_george, speed 1.1).

  python3 say.py epN/script.json vo            ->  vo/<scene>.wav for each line, and each line's length

23 Dec: uses pcc_rig.voice, so shorts and Let's Play have the same voice, the model files fetch themselves
and a line that has not changed is not voiced again. An old call with a voice name in the middle
(say.py script.json bm_george vo) still works.
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from pcc_rig import voice

args = sys.argv[1:]
lines = json.load(open(args[0])); out = args[-1]; v = args[1] if len(args) > 2 else voice.VOICE
for key, text in lines.items():
    p, d = voice.say(text, f"{out}/{key}.wav", voice=v)
    print(key, round(d, 2))
