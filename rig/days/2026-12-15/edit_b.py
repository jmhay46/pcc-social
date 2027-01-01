# B: Six balls to stumps (nightwatchman, NZ v AUS Test, universal). template_v9 look via cut.py, no tag.
# Balls are three single-ball scenes set back to back (89.0 -> 89.1 -> 89.2 -> bowled 89.3): the 3-ball scene's drawn
# replay kept slipping an extra ball in, so each ball was set up on its own; the scoreboard runs on ball by ball.
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-15")
import cut as C
C.CARD_N = 72; S = C.S; E = C.E; INK = C.INK; RED = E.PRED; TEAL = (0, 110, 120)
b1, b2, b3 = "nightwatchman-last-ball-3-b1", "nightwatchman-ball2-b1", "nightwatchman-ball3-b1"
segs = [(S.ramp(b1, 125, 169, 26) + E.seq(b1, 169, 206), 'bat'),
        (S.ramp(b2, 125, 169, 26) + E.seq(b2, 169, 206), 'bat'),
        (S.ramp(b3, 125, 169, 26) + E.seq(b3, 169, 266), 'bat')]
st = [0]; [st.append(st[-1] + len(f)) for f, _ in segs]
TL = [(-40, [("NIGHTWATCHMAN", 52, RED), ("6 BALLS TO STUMPS", 62, INK)]),
      (st[0] + 26 + 16, [("NIGHTWATCHMAN", 52, RED), ("5 TO GO", 62, INK)]),
      (st[1] + 26 + 16, [("NIGHTWATCHMAN", 52, RED), ("4 TO GO", 62, INK)]),
      (st[2] + 26 + 17, [("NIGHTWATCHMAN", 52, RED), ("3 TO GO", 62, RED)]),
      (st[2] + 26 + 17 + 18, [("NIGHTWATCHMAN", 52, RED), ("OUT FOR 0 OFF 3", 56, RED)]),
      ]
sfx = [(st[2] + 26 + 17, "stumps", 0.4), (st[2] + 26 + 21, "groan", 0.3)]
C.build(segs, TL, None, ("3 BALLS SHORT", "SEND A NIGHTWATCHMAN?", RED),
        731215, "2026-12-15-b-nightwatchman", sfx,
        sheet_at=(lambda N: [0, 10, 25, 45, 60, st[1] + 10, st[1] + 45, st[2] + 20, st[2] + 42, st[2] + 70, st[3] - 10, N - 60, N - 2]) if len(sys.argv) > 1 else None)
