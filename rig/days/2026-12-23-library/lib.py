# 23 Dec 2026: the backup library. Evergreen shorts (no dates, fixtures or real matches) built with pcc_rig.short.
# Every one is a cricket truth any fan knows (the top format on TikTok and the single best Instagram post so far),
# told in two or three balls, with the headline complete on frame 0. Three carry the AI voice as a test.
# Tried and dropped: an edged four to bring up fifty (no edge for four in 400 s of searching), and a bowling and a fielding
# video (the bowling view has no empty space for the box; that needs a layout Michael has agreed).
# Scenes: rig/scenes/lib-*.json (batting), days/2026-12-23-library/rec.py (backyard, lane), bowl-v11-*.json.
# usage: python3 lib.py <id> [s]      s = contact sheet only (/tmp/lib-<id>_sheet.png)      python3 lib.py all
import sys; sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import short
V = {}

# 1. Out on 99 (TikTok's best ever post was this idea). PAK v ENG, Test.
V["out-on-99"] = dict(
    beats=[dict(clip="lib-99-a-b1", pre=24, hold=34, lines=[("95 NOT OUT", 66, "ink"), ("FIVE AWAY FROM A HUNDRED", 46, "red")]),
           dict(clip="lib-99-b-b1", pre=40, hold=58, lines=[("99 NOT OUT", 66, "ink"), ("ONE MORE RUN", 54, "red")])],
    outro=[("OUT FOR 99", 62, "ink"), ("NOBODY SPOKE AT TEA", 48, "red")])

# 2. The other way to do it. IND v AUS, one-dayer.
V["six-on-99"] = dict(      # ends on the game's own THREE FIGURES! celebration: a closing box would cover the raised bat
    beats=[dict(clip="lib-six-a-b1", pre=24, hold=34, lines=[("ON 93", 66, "ink"), ("COACH SAYS PLAY IT SAFE", 46, "blue")]),
           dict(clip="lib-six-b-b1", pre=36, hold=112, lines=[("ON 99 NOW", 66, "ink"), ("COACH SAYS TAKE THE SINGLE", 44, "blue")])])

# 3. Waited all day to bat (voiced). SA v AUS, Test.
V["waited-all-day"] = dict(
    beats=[dict(clip="lib-wait-a-b1", pre=49, hold=40, lines=[("WAITED 61 OVERS TO BAT", 52, "ink"), ("PADS ON SINCE BREAKFAST", 44, "green")],
                say="Sixty one overs he's waited.", say_after="Survives the first."),
           dict(clip="lib-wait-b-b1", pre=56, hold=50, lines=[("HE'S IN NOW", 58, "ink"), ("SEEING IT LIKE A BEACH BALL", 44, "green")],
                say="Seeing it like a beach ball.", say_after="Ah.")],
    outro=[("61 OVERS OF WAITING", 54, "ink"), ("2 BALLS OF BATTING", 54, "red")], outro_say="Sixty one overs of waiting. Two balls of batting.")

# 4. The nightwatchman's one job. NZ v AUS under lights, Test.
V["one-job"] = dict(
    beats=[dict(clip="lib-nw-a-b1", pre=24, hold=22, lines=[("NIGHTWATCHMAN", 64, "ink"), ("ONE JOB: SURVIVE SIX BALLS", 44, "red")]),
           dict(clip="lib-nw-b-b1", pre=34, hold=22, lines=[("FIVE TO GO", 60, "ink"), ("TEXTBOOK", 48, "red")]),
           dict(clip="lib-nw-c-b1", pre=34, hold=56, lines=[("FOUR TO GO", 60, "ink"), ("EASY GAME", 48, "red")])],
    outro=[("OUT FOR 0", 62, "ink"), ("THE CAPTAIN WALKS OUT ANYWAY", 44, "red")])

# 5. One to win and he goes for glory. WI v ENG, T20.
V["glory-shot"] = dict(
    beats=[dict(clip="lib-glory-a-b1", pre=24, hold=30, lines=[("5 TO WIN OFF 3", 62, "ink"), ("ONE GOOD HIT NEEDED", 46, "mag")]),
           dict(clip="lib-glory-b-b1", pre=40, hold=60, flight=44, lines=[("1 TO WIN OFF 2", 62, "ink"), ("JUST TAP IT ANYWHERE", 46, "mag")])],
    outro=[("CAUGHT AT COVER", 60, "ink"), ("A SINGLE WOULD HAVE DONE", 44, "mag")])

# 6. Six to win off the last ball (voiced). ENG v SA, T20.
V["last-ball-six"] = dict(
    beats=[dict(clip="lib-last-a-b1", pre=49, hold=44, lines=[("10 TO WIN OFF 2", 62, "ink"), ("NO PRESSURE", 48, "red")],
                say="Ten to win off two.", say_after="Four. So, six off the last ball."),
           dict(clip="lib-last-b-b1", pre=49, hold=40, lines=[("6 TO WIN. LAST BALL.", 56, "ink"), ("EVERY BACKYARD HAS CALLED THIS ONE", 38, "red")],
                say="Every backyard has called this one.", say_after="And he's done it!")],
    outro=[("SIX TO WIN IT", 60, "ink"), ("HE WILL NEVER STOP TALKING ABOUT IT", 38, "red")], outro_say="He will never, ever stop talking about this.")

# 7. Run out by your mate. SL v PAK, T20.
V["run-out"] = dict(
    beats=[dict(clip="lib-runout-a-b1", pre=24, hold=26, lines=[("RUNNING BETWEEN THE WICKETS", 46, "ink"), ("HOW HARD CAN IT BE", 50, "red")]),
           dict(clip="lib-runout-b-b1", pre=36, hold=46, flight=70, lines=[("HE CALLED YES", 62, "ink"), ("THEN HE CALLED NO", 54, "red")])],
    outro=[("RUN OUT", 64, "ink"), ("SORRY DOESN'T FIX IT", 48, "red")])

# 8. Backyard rules (text). The story mode's own backyard, the game's own result lines.
V["backyard-rules"] = dict(
    beats=[dict(clip="lib-yard-0", pre=26, hold=58, cy=1370, lines=[("BACKYARD RULES", 62, "ink"), ("ALONG THE GROUND IS FOUR", 46, "green")]),
           dict(clip="lib-yard-1", pre=34, hold=72, cy=1370, lines=[("OVER THE FENCE", 62, "ink"), ("IS SIX AND OUT", 54, "red")])],
    outro=[("SIX AND OUT", 62, "ink"), ("AND YOU'RE FETCHING IT", 46, "red")])

# 9. The backyard World Cup final (voiced).
V["backyard-final"] = dict(
    beats=[dict(clip="lib-yard-2", pre=40, hold=40, cy=1370, lines=[("WORLD CUP FINAL", 60, "ink"), ("16 TO WIN. IN THE BACKYARD.", 44, "blue")],
                say="Sixteen to win the World Cup.", say_after="Four, under the Hills hoist."),
           dict(clip="lib-yard-3", pre=36, hold=44, cy=1370, lines=[("12 TO WIN", 62, "ink"), ("THE CROWD IS THE DOG", 46, "blue")],
                say="Twelve to win. The crowd is the dog.", say_after="Six! Onto the shed roof."),
           dict(clip="lib-yard-4", pre=36, hold=52, cy=1370, lines=[("6 TO WIN", 62, "ink"), ("COMMENTATING IT HIMSELF", 46, "blue")],
                say="Six to win it.", say_after="Into the pool next door. He's done it!")],
    outro=[("WORLD CUP WON", 60, "ink"), ("MUM, CAN YOU GET THE BALL?", 44, "blue")], outro_say="World Cup won. Mum, can you get the ball?")

# 10. Gully rules (text). The Gully story's own lane in Mumbai.
V["gully-rules"] = dict(
    beats=[dict(clip="lib-lane-0", pre=28, hold=62, cy=1270, lines=[("GULLY RULES", 64, "ink"), ("SECOND FLOOR ON THE FULL IS SIX", 42, "mag")]),
           dict(clip="lib-lane-1", pre=34, hold=70, cy=1270, lines=[("OVER THE GATE", 62, "ink"), ("YOU HIT IT, YOU FETCH IT", 46, "mag")])],
    outro=[("TWO SIXES", 62, "ink"), ("ONE VERY LONG WALK", 50, "mag")])

# 11. Six and out. NZ v IND, T20, a new batter's first two balls.
V["six-and-out"] = dict(
    beats=[dict(clip="lib-open-a-b1", pre=24, hold=48, lines=[("FIRST BALL HE FACES", 56, "ink"), ("COACH SAID HAVE A LOOK", 46, "green")]),
           dict(clip="lib-open-b-b1", pre=40, hold=72, lines=[("6 OFF 1", 66, "ink"), ("SEEING IT WELL TODAY", 48, "green")])],
    outro=[("OUT FOR 6", 62, "ink"), ("WORTH IT", 56, "green")])

# caption (5 to 7 words, one emoji, 5 hashtags, cricket first), format for stats, first app, what it is
META = {
 "out-on-99":      ("Send this to someone stuck on 99 😭 #cricket #cricketlover #videogames #pixelart #nervousnineties", "relatable", "tiktok", "On 95, hits four to 99, bowled next ball."),
 "six-on-99":      ("Coach has gone very quiet now 🤫 #cricket #teamindia #videogames #pixelart #cricketlover", "relatable", "instagram", "On 93, coach says play safe. Six to 99, six to the hundred."),
 "waited-all-day": ("Padded up all day for this 😭 #cricket #testcricket #videogames #pixelart #cricketlover", "relatable", "tiktok", "Waits 61 overs to bat, lasts two balls."),
 "one-job":        ("He had one job tonight 😬 #cricket #testcricket #nightwatchman #videogames #pixelart", "relatable", "tiktok", "Nightwatchman survives two balls of the last over, bowled by the third."),
 "glory-shot":     ("One to win. He went big 🤦 #cricket #t20 #videogames #pixelart #cricketlover", "relatable", "both", "Five off three, a four, then caught going for glory with one to win."),
 "last-ball-six":  ("Six to win off the last ball 🏏 #cricket #t20 #backyardcricket #videogames #pixelart", "relatable", "instagram", "Ten off two: four, then six to win."),
 "run-out":        ("Tag the mate who ran you out 👀 #cricket #cricketlover #runout #videogames #pixelart", "relatable", "tiktok", "Blocks one, then is called for a run that was never there."),
 "backyard-rules": ("Over the fence is six and out 🏡 #cricket #backyardcricket #videogames #pixelart #aussiesummer", "relatable", "tiktok", "Backyard rules: along the ground is four, over the fence is six and out."),
 "backyard-final": ("Every backyard has hosted this final 🏆 #cricket #backyardcricket #videogames #pixelart #worldcup", "relatable", "tiktok", "The backyard World Cup final, commentated: 16 to win in three balls."),
 "gully-rules":    ("Gully cricket rules are the law 🏏 #cricket #gullycricket #teamindia #videogames #pixelart", "relatable", "instagram", "Gully rules in the Mumbai lane: second floor on the full is six, you hit it, you fetch it."),
 "six-and-out":    ("Six first ball. Out second ball 😅 #cricket #t20 #videogames #pixelart #cricketlover", "relatable", "both", "A new batter hits his first ball for six and is bowled by the next. Worth it."),
}

def index():
    import csv, os, json
    lib = "/home/claude/pcc-social/library"; rows = []
    for i, (cap, fmt, app, what) in META.items():
        f = f"lib-{i}.mp4"
        if not os.path.exists(f"{lib}/{f}"): continue
        hook = json.load(open(f"{lib}/lib-{i}-layout.json")).get("hook", {})
        rows.append(dict(file=f, what=what, caption=cap, youtube_title=cap.split(" #")[0], format=fmt, voiced="yes" if hook.get("voiced") else "no",
                         seconds=hook.get("seconds", ""), first_app=app, status="ready", posted_syd="", buffer_ids=""))
    with open(f"{lib}/index.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, list(rows[0])); w.writeheader(); w.writerows(rows)
    print(len(rows), "videos in library/index.csv")

if __name__ == "__main__":
    if sys.argv[1] == "index": index(); sys.exit()
    ids = list(V) if sys.argv[1] == "all" else [sys.argv[1]]
    for i in ids:
        print(short.build(dict(V[i], name="lib-" + i, out="library"), sheet=len(sys.argv) > 2))
