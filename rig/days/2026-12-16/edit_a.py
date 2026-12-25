# A: 2011 World Cup final. Gambhir bowled on 97 (real: b Perera 97 off 122, 223/4), then Dhoni's six (real: 277/4 in 48.2, 91* off 79).
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-16")
import os, cut as C
C.CARD_N = 74; S = C.S; E = C.E; INK = C.INK; IND = (22, 84, 170)
g = "wc11-gambhir-97-b1"; d = "wc11-dhoni-six-on-b1" if os.path.isdir("/tmp/rig/clips/wc11-dhoni-six-on-b1") else "wc11-dhoni-six-b1"
m = E.meta(d); ph = [x[0] for x in m]; fi, re_ = ph.index('field'), ph.index('result')
mg = [x[0] for x in E.meta(g)]; w = mg.index('result')
segs = [(S.ramp(g, 125, 169, 26) + E.seq(g, 169, w + 46), 'bat'),
        (S.ramp(d, 125, 169, 44) + E.seq(d, 169, fi), 'bat'), (S.ramp(d, fi, re_, 36), 'field'), (E.seq(d, re_, re_ + 52), 'res')]
st = [0]; [st.append(st[-1] + len(f)) for f, _ in segs]
hit = 26 + (w - 169)
TL = [(-40, [("GAMBHIR ON 97", 60, IND), ("INDIA NEED 52", 46, INK)]),
      (hit + 4, [("3 SHORT OF A HUNDRED", 52, E.PRED)]),
      (st[1] - 2, [("7 OVERS LATER", 46, INK), ("DHONI, 4 TO WIN", 60, IND)])]
sfx = [(hit, "stumps", 0.35), (hit + 3, "ooh", 0.3), (st[3] - 2, "six", 0.3), (st[3] + 4, "cheer", 0.35)]
print(d, st)
C.build(segs, TL, "FLASHBACK: WORLD CUP FINAL, 2 APR 2011", ("INDIA WIN THE CUP", "HIT YOUR OWN WINNING SIX", IND),
        161221, "2026-12-16-a-dhoni-2011", sfx,
        sheet_at=(lambda N: [0, 10, 25, hit + 2, hit + 16, hit + 40, st[1] + 3, st[1] + 20, st[1] + 50, st[2] + 15, st[3] + 5, st[3] + 45, st[4] + 2, st[4] + 8, N - 2]) if len(sys.argv) > 1 else None)
