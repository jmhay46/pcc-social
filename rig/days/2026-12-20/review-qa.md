# QA review: 2026-12-20-wanderers-day-3 (fresh reviewer, 20 Dec)

**Verdict: FAIL** (3 items, all fixable; story, hook, pace, caption and facts pass)

## Stage A: cold read (contact sheet + caption only)
Caption: "England set 551. Ackerman swung anyway 🏏 #cricket #videogames #pixelart #testcricket #savseng"

- 0-1 s: a pixel cricket game, Test, England 268/6, lead 490, J. Roote 98 (153). Tag "SA v ENG, 1ST TEST, DAY 3", box types "ROOT IS ONE HIT / FROM HUNDRED NO. 42". Clear: Root's on 98 and this ball could be his 42nd hundred. Good hook.
- 1.75-5 s: field view, slash over point, FOUR, 272/6, Roote 100 (154), batter raises the bat. "He got it." The game's own "WHAT A KNOCK! / Joe Roote - 100 runs" is ghosted *behind* the shot panel and can't be read, so it looks like a glitch.
- 6-7 s: chase, SA 21/0, need 530; box "SA NEED 551 / RECORD CHASE: 418". "Impossible target." (Didn't see England declare, but it's implied.)
- 8-9 s: CAUGHT! taken at point, 21/1. "There goes one."
- 10-11 s: 93/1, "HAMZA ON 25 / DAN LAWRENCE TO BOWL", then BOWLED! b Dan Lawrense, 93/2. "Two down, SA in trouble."
- 12-16 s: 121/2, Akerman 84, box "SONNY BAKER'S OVER" counts up to "4 4 4 4 4", then another FOUR (125/2, Akerman 88, bowler 0/41). "Five fours, then a sixth: he's teeing off."
- 17-22 s: 144/2, Akerman 98 (85), "ACKERMAN IN THE 90s / CHASING 551", lofted straight drive FOUR, 148/2, Akerman 102 (86), bat raise. Again the game's "THREE FIGURES! / Marques Akerman - 102 runs" is ghosted behind the shot panel.
- 23 s: dims, "STUMPS: SA 160/2 / NEED 391 MORE". Ends: "SA are fighting back; Test still alive." Mild satisfaction, a reason to follow day 4.
- Pausing on the scoreboard: England's innings reads **Day 3 15:35**, the SA chase reads **Day 3 11:20 to 12:43**. The clock goes backwards between the two innings.

Read matches the script's story (Root 100, impossible target, two wickets, Ackerman's over and hundred, stumps). Caption matches.

## Stage B: QA checklist
| Item | Result |
|---|---|
| Hook (first 2 s) | PASS: news and tension in plain words from frame 1 |
| Music whole time / fresh / upbeat | PASS (automated: no silence, -14.4 LUFS, bright 0.15%). Track is chiptune seed 201203, not in last 14; **log it in stats/music-used.csv** |
| Not broken | **FAIL**: game's milestone call buried under the shot panel at both hundreds (4-5.5 s, 20.5-23 s) |
| Text readable, centred, tidy | PASS for the in-grass box (centred on the line, no hanging words, layout report clean) |
| Nothing covers batter/action | **FAIL**: closing box (CARD_CY 1060) sits across Ackerman's raised arm and bat |
| No smash cuts | PASS (cuts []) |
| 13 Dec look | PASS: one dialog box, fixed tag, hidden on field view, soft blends |
| Ending / no CTA (18 Dec pivot) | PASS: plain closing line, no end card |
| Gameplay honest, scoreboard adds up | **FAIL**: clock runs backwards (Day 3 15:35 then Day 3 11:20). Runs all add up: 551-21=530, -148=403, -160=391; Roote 100 off 154; Akerman 102 off 86; bowler 0/37 -> 0/41 |
| Real names | PASS: game spoofs (Roote, Akerman, Hamzah, Lawrense, Atkinsun, Archar, Bavumah); real names only in the box per 12 Dec house rule. "Ackerman" spelling confirmed by SA press (EWN, TimesLive) |
| Length | PASS: 23.7 s (recap allows ~25) |
| Caption | PASS: 6 words, one emoji, 5 hashtags, cricket first, topical #savseng |
| Matches script | PASS: Baker's over as ball 6 only is explained; the box counting up to 4 4 4 4 4 before the four still lands "all six" |
| Narrative and pace | PASS: 5 moments, different kinds (milestone, catch, bowled, boundary run, milestone), payoff last. Still pictures 1.8-3.4 s and 13.4-15.0 s (1.6 s each) are the ball visibly running to the rope at the max ramp; the play is the point, accepted |
| Slop check | PASS: no stock hooks or hype words; every line is a sourced fact |
| Gut check | PASS once the fixes are in: fans of the series would watch to stumps |

## Fails and exact fixes
1. **Clock runs backwards (Day 3 15:35 for England, then Day 3 11:20 for the chase).** Scene specs leave `dayBalls` unset, so the game uses balls % 540. Set it so time moves forward and stays inside the day: `wan3-root-100.json` "dayBalls": 300; SA scenes "dayBalls" = 360 + SA balls: `wan3-markram` 392, `wan3-hamza` 463, `wan3-ackerman-ball6` 479, `wan3-ackerman-100` 523. Re-record those seeds; if any ball plays differently, re-run the drawn search for that moment.
2. **The game's hundred call is ghosted behind the shot panel at both hundreds** ("WHAT A KNOCK! Joe Roote - 100 runs", "THREE FIGURES! Marques Akerman - 102 runs"), so the two payoff frames look glitched. This is the game drawing `CELE` text under the shot-info panel (`src/shared/core.js` startCele/CELE). Fix in pcc-dev: hide the shot panel (or draw the CELE text above it) while `CELE` is active, rebuild, bump build, push to dev, then re-record the two hundred tails. If a game change isn't wanted today, take it to Michael marked as a known game layering issue; don't fake it in the edit.
3. **Closing box covers the batter's raised arm and bat.** In `edit.py` set `C.CARD_CY = 365`, so the box sits over the dimmed shot panel (y about 250-480, clear of the scoreboard and the top red band). That also covers the ghosted milestone text on the last frame.

Re-run the automated QA and a new contact sheet after the fixes.

## Round 2 re-check (20 Dec)
**Verdict: FAIL on 1 item (game-side), the other 2 fixed.** Following the criteria (a pass needs every item, and this is round 2), it goes to Michael marked "did not pass QA: known game layering issue". Nothing was faked in the edit.
- Fix 1 (clock): **fixed.** Checked on full-res frames: 13:58 (Roote 96 (153), then 100 (154) after the four), 14:53, 15:37, 15:47/15:48, 16:34/16:35. The clock moves forward, and the runs, need-to-win and bowler figures still add up (0/37 to 0/41; 551-148=403; Akerman 102 (86)).
- Fix 3 (closing box): **fixed.** "STUMPS: SA 160/2 / NEED 391 MORE" is centred over the dimmed shot panel, clear of the bat, the batter and the scoreboard. Small nit, not a fail: the dimmed panel's text peeks out on both sides of the box.
- Fix 2 (the game's hundred call drawn under its own shot panel at 4-5.5 s and 20.5-23 s): **not fixed, FAIL.** Fix: in pcc-dev, hide the shot-info panel (or draw the `CELE` text above it) while `CELE` is active, then re-record the two hundred clips. Michael decides whether to post as is.
- Unchanged: layout OK, no cuts, 23.7 s, the same 1.6 s ball-to-rope stills (accepted). Music seed 201203 still needs logging in stats/music-used.csv.
