# A: Rachin Ravindra out on 49 (Australia v New Zealand, Adelaide, 17 Dec 2026). One ball, one take.
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-18")
import cut as C
C.CARD_N = 116; S = C.S; E = C.E; INK = C.INK; ACC = (18, 118, 122)
a = "adl-ravindra-49b-b1"; p = [x[0] for x in E.meta(a)]; ball, field, res = p.index('ball'), p.index('field'), p.index('result')
run = p.index('runup') + 4   # before this the game's New bowler card covers the grass; 17 frames held at the top so the box can be read
segs = [([(a, run)] * 17 + E.seq(a, run, field), 'bat'), (E.seq(a, field, res), 'field'), (E.seq(a, res, res + 52), 'res')]
st = [0]; [st.append(st[-1] + len(f)) for f, _ in segs]
TL = [(0, [("RAVINDRA'S ON 49", 60, ACC), ("NEEDS ONE FOR FIFTY", 48, INK)])]
sfx = [(st[1] - 1, "bat", 0.3), (st[2], "ooh", 0.3), (st[2] + 8, "groan", 0.3)]
print(st, st[-1] + C.CARD_N, (st[-1] + C.CARD_N) / 30)
C.build(segs, TL, "AUS v NZ, ADELAIDE, 17 DEC", ("OUT ON 49", "GO GET YOUR FIFTY", ACC), 181265, "2026-12-18-a-ravindra-49", sfx,
        sheet_at=(lambda N: [0, 15, 40, 70, st[1] - 2, st[1] + 10, st[1] + 25, st[2] + 3, st[2] + 40, st[3] + 1, st[3] + 3, st[3] + 12, st[3] + 24, N - 2]) if len(sys.argv) > 1 else None)
