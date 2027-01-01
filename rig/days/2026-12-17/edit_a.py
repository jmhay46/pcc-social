# A: Rohit, 39, the oldest to hit an ODI 150 (India v Sri Lanka, Bengaluru, 16 Dec 2026). Hundred, then the six for 150.
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-17")
import cut as C
C.CARD_N = 78; S = C.S; E = C.E; INK = C.INK; IND = (22, 84, 170)
def ph(c):
    p = [x[0] for x in E.meta(c)]; return p.index('runup'), p.index('ball'), p.index('field'), p.index('result')
a, b = "blr-rohit-100-b1", "blr-rohit-150-b1"
ra, ba, fa, ea = ph(a); rb, bb, fb, eb = ph(b)
segs = [(S.ramp(a, ra + 3, ba, 33) + E.seq(a, ba, fa), 'bat'), (S.ramp(a, fa, ea, 52), 'field'), (E.seq(a, ea, ea + 15), 'res'),
        (S.ramp(b, rb + 2, bb, 60) + E.seq(b, bb, fb), 'bat'), (S.ramp(b, fb, eb, 38), 'field'), (E.seq(b, eb, eb + 66), 'res')]
# The game draws its "150 UP!" banner behind the shot panel on phones (a known game bug), so as the celebration starts
# the frame eases in on the batter over 14 frames, below that panel. Framing only; the footage is untouched.
_fr = E.fr
def fr(c, i):
    im = _fr(c, i); k = i - (eb + 12)
    if c != b or k <= 0: return im
    t = min(1, k / 14); t = t * t * (3 - 2 * t); im = im.convert("RGB"); top = 504 * t; h = E.H - top; w = E.W * h / E.H; x = (E.W - w) / 2
    return im.resize((E.W, E.H), E.Image.LANCZOS, box=(x, top, x + w, E.H))
E.fr = fr
st = [0]; [st.append(st[-1] + len(f)) for f, _ in segs]
TL = [(-40, [("LAST NIGHT ROHIT, 39,", 60, INK), ("BROKE AN ODI RECORD", 60, IND)]),
      (st[3] - 12, [("A SIX MAKES HIM THE", 60, INK), ("OLDEST TO HIT AN ODI 150", 60, IND)])]
sfx = [(st[1] - 1, "bat", 0.3), (st[2], "cheer", 0.3), (st[4] - 1, "bat", 0.3), (st[5] - 2, "six", 0.3), (st[5] + 4, "cheer", 0.35)]
print(st, st[-1] + C.CARD_N, (st[-1] + C.CARD_N) / 30)
C.build(segs, TL, None, ("HE FINISHED ON 179", "HIT YOUR OWN 150", IND), 171250, "2026-12-17-a-rohit-150", sfx,
        sheet_at=(lambda N: [0, 8, 30, st[1] - 1, st[1] + 18, st[2] + 8, st[2] + 13, st[3] + 2, st[3] + 10, st[3] + 30, st[4] - 4, st[4] + 18, st[5] + 5, st[5] + 18, st[5] + 24, st[5] + 45, st[6] + 2, st[6] + 10, N - 2]) if len(sys.argv) > 1 else None)
