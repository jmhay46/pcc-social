# B: No. 11 hits a six and is bowled by the very next ball (two real consecutive balls, scene no11-six-then-bowled).
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-16")
import cut as C
C.CARD_N = 74; S = C.S; E = C.E; INK = C.INK; ACC = (150, 60, 150)
a, b = "no11-six-then-bowled-b1", "no11-six-then-bowled-b2"
segs = [(S.ramp(a, 125, 169, 28) + E.seq(a, 169, 200), 'bat'), (S.ramp(a, 200, 267, 34), 'field'), (E.seq(a, 267, 307), 'res'),
        (S.ramp(b, 10, 70, 46) + E.seq(b, 70, 135), 'bat')]
st = [0]; [st.append(st[-1] + len(f)) for f, _ in segs]
hit = st[3] + 46 + 20
TL = [(-40, [("NUMBER 11 IS IN", 60, ACC), ("JUST BLOCK IT, MATE", 46, INK)]),
      (st[3] - 2, [("HE'S A BATTER NOW", 58, ACC)]),
      (hit + 4, [("ALL OUT. 6 OFF 5", 60, E.PRED)])]
sfx = [(st[2] - 2, "six", 0.3), (hit, "stumps", 0.35), (hit + 4, "groan", 0.3)]
print(st)
C.build(segs, TL, None, ("TAG YOUR NO. 11", "CAN HE BEAT 6?", ACC), 161227, "2026-12-16-b-number-11", sfx,
        sheet_at=(lambda N: [0, 10, 28, 50, st[1] + 15, st[2] + 5, st[2] + 35, st[3] + 3, st[3] + 12, st[3] + 45, hit + 2, hit + 16, hit + 40, st[4] + 6, N - 2]) if len(sys.argv) > 1 else None)
