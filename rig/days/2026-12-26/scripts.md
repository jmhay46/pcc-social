# 26 Dec 2026 script: "Boxing Day 2010. All out for 98"

One sentence: Sixteen years ago today at the MCG, Australia were nine down for 98 on day one; England needed one more wicket, the No. 11 edged behind, and England were 157/0 by stumps.
Setup: AUS 98/9, last man in. Turn: he survives one ball, then edges. Payoff: all out for 98; closing line England 157/0 at stumps.

Footage: the game's Test batting view, AUS (batting, No. 11, spoofed names) v ENG (pace bowler), Australian ground look; scene `rig/scenes/mcg10-98-allout.json`, two real consecutive balls of one scene (seeded; only swing timing automated). Fixed tag on the dialog box the whole time: FLASHBACK: BOXING DAY TEST, MCG, 2010. The game has no MCG model; the tag carries the venue.

| Second | On screen | Exact text (dialog box, steps and types on) | Viewer thinks | Clip |
|---|---|---|---|---|
| 0-1 | Bowler already running in; scoreboard AUS 98/9 | AUSTRALIA 98/9 / 16 YEARS AGO TODAY (complete on frame 0) | "Boxing Day 2010... I know this one" | b1 |
| 1-2 | Ball 1 released (under 1 s), No. 11 swings and misses | (same) | "Barely survived" | b1 |
| 2-3.5 | Batter after the miss, keeper takes it | LAST MAN IN / NO. 11, ON 0 | "He's not lasting" | b1 |
| 3.5-4 | 8-frame blend to the next ball, bowler running in | (LAST MAN IN / NO. 11, ON 0 stays up) | "Here it comes" | b2 |
| 4-6 | Ball 2: early swing, misses, BOWLED (game's own call "Early swing, missed the blade"), all in the batting view | (same) | "Gone" | b2 |
| 6-8 | Game's own OUT call | ALL OUT FOR 98 / ON DAY ONE | England fan: "glorious". Aussie: "don't" | b2 |
| 8-10 | Last frame dims slowly over 1 s (the game moves to its scorecard screen 2 s after the last wicket, so footage can't run longer) | ENGLAND AT STUMPS / 157/0 | "And then they batted all day" (the punchline) | b2 end |

Length about 9.5 s. (Revised after script review round 1: dropped the ENGLAND NEED step, no frozen ending, edge kept in the batting view.) No end card, no call to action, no web address.
Facts (Al Jazeera 26 Dec 2010; Mail & Guardian/Reuters 26 Dec 2010): Australia 98 all out on day one, 42.5 overs; last man Hilfenhaus c Prior b Tremlett 0; England 157/0 at stumps. Ball 1 (the miss) is not sourced; the final edge behind is.
Caption: Boxing Day 2010. All out for 98 🏏 #cricket #boxingdaytest #ashes #videogames #pixelart
YouTube title: Boxing Day 2010. All out for 98 🏏
Music: new chiptune, 150+ bpm, via music.pick().

## QA round 2 version (what was rendered, 26 Dec)
Three real consecutive balls (scene mcg10-98-3c, programme m1.L0-0.L1-0.L2-0): 42.3 swing and miss (dot), 42.4 swing and miss (dot), 42.5 bowled. Spoofed bowler Chris Tremlet; final scoreboard 98/10, 42.5 overs.

| Second | On screen | Box text | Viewer thinks |
|---|---|---|---|
| 0-2.5 | Bowler running in, ball 1, No. 11 swings and misses | AUSTRALIA 98/9 / 16 YEARS AGO TODAY (frame 0) | "Boxing Day 2010, nine down" |
| 2.5-5 | Blend, ball 2, swings and misses again | TREMLETT ON 3 WICKETS / ANDERSON HAS 4 | "One more for Tremlett" |
| 5-7.3 | Blend, ball 3, bowled (game's BOWLED!) | (same) | "Gone" |
| 7.3-9.5 | Footage runs on after the wicket | ALL OUT FOR 98 / IN 42.5 OVERS | "98!" |
| 9.5-11.3 | Last frame dims slowly | ENGLAND AT STUMPS / 157/0 | the punchline |

Facts: Tremlett 4-26 and Anderson 4-44 final, Bresnan 2-25 (so before the last wicket Tremlett had 3, Anderson 4); 98 all out in 42.5 overs; England 157/0 at stumps (Al Jazeera; Mail & Guardian/Reuters, 26 Dec 2010). Real names in the box follow learnings.md (overlays use real names, 12 Dec); in-game names spoofed.
Known mismatch: the real last wicket was Hilfenhaus caught behind (c Prior b Tremlett). About 200 seeded tries over five set-ups gave edges but never a catch at 98/9, so the game's bowled is used; the box never names how he was out, but the game's BOWLED! call is on screen. This is flagged to Michael as the first line.
