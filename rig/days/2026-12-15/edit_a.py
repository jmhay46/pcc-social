# A: The 438 game (SA v AUS, 5th ODI, Wanderers, 12 Mar 2006). template_v9 look via cut.py. QA round 2:
# opens on a Gibbs beat (staged: his 175 reached with a six off ball 111; the real 175 off 111 is the claim) so the
# video reaches 10 s with live action, then the last-wicket four.
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-15")
import cut as C
C.CARD_N = 72; S = C.S; E = C.E; SAG = (0, 122, 77); INK = C.INK
g, c = "wanderers-438-gibbs-b1", "wanderers-438-b1"
segs = [(S.ramp(g, 125, 169, 24) + E.seq(g, 169, 190), 'bat'), (S.ramp(g, 190, 263, 34), 'field'), (E.seq(g, 263, 293), 'res'),
        (S.ramp(c, 125, 169, 30) + E.seq(c, 169, 189), 'bat'),
        (S.ramp(c, 189, 326, 62), 'field'), (E.seq(c, 326, 372), 'res')]
st = [0]; [st.append(st[-1] + len(f)) for f, _ in segs]
TL = [(-40, [("AUSTRALIA MADE 434", 54, E.PRED), ("GIBBS HIT 175 OFF 111", 48, INK)]),
      (st[3] - 8, [("SCORES LEVEL", 60, SAG), ("LAST WICKET, 2 BALLS LEFT", 46, INK)]),
      ]
sfx = [(st[2] - 2, "six", 0.3), (st[5] + 2, "cheer", 0.35)]
C.build(segs, TL, "FLASHBACK: WANDERERS, 12 MAR 2006", ("SA WIN BY 1 WICKET", "SA V ENGLAND HERE THURSDAY", SAG),
        215151, "2026-12-15-a-wanderers-438", sfx,
        sheet_at=(lambda N: [0, 10, 25, 40, 55, st[2] + 10, st[3] + 5, st[3] + 30, st[4] + 20, st[5] + 5, st[5] + 40, st[5] + 80, N - 40, N - 2]) if len(sys.argv) > 1 else None)
