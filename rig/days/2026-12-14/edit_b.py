# B: Two hundreds, still lost (IND v SL 1st ODI, Vizag, 13 Dec 2026), from template_v9 via cut.py. QA round 2.
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-14")
import cut as C
S = C.S; E = C.E; IND = (22, 84, 170); SLG = (196, 140, 20); INK = C.INK; RED = E.PRED
k, s = "vizag-kohli-100-b1", "vizag-sl-win-b1"
segs = [(S.ramp(k, 140, 186, 40), 'bat'), (S.ramp(k, 186, 326, 66), 'field'),
        (S.ramp(s, 122, 184, 62), 'bat'), (S.ramp(s, 184, 258, 38), 'field'), (E.seq(s, 258, 292), 'res')]
st = [0]; [st.append(st[-1] + len(f)) for f, _ in segs]
TL = [(-12, [("INDIA MADE TWO 100S", 52, IND), ("AND STILL LOST", 44, RED)]),
      (st[2], [("INDIA MADE 340", 64, IND)]),
      (st[2] + 26, [("SRI LANKA NEED 2", 52, SLG), ("48 BALLS LEFT", 44, INK)]),
      ]
sfx = [(st[1] + 30, "six", 0.3), (st[4] - 2, "six", 0.3), (st[4] + 2, "cheer", 0.35)]
C.build(segs, TL, "1ST ODI, VIZAG, 13 DEC 2026", ("SRI LANKA WIN", "WHO WINS GAME 2?", SLG),
        863172, "2026-12-14-b-two-hundreds", sfx,
        sheet_at=(lambda N: [0, 5, 14, 30, 45, st[1] + 20, st[1] + 55, st[2] + 10, st[2] + 45, st[3] + 20, st[4] + 10, st[4] + 40, N - 40, N - 2]) if len(sys.argv) > 1 else None)
