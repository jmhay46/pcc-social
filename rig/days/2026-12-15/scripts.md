# 15 Dec 2026 scripts (picks 2 and 3; reviewer fixes applied)
House look (template_v9): full-size gameplay, one pixel dialog box on the batting-view grass (y 1400) that opens once, steps size and types on; fixed FLASHBACK tag for A only; 8-frame soft blend between clips; edit.cta_card ending; chiptune 150+ bpm. Sixes/fours that go to the field view: dialog and tag fade out for the field view and back in after (as 14 Dec).

## A: The 438 game, scores level (South Africa, flashback)
Story: Australia made 434, South Africa are 434/9 with two balls left; Boucher hits a four and they win the greatest ODI. Same ground hosts SA v England on Thursday.
Tag (fixed): FLASHBACK: 5TH ODI, WANDERERS, 12 MAR 2006
Footage: scene wanderers-438 (ODI, SA 434/9 after 49.4 chasing 435, Boucher spoofed "Mark Bowcher" 46*, Lee spoofed "Bret Leigh"). One ball, driven, four, win.
- 0-1 s: batter in stance, scoreboard shows 434/9 (needs 1). Dialog types "AUSTRALIA MADE 434". Viewer: the 438 game?
- 1-2 s: dialog steps to "SCORES LEVEL / 2 BALLS LEFT" while the bowler runs in (run-up ramped 4-6x). Viewer: one hit wins it.
- 2-3.5 s: release, drive, ball off the bat (real speed). Viewer: is it enough?
- 3.5-6 s: ball runs to the rope, continuous (ramped), game's FOUR call. Dialog (back on batting view or on field view fade) "SOUTH AFRICA WIN / BY 1 WICKET". Viewer: SA fans cheer, AUS fans groan.
- 6-8 s: hold the game's win/celebration view; dialog steps to "438 CHASED. 1 BALL SPARE".
- 8-10.5 s: game dims, cta_card: "SAME GROUND. SA V ENGLAND, THURSDAY" / "PLAY IT YOURSELF" / PIXELCRICKETCLUB.COM / FREE. NO DOWNLOAD. PHONE OR LAPTOP.
Caption: Scores level at the Wanderers 🇿🇦 #cricket #proteas #videogames #pixelart #438game
YouTube title: Scores level at the Wanderers 🇿🇦
Facts (Cricinfo, 12 Mar 2006): AUS 434/4; SA 438/9 in 49.5, won by 1 wicket, 1 ball to spare; Ntini's single tied it at 434; Boucher's four off Lee won it. 1st Test SA v ENG at the Wanderers from Thu 17 Dec (Wikipedia, International cricket 2026-27). Staged: the in-game shot (driven) may differ from Boucher's lofted four; the overlay doesn't describe the shot.

## B: Three balls to survive the day (nightwatchman, New Zealand batting, universal)
Story: a bowler sent in as nightwatchman has to survive the last three balls of the day; he blocks two and is bowled by the last one.
No tag. Footage: scene nightwatchman-last-ball (Test, NZ 212/3 after 89.3 v AUS, day 1, under lights, No. 4 slot played by a skill-3 bowler spoofed "Matt Henree"). Three real consecutive balls: block, block, bowled (a nervy early push, not a slog).
- 0-1 s: batter already in stance, bowler at the top of his mark. Dialog "SENT IN AS NIGHTWATCHMAN / 3 BALLS TO SURVIVE". Viewer: oh no.
- 1-3 s: ball 1, run-up ramped, blocked. Dialog steps "2 BALLS TO GO". Viewer: OK, he's got this.
- 3-3.3 s: soft blend to ball 2.
- 3.3-5.5 s: ball 2, blocked. Dialog "1 BALL LEFT". Viewer: tension.
- 5.5-5.8 s: blend to ball 3.
- 5.8-8 s: ball 3, early push, stumps go, game's BOWLED call (no overlay repeating it). Dialog steps "LAST BALL OF THE DAY." Viewer: laughs, it's always the last ball.
- 8-9 s: hold on the broken stumps.
- 9-11.5 s: cta_card: "LAST BALL OF THE DAY" / "TAG THE MATE WHO'D GO LAST BALL" / PIXELCRICKETCLUB.COM / footer.
Caption: Three balls to survive the day 🌙 #cricket #testcricket #videogames #pixelart #pinkballtest
YouTube title: Three balls to survive the day 🌙
Facts: no real-match claims. The 🌙 only if the dev build's night look shows (scene tod night). Adelaide day-night Test from Thu 17 Dec is context only, not claimed on screen.

## As made (after script review and two QA rounds)
- Script review: A rejected once (hook, slow hold, "438 chased", caption length), fixed; B passed with fixes (no repeated line, #nightwatchman).
- A: added an opening Gibbs beat (scene wanderers-438-gibbs: lofted six, in-game 175* off 111) so the video reaches 10 s with live action; dialog "AUSTRALIA MADE 434 / GIBBS HIT 175 OFF 111", then "SCORES LEVEL / LAST WICKET, 2 BALLS LEFT" through the winning ball; card "SA WIN BY 1 WICKET / SA V ENGLAND HERE THURSDAY". The Ntini single that levelled the scores couldn't be made (400 tries: the rig doesn't run singles).
- B: the 3-ball scene's drawn replay slipped an extra ball in (three tries), so balls are three single-ball scenes back to back (89.0 -> 89.1 -> 89.2 -> bowled 89.3). Not night (the build showed daylight), so no "under lights" and no 🌙. Text: "NIGHTWATCHMAN / 6 BALLS TO STUMPS" -> 5 TO GO -> 4 TO GO -> 3 TO GO -> "OUT FOR 0 OFF 3"; card "3 BALLS SHORT / SEND A NIGHTWATCHMAN?".
