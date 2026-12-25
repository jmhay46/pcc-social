# "Pixel Cricket Club 1.0": Gully (the lane, your franchise, the league) and Tournament (a whole World Cup in one tap).
# Real UI and play from the dev build (build 583); only swing timing and button presses were automated.
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-18-v1")
import cut as C
C.CARD_N = 84; C.NOTAG_TOP = 1150; C.CARD_CY = 900
S = C.S; E = C.E; INK = C.INK; SAF = (214, 110, 20); BLU = (22, 84, 170)
lane, fr, lg, tn, ti = "v1-lane1-2", "v1-franchise3", "v1-league3-1", "v1-tn-menu1", "v1-title"
th = "v1-tn-home"   # frames 0-59 of v1-tn-menu1 (the Tournament home), its own clip so the jump to the hub is a cut between screens
segs = [(E.seq(lane, 46, 74), 'bat'), (E.seq(lane, 74, 132), 'bat'),
        (S.ramp(fr, 0, 107, 50), 'bat'),
        (S.ramp(lg, 16, 65, 26) + E.seq(lg, 65, 88), 'bat'), (S.ramp(lg, 88, 166, 40), 'field'), (E.seq(lg, 166, 190), 'res'),
        (E.seq(th, 20, 52), 'bat'), (E.seq(tn, 138, 213) , 'low')]
st = [0]; [st.append(st[-1] + len(f)) for f, _ in segs]
TL = [(0, [("NEW IN 1.0: GULLY", 60, SAF), ("IT STARTS IN THE LANE", 48, INK)]),
      (st[2], [("THEN YOUR OWN FRANCHISE", 54, SAF), ("IN A T20 LEAGUE", 48, INK)]),
      (st[6], [("AND TOURNAMENT MODE", 54, BLU), ("SIM A WHOLE WORLD CUP", 48, INK)])]
sfx = [(st[1] - 2, "bat", 0.25), (st[1], "six", 0.3), (st[4] - 1, "bat", 0.25), (st[5] - 2, "six", 0.3), (st[5] + 3, "cheer", 0.35),
       (st[7] + 30, "cheer", 0.3)]
print(st, st[-1], st[-1] / 30)
OUT = ("VERSION 1.0 IS OUT", "NEW STORY AND TOURNAMENT MODE", BLU, 42)   # Michael 18 Dec: an end card on this one
C.build(segs, TL, None, OUT, int(sys.argv[2]) if len(sys.argv) > 2 else 181054, "2026-12-18-v1-launch", sfx,
        sheet_at=(lambda N: [0, 12, 30, 50, st[1] + 20, st[2] + 10, st[2] + 40, st[3] + 3, st[3] + 25, st[4] + 15, st[5] + 5, st[6] + 10, st[6] + 20, st[7] + 10, st[7] + 30, st[7] + 45, N - 2]) if sys.argv[1:2] == ["s"] else None)
