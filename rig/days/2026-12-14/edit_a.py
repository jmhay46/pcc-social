# A: Brathwaite, 19 off the last over (2016 T20 World Cup final), from template_v9 via cut.py
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-14")
import cut as C
S = C.S; WI = (128, 24, 40); INK = C.INK
b = lambda n: f"brathwaite-19-b13-b{n}"
segs = [(S.ramp(b(1), 130, 186, 36), 'bat'), (S.ramp(b(1), 186, 285, 50), 'field'),
        (S.ramp(b(2), 10, 87, 40), 'bat'),   (S.ramp(b(2), 87, 185, 48), 'field'),
        (S.ramp(b(3), 10, 86, 40), 'bat'),   (S.ramp(b(3), 86, 203, 56), 'field'),
        (S.ramp("brathwaite-19-b4-b1", 130, 186, 36), 'bat'), (S.ramp("brathwaite-19-b4-b1", 186, 257, 36), 'field'), (C.E.seq("brathwaite-19-b4-b1", 257, 290), 'res')]
st = [0]; [st.append(st[-1] + len(f)) for f, _ in segs]
def M2(a, c): return [(a, 64, WI), (c, 34, INK)]
TL = [(-12, M2("WEST INDIES NEED 19", "LAST OVER")), (st[2], M2("13 TO WIN", "5 BALLS LEFT")),
      (st[4], M2("7 TO WIN", "4 BALLS LEFT")), (st[6], M2("1 TO WIN", "3 BALLS LEFT"))]
res = [st[1] + 30, st[3] + 30, st[5] + 32, st[8] - 2]
sfx = [(r, "six", 0.3) for r in res] + [(res[-1] + 3, "cheer", 0.35)]
C.build(segs, TL, "FLASHBACK: 2016 WORLD CUP FINAL", ("CHAMPIONS", "CAN YOU HIT 19 OFF 6?", WI),
        291410, "2026-12-14-a-brathwaite-19", sfx,
        sheet_at=(lambda N: [0, 3, 8, 20, 34, st[1] + 20, st[2] + 6, st[3] + 30, st[4] + 8, st[6] + 8, st[8] + 20, N - 40, N - 2]) if len(sys.argv) > 1 else None)
