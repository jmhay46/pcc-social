# 11 Dec scripts (after stage-1 review)

All gameplay: exhibition mode, dev build 388, seed search (`days/2026-12-11/lib.py`). Only swing timing automated. Text centred; gold pill = main line, cream = second line.

## Script A: "Same ball." (split screen)
Story: the same delivery, bowled twice; swing early and you're bowled, swing on time and it's six.
Recording (done, found by seed search): T20 AUS v NZ, first ball of the match, programme `m1392`. Top half: early swing (drive, lead 0.30) -> BOWLED, the game's box says "Beaten: good-length ball, early swing, missed the blade". Bottom half: on-time loft (lead 0.12) -> SIX, lofted cover drive 94 m, the game's panel says "Timing: Perfect". Same seed, so the run-up, delivery, scoreboard (0/0, 0.0/20) and field are identical frame for frame up to the swing.
Layout: top half = batting camera (top 1080 px of the game screen, scoreboard included), bottom half = the same; gold divider line. After contact the bottom half shows the game's own overhead field view with its shot panel.

(v3 after QA round 1: labels now pop on at the swing so "which is which?" stays open; results held 1 s; stamp from 5.3 s)

| Time | On screen | Text | Viewer thinks |
|---|---|---|---|
| 0.0-1.2 | both halves: bowler running in, in sync, ramped (src 35-80); identical scoreboards 0/0 | gold "SAME BALL." on the top half | "same ball twice? what's different?" |
| 1.2-1.7 | the ball arrives on both halves at real speed; both swing | at the swing, cream "EARLY" pops on the top half, cream "PERFECT" on the bottom half | "ah, timing" |
| 1.7-2.0 | top: stumps fly, BOWLED!; bottom: the game's own camera switch to the overhead view, ball in the air | EARLY / PERFECT stay; the game's text confirms ("early swing, missed the blade" / "Timing: Perfect") | "ha" |
| 2.0-4.3 | top: BOWLED hold with the game's reason box; bottom: ball flies to the rope, slightly sped up, continuous | same | "is that going...?" |
| 4.3-5.3 | bottom: SIX! 94 m with the game's box "well timed on the blade, Perfect timing"; top still BOWLED | same | "same ball. wow." |
| 5.3-10.3 | stamp ending over the dimmed split, built in stages: "COULD YOU TIME IT?" (5.3), icon (6.4), PLAY FREE (7.6), PIXELCRICKETCLUB.COM (8.8) | stamp | "I want to try" |
Caption: `Same ball. Two very different endings 😅 #cricket #videogames #pixelart #cricketlover #timing`
YouTube title: `Same ball. Two very different endings 😅`
Style: transition none (no transitions: one continuous split), ending stamp (style.pick). Format: split screen.

## Script B (v2, after script review round 1): "Tailender. One job." (relatable fail)
Story: a tailender's only job is to survive; ours blocks two, then swings at the third and is bowled.
Changes from v1: "nightwatchman" and the Perth news line dropped (a No.10 at 8 down is a tailender, not a nightwatchman); the not-swinging balls are labelled what the game calls them ("Forward defence", "No swing: block"), so BLOCK not LEAVE.
Recording (done, seed search): exhibition Test AUS v NZ, we bat, the game's Sim over to 347/8 after 107 overs; N. Lyall (No.10, 0 off 0) on strike. Programme `m12d.b863-2.b864-2`. Three consecutive balls to him, 107.1 to 107.3 on the scoreboard: ball 1 no swing -> Forward defence, NO RUN; ball 2 no swing -> Forward defence, NO RUN; ball 3 lofted swing (timing automated, lead 0.30) -> BOWLED, the game's box says "very early swing, missed the blade". 347/8 becomes 347/9.

| Time | On screen | Text | Viewer thinks |
|---|---|---|---|
| 0.0-1.5 | crease view, N. Lyall 0(0) at 347/8, bowler running in (ramped) | gold "TAILENDER." / cream "ONE JOB: SURVIVE." | "ha, ok, survive" |
| 1.5-1.8 | ball arrives, he blocks; the game's own camera switch to the overhead view | gold "BALL 1: BLOCK." | "good" |
| 1.8-3.4 | overhead: Forward defence panel, ball dribbles, ramped, then NO RUN | same | "doing his job" |
| 3.4-3.7 | pixel wipe to ball 2 (between balls) | | |
| 3.7-5.2 | ball 2: ramped run-up, block, overhead ramped, NO RUN | gold "BALL 2: BLOCK." | "he's doing it" |
| 5.2-5.5 | pixel wipe to ball 3 | | |
| 5.5-7.0 | ball 3: ramped run-up, he swings big (loft) | gold "BALL 3:" | "no. don't." |
| 7.0-8.7 | continuous: misses, stumps fly, BOWLED! with the game's box "very early swing, missed the blade", 347/9 | "BALL 3:" until 0.4 s after the banner, then gold "ONE JOB." below the banner (not covering it) | laughs, "every tailender" |
| 8.7-10.3 | ends on the dismissal, banner and ONE JOB held; small web-address ribbon pops in for the last 1.7 s (style.pick ending: ribbon) | | tag a mate |
Caption: `Tailender. One job. Just survive 🫠 #cricket #videogames #pixelart #cricketlover #tailender` (QA round 1 nit: the old caption "Gone third ball" gave the ending away)
YouTube title: `Tailender. One job. Just survive 🫠`
Style (style.pick): pixel wipes between balls; ending changed from ribbon to none after QA round 1 (ribbon repeated 10 Dec E): ends on BOWLED + "ONE JOB.". Format: relatable fail.
