# 27 Dec (Michael): "Day 2 of the Boxing Day Test may be over, but Pixel Cricket Club is just getting started": fun gameplay,
# cosmetics, fireworks, boundaries, wickets. LIVE build 918 only (PCC_PUBLIC=pcc-main), every item in it is on live.
# Ball 1 is the real stumps score (NZ 109/3, Ravindra 23, Rae 5); the ball itself, the over and the bowler are staged.
import sys, os, json; sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import short, edit as E
C = "/tmp/rig/clips/"
def bowl_clip(src="jgs-bowl-b1", dst="jgs-bowl-x"):   # the bowling clip's phases in the batting clips' words, for short.py
    os.makedirs(C + dst, exist_ok=True); m = json.load(open(f"{C}{src}/meta.json"))
    rel = next(i for i, x in enumerate(m) if x[0] == "flight"); res = next(i for i, x in enumerate(m) if x[0] == "result")
    out = [["runup" if i < rel else "ball" if i == rel else "field" if i < res else "result", "BOWLED!" if i >= res else None] for i in range(len(m))]
    json.dump(out, open(f"{C}{dst}/meta.json", "w"))
    for i in range(len(m)):
        p = f"{C}{dst}/f{i:04d}.jpg"
        if not os.path.exists(p): os.symlink(f"{C}{src}/f{i:04d}.jpg", p)
bowl_clip()
_L = {}
def card(k):
    if "bg" not in _L: _L["bg"] = E.Image.blend(E.fr("jgs-cloud-b1", 203).convert("RGB"), E.Image.new("RGB", (E.W, E.H), (12, 10, 18)), 0.6)
    g = _L["bg"].copy()
    o = E.cta_card("COME HAVE A HIT", "WHILE YOU WAIT FOR DAY 3", "pixelcricketclub.com", "FREE ON THE WEB AND APP STORE", reveal=1 + k // 7, sub_px=50, foot_px=42)
    E.paste(g, o, E.W / 2, 860); return g
SPEC = dict(name="2026-12-27-just-getting-started", beats=[
    dict(clip="jgs-test-b1", pre=24, hold=20, lines=[("DAY 2 OF THE BOXING DAY TEST", 54, "ink"), ("MAY BE OVER", 60, "red")]),
    dict(clip="jgs-space-b1", pre=32, hold=56, flight=24, lines=[("BUT PIXEL CRICKET CLUB", 54, "ink"), ("IS JUST GETTING STARTED", 54, "red")]),
    dict(clip="jgs-bowl-x", pre=14, hold=20, flight=33, nobox=True, bat_sfx=False),
    dict(clip="jgs-neon-b1", pre=16, hold=20, flight=22, lines=[("HIT FOURS", 58, "ink"), ("IN NEON CITY", 58, "red")]),
    dict(clip="jgs-volcano-b1", pre=16, hold=20, flight=20, lines=[("HIT SIXES", 58, "ink"), ("OVER A VOLCANO", 58, "red")]),
    dict(clip="jgs-cloud-b1", pre=18, hold=34, flight=22, lines=[("LAST BALL", 58, "ink"), ("SIX TO WIN", 58, "red")])],
    card=card, card_frames=72, music_seed=133776)
if __name__ == "__main__": print(short.build(SPEC, sheet="sheet" in sys.argv))
