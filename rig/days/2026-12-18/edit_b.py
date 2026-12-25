# B: Miandad, four off the last ball (Pakistan v India, Sharjah, 18 Apr 1986). Four off ball 2 of the last over, then the last ball.
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-18")
import cut as C
C.CARD_N = 96; S = C.S; E = C.E; INK = C.INK; PAK = (16, 110, 62)
a, b = "sharjah86-four-b1", "sharjah86-six-b1"
def ph(c):
    p = [x[0] for x in E.meta(c)]; return p.index('runup'), p.index('ball'), p.index('field'), p.index('result')
ra, ba, fa, ea = ph(a); rb, bb, fb, eb = ph(b)
segs = [([(a, ra + 4)] * 13 + E.seq(a, ra + 4, fa), 'bat'), (S.ramp(a, fa, ea, 52, hold_start=.12, hold_end=.04), 'field'), (E.seq(a, ea, ea + 32), 'res'),
        ([(b, rb + 4)] * 13 + E.seq(b, rb + 4, fb), 'bat'), (S.ramp(b, fb, eb, 42), 'field'), (E.seq(b, eb, eb + 50), 'res')]
st = [0]; [st.append(st[-1] + len(f)) for f, _ in segs]
TL = [(0, [("PAKISTAN NEED 10", 60, PAK), ("5 BALLS LEFT", 48, INK)]),
      (st[3], [("LAST BALL. 4 TO WIN", 60, PAK), ("MIANDAD'S ON STRIKE", 48, INK)])]
sfx = [(st[1] - 1, "bat", 0.3), (st[2], "cheer", 0.25), (st[4] - 1, "bat", 0.3), (st[5] - 2, "six", 0.3), (st[5] + 4, "cheer", 0.35)]
print(st, st[-1] + C.CARD_N, (st[-1] + C.CARD_N) / 30)
C.build(segs, TL, "FLASHBACK: SHARJAH FINAL, 1986", ("WON BY 1 WICKET", "WIN IT OFF THE LAST BALL", PAK), 181986, "2026-12-18-b-miandad-last-ball", sfx,
        sheet_at=(lambda N: [0, 15, 40, st[1] - 2, st[1] + 20, st[2] + 5, st[3] - 1, st[3] + 1, st[3] + 12, st[3] + 50, st[4] + 15, st[5] + 3, st[5] + 40, st[6] + 1, st[6] + 4, st[6] + 24, N - 2]) if len(sys.argv) > 1 else None)
