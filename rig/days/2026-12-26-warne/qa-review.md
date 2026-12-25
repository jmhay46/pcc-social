# QA review: 2026-12-26-warne-700 (stage 2)

## 1. Cold read (written from the contact sheet, caption and extra frames only)

Caption: "Boxing Day 2006. Warne's 700th 🏏 #cricket #shanewarne #boxingdaytest #videogames #pixelart"

- 0.0-0.75 s: game screen, England 95/2, "A. Straus 46", S. Clarke bowling. Tag "FLASHBACK: MCG, 26 DEC 2006" is there from frame 1, and the box types "BOXING DAY 2006, MCG" then "WARNE NEEDS ONE FOR 700". By about 0.75 s I know the setup: Warne is one away from 700. Hooked, and I'm expecting to see Warne.
- 0.75-1.7 s: Clarke bowls to Straus. No Warne yet. Slight "where's Warne?"
- 1.75-3.5 s: the view switches to the top-down field radar with RUN / CANCEL buttons. Square cut runs to the rope: FOUR!, 99/2. It's a nice shot, but it's not the story I was promised.
- ~4.0-4.6 s: full-screen "A FINE FIFTY! Andrew Straus, 50 runs" card with a big batter sprite. Readable, but the misspelt "Straus" is right in the middle of the screen. For a second this looks like a video about Strauss's fifty.
- ~4.6-5.0 s: jump. The score goes from 99/2 after 44.4 overs to 101/3 after 46.0. Collingwood is gone and Peterson is in, with no explanation. A cricket fan will notice a wicket vanished. The box changes to "STRAUSS ON 50 / SHANE WARNE TO BOWL" and the scoreboard shows S. Worne 0/14. Now the real story starts, almost 5 s in.
- 5.0-6.5 s: Warne's first ball: DOT BALL, "Left alone". Builds a little tension.
- 7.5-8.7 s: next ball. The ball is visible coming down, then BOWLED!, stumps everywhere, "Early swing, missed the blade". This is the payoff and it lands. The scoreboard flips to 101/4 and S. Worne 1/14 W.
- 8.7-10.7 s: the box below still says "SHANE WARNE TO BOWL" while the stumps are lying on the ground. It's stale and takes the edge off the moment. There's nothing to say "that's 700" for about 2 s.
- 10.7-12.9 s: the picture dims and freezes, and "WARNE'S 700TH TEST WICKET / NOBODY HAD GOT THERE BEFORE" types out mid-screen. A good line, but it arrives 2 s after the wicket over a still picture, and the video ends there. It would loop back to the hook.

How it feels: a clear hook and a satisfying bowled, but the first ~40% is a Strauss highlight (Clarke's four plus a fifty card) that delays the promised Warne moment. There's a visible score jump, and the wicket's caption is late.

## 2. Cold read compared with the intent

Intent: Warne on 699 bowls to Strauss on 50. A dot ball, then Strauss is bowled: the 700th, and nobody had got there before.
What a viewer gets: the hook is right, but the first ~4.2 s is a different story (Clarke bowls, Strauss hits a four, a full-screen "A FINE FIFTY! Andrew Straus" card). Then there's an unexplained jump (99/2 after 44.4 overs becomes 101/3 after 46.0, and Collingwood disappears). Warne's over only starts at ~5 s. The wicket lands at ~8.6 s under a box that still says "SHANE WARNE TO BOWL", and "700th" only appears at ~10.7 s over a frozen frame, with the closing box covering the broken stumps.
**The payoff matches, but the route doesn't. Fails on Makes sense, One story and Pace.**

## 3. Stage 2 items

| Item | Verdict | Reason |
|---|---|---|
| Hook (first 2 s) | PASS | The tag and "BOXING DAY 2006, MCG / WARNE NEEDS ONE FOR 700" are fully typed by ~0.75 s: clear tension, news in plain words. |
| Music plays the whole time | PASS | No silence over 0.3 s at -45 dB; the audio runs to 12.93 s, the same as the video. |
| Music is fresh | PASS | chip-261226 isn't in the last 14 rows of `stats/music-used.csv`; 155 bpm. |
| Not broken | PASS | No black, glitch or debug frames. The frozen end is deliberate (see Pace). |
| Text readable on a phone | **FAIL** | The hook box is only up fully typed for ~1.0 s (0.75-1.75 s) before the field view removes it: 8 words, not readable twice. Size, contrast and safe area are fine. |
| Text centred and tidy | PASS | The box and tag are centred on the blue line, line lengths balanced, no hanging words; the layout report is clean. |
| No smash cuts | PASS | Bat to field view to FOUR to the fifty card is the game's own flow; blends only between deliveries; `cuts: []`. |
| 13 Dec look | **FAIL** | (a) The closing box is moved to CARD_CY 1000 and covers the fallen stumps (box ~y 935-1060, stumps ~y 1025-1065 at full size): the dialog box must never cover the stumps, least of all the payoff. (b) The box is stale: "SHANE WARNE TO BOWL" sits under BOWLED! for ~2 s (8.6-10.7 s). |
| Ending / no end card | PASS | Ends on the payoff with no card, as the 18 Dec pivot requires. |
| Varied | PASS (note) | Same overall shape as 23 Dec's fastest BBL 100 (a milestone, then a dimmed closing box), and Australian again. Michael picked this idea for the Boxing Day timing, and the hook shape differs, so not blocking. |
| Music mood (150+ bpm, bright < 3%) | PASS | 155 bpm, bright 0.16%, -14.4 LUFS. |
| Gameplay honest | **FAIL** | Each ball is real, but across the beats the scoreboard doesn't add up: 99/2 (44.4) becomes 101/3 (46.0), Collingwood 24* vanishes and Peterson 0* appears, with nothing on screen to explain it. An Ashes fan will spot the wicket that went missing. |
| No real names | PASS (note) | In-game names are spoofed (S. Worne, A. Straus, Collingwud, Peterson, Flintof). The overlays use "SHANE WARNE" and "STRAUSS" under the house practice (as 23 Dec used FRASER-McGURK). Michael asked for Warne by name; Strauss's real name is his call. |
| Length 10-25 s | PASS | 12.9 s. (Watch this after fix 1: see below.) |
| Caption | PASS | 5 words, 1 emoji, 5 hashtags, #cricket first, #videogames and #pixelart, topical #shanewarne and #boxingdaytest. YouTube title: "Boxing Day 2006. Warne's 700th 🏏". |
| Font | PASS | All added text comes from `E.panel` (Jersey 15). |
| Makes sense (cold read) | **FAIL** | See section 2. The opening 4.2 s reads as a Strauss-fifty video. There's a "what happened there?" score jump, and the wicket has no words for 2 s. |
| Intentional, not slop | **FAIL** | The four and the fifty card (a third of the runtime, all staged, bowled by Clarke) don't move the Warne story along; the setup "Strauss on 50" can be told in words. |
| Matches the script | n/a | There's no reviewed stage-1b script in the day folder to compare against. Flagging it: the maker should point to one or note that it was skipped. |
| Narrative and pace | **FAIL** | One story only from 5 s. Still picture 10.7-12.9 s (2.2 s): the text types for ~0.6 s, then ~1.6 s static, and the 2 s before that (wicket to dim) adds nothing new. |
| Gut check | **FAIL** | Would watch to the end? Probably, but they'd feel the wait, and the "700" moment lands late. As it is: "maybe". |

### Slop check
- Words: no stock hooks, hype words, rule-of-three or emoji stacks; every hashtag is on topic. OK.
- Claims: 700th Test wicket, first to 700, Strauss 50 at 101/4 after 46.2 overs: all sourced. Staged and logged: the four, the dot ball, Clarke as bowler, the earlier scores, the day clock. OK, but the staged four is the part that causes the score jump.
- Footage: the game's own BOWLED! call tells the payoff. OK. The game's line "Early swing, missed the blade" is its real result call; leave it.
- Sameness: see Varied. Pace: still >2 s with only brief typing: **fix**.
- Cold test: a cricket fan would spot the score jump and the stale "TO BOWL" box: **fix**.

## 4. Verdict: FAIL (round 1)

## 5. Fixes (in `edit.py`)
1. **Drop the Strauss four and fifty beat** (segments 0-2: `b0` bat/field/res). Open frame 1 on Warne's over at 101/3, 46.0 (`b1`). Keep one box up from frame 0 through the dot ball and the wicket, e.g. `("BOXING DAY 2006, MCG", 54, INK), ("WARNE NEEDS ONE FOR 700", 46, GRN)`, stepping at the end of the dot ball to `("STRAUSS ON 50", 54, INK), ("WARNE NEEDS ONE FOR 700", 46, GRN)`. This removes the detour, the score jump, the 1-second hook box and the "Andrew Straus" card in one go.
2. **No stale box at the wicket:** at `hit`, step the dialog straight to the closing text instead of keeping "SHANE WARNE TO BOWL". Start the dim about 20 frames after `hit`, not after `e2 + 60`.
3. **Don't cover the stumps:** keep the closing text in the same box at the usual grass spot (CY ~1400, between pitch end y 1305 and the buttons y 1635), not `C.CARD_CY = 1000`.
4. **Length and still picture:** fix 1 leaves roughly 7 s of play (run-up ramped, dot ball, wicket). To stay ≥10 s without dead air, let the wicket run on at real speed to the game's celebration, and type a sourced third closing line, e.g. `("5/39 THAT DAY", 46, INK)`, so text keeps changing until the end. Keep the frozen tail with no new text ≤1.5 s. If it still comes out under 10 s, report the length to Michael rather than padding it.
5. Rebuild, rerun the automated QA and the contact sheet, and send to a fresh stage-2 review (round 2 of 2).

---

# Round 2 (fresh stage-2 reviewer, 10.17 s cut)

## 1. Cold read (written from the contact sheet, caption and extra frames only)

Caption: "Boxing Day 2006. Warne's 700th 🏏 #cricket #shanewarne #boxingdaytest #videogames #pixelart"

- 0.0-0.5 s: batting view, England 97/2 after 44.2 overs, "A. Straus 50(126)", S. Worne bowling. The tag "FLASHBACK: MCG, 26 DEC 2006" is fixed, and the box types "BOXING DAY 2006, MCG / WARNE NEEDS ONE FOR 700". Clear stakes straight away, and Warne is the bowler on screen. Hooked.
- 0.5-1.3 s: Worne runs in and bowls. The box is fully typed for only about 0.8 s, then fades at 1.3 s and that line never comes back. A first-time viewer gets "Boxing Day... Warne" but probably not "needs one for 700".
- 1.4-3.5 s: cut to the dark top-down field radar with RUN / CANCEL, "Ball in play / DANGER", no box. For about 1.2 s the ball just creeps down the strip: "what am I looking at?" for anyone who doesn't know the game. At 2.6 s "NO RUN / Outside edge" fades in (readable for about 0.8 s). It reads as "nearly": close, but not yet.
- 3.6-7.6 s: back to the batting view at 101/3 after 46.0 overs, Peterson in. The box says "COLLINGWOOD JUST OUT, 101/3 / STRAUSS STILL THERE ON 50", which explains the jump: the missing partner is covered, and a fan will believe it. Worne's next ball: DOT BALL, "Left alone". A little tension; the box is up for about 3.2 s, plenty of time.
- 7.6-8.2 s: next ball. The ball is visible, the stumps go everywhere, BOWLED! "Early swing, missed the blade". On the same frame the box steps to "WARNE'S 700TH TEST WICKET / NOBODY HAD GOT THERE BEFORE". The payoff lands, the box is fresh, and the stumps are clear of it. This is the moment, and it works.
- 8.2-9.1 s: the 700th line is fully typed for only about 0.9 s (its first line for about 1.4 s).
- 9.2-10.17 s: the box steps to "WARNE: 5 FOR 39 THAT DAY / ENGLAND ALL OUT FOR 159", fully typed at about 9.6 s; the video ends 0.6 s later and loops back to the hook.

How it feels: a clean, single story (Boxing Day, Warne one short, a near miss, a dot, then bowled for 700) with a satisfying wicket. But the words go by too fast at both ends: the hook line is gone after 0.8 s, and the two payoff lines get about 0.9 s and 0.6 s each. Most viewers will catch "BOWLED!" and "700TH" and lose the rest. The ending feels rushed: it cuts off just as it gets to the good bit.

## 2. Cold read compared with the intent

The story and order now match the intent: Warne to Strauss, a near miss, Collingwood just out (explained), a dot, bowled, "700th, nobody before", 5/39 and all out for 159. Round 1's detour, score jump, stale box and covered stumps are all fixed. What's left is timing: the two lines that carry the meaning (the hook "needs one for 700" and the payoff "700th, nobody had got there before") aren't up long enough to read, and the closing fact is barely seen at all. **The route matches now; the words don't land. That fails on readability, and so on the gut check.**

## 3. Stage 2 items

| Item | Verdict | Reason |
|---|---|---|
| Hook (first 2 s) | PASS | The tag plus "BOXING DAY 2006, MCG / WARNE NEEDS ONE FOR 700" is fully typed by about 0.5 s, with Worne on the scoreboard. Clear stakes in plain words. |
| Music plays the whole time | PASS | Automated QA is clean; it runs to 10.17 s. |
| Music is fresh | PASS | chip-261226 isn't in the last 15 rows of `stats/music-used.csv`. |
| Not broken | PASS | No black, glitch or debug frames; the end is clean (the game's own aftermath, not frozen). |
| Text readable on a phone | **FAIL** | Size, contrast and safe area are fine (the box spans about x 277-815, clear of the right-hand red zone, and ends at about y 1475, above the caption zone). Time on screen fully typed (from the box strip at 10 fps): the hook is up 0.5-1.3 s (**0.8 s**) and never reappears; the 700th line 8.2-9.1 s (**0.9 s**); 5 for 39 9.6-10.17 s (**0.6 s**). Only the Collingwood box (about 3.2 s) can be read twice. Round 1 failed the hook on this too, and it's now shorter. |
| Text centred and tidy | PASS | The tag and every box step are centred on the blue line, the lines are similar lengths, nothing is left hanging. The layout report is `ok`, with no problems. |
| No smash cuts | PASS | Bat to field view to NO RUN is the game's own flow; the blends come only between deliveries; `cuts: []`. |
| 13 Dec look | PASS | One box with a fixed tag; it steps and types; it's off on the field view (where it has to be) and blends back in. It steps to the payoff on the wicket frame, so nothing is stale, and it's clear of the stumps, batter, scoreboard and BOWLED!. |
| Ending / no end card | PASS | Ends on the payoff, with no card or call to action. |
| Varied | PASS (note) | Australian again after 23 Dec's BBL 100, and the same "milestone recreated" family. Michael picked this one for Boxing Day; the hook shape differs. Not blocking. |
| Music mood | PASS | 155 bpm, -14.4 LUFS, bright well under 3% (automated). |
| Gameplay honest | PASS | The scoreboard adds up: 97/2 (44.2) → 97/2 (44.3, edge, no run, Straus 50(127)) → 101/3 (46.0, explained by the box, Straus 50(130)) → dot, 50(131) → bowled at 101/4 (46.2), Worne 0/14 → 1/14 W. Strauss's real 50 off 132 matches. Staged balls are logged in the brief. |
| No real names | PASS (note) | In-game names are spoofed (S. Worne, A. Straus, P. Collingwud, K. Peterson, A. Flintof). The overlays use WARNE, STRAUSS and COLLINGWOOD under the house practice; Michael asked for Warne, so the others are his call. |
| Length 10-25 s | PASS (just) | 10.17 s. The fixes below make it longer, which is fine. |
| Caption | PASS | 5 words, 1 emoji, 5 hashtags, #cricket first, #videogames and #pixelart, topical #shanewarne and #boxingdaytest. |
| Font | PASS | All added text is Jersey 15 (`edit.dialog`/panel). |
| Makes sense (cold read) | PASS (note) | Every beat follows and the partner change is explained. Note: 1.4-2.6 s of the dark radar with no result yet is a brief "what am I looking at?"; the NO RUN / Outside edge call answers it. |
| Intentional, not slop | PASS | Each beat has a job: hook, near miss, situation, dot (tension), wicket, the record, the day's figures. No filler card. |
| Matches the script | n/a (flag) | There's still no reviewed stage-1b script in the day folder. The maker should note that it was skipped. |
| Narrative and pace | PASS (note) | One story, payoff last, something new at least every 1.5 s (no still-picture notes). But the payoff section is rushed, not slow: two text steps in 2.4 s, then the end. |
| Gut check | **FAIL** | They'd watch to the end (it's only 10 s) and feel the wicket, but "700th, nobody had got there before" and "5 for 39, all out 159" fly past. The emotional line is the one they can't read, so it's a "maybe", not a "yes". |

### Slop check
- Words: no stock hooks, no hype words, no rule of three, one emoji, every hashtag on topic. OK.
- Claims: needs one for 700, Collingwood out at 101/3, Strauss on 50, b Warne at 101/4, 700th, first to 700, 5/39, all out 159: all sourced (Cricinfo). Staged: the edge ball in the earlier over, the dot ball, the day clock. OK.
- Footage: the game's own NO RUN / DOT BALL / BOWLED! calls tell each ball, and the overlays add only the real situation. OK.
- Sameness: see Varied. OK.
- Pace: no still over 2 s. But the payoff text changes faster than anyone can read it: **fix** (below).
- Cold test: looks like it was made by someone who watches cricket. The only "huh" is the text vanishing before it's read.

## 4. Verdict: FAIL (round 2 of 2)

This is the last review round. After these timing-only fixes it goes to Michael marked "did not pass QA (round 2: text timing)", unless he wants one more look. The fixes are mechanical (holds and ramps) and don't change the story or the footage choice.

## 5. Fixes (in `edit.py`)
1. **Hook up for at least 2.0 s fully typed.** Ramp the creeping part of the field view (about 1.4-2.6 s, before NO RUN appears) to about 1.6x, and spend the saved time and up to about 1 s more on Beat A's batting view *before release*. Start the clip earlier in Worne's run-up (run-up ramp about 1.3x, so the bowler keeps moving), so "WARNE NEEDS ONE FOR 700" is fully typed from about 0.5 s to at least 2.5 s before the cut to the field view.
2. **Carry the stakes into Beat B** for anyone who missed the hook: change line 2 of the Collingwood box to `("WARNE STILL ON 699", 46, GRN)` (or `"WARNE STILL ONE SHORT"`). Strauss's 50 is already on the in-game scoreboard (A. Straus 50); if you'd rather keep "STRAUSS STILL THERE ON 50", leave it, since fix 1 alone clears the item.
3. **Payoff up for at least 2.0 s fully typed:** keep the step to "WARNE'S 700TH TEST WICKET / NOBODY HAD GOT THERE BEFORE" on the wicket frame, but don't step to the 5/39 box until at least 2.0 s after it's fully typed (about 10.2 s, not 9.2 s). Let the post-wicket footage run at real speed (the batter walking off and the new batter coming in), with no freeze.
4. **Closing line up for at least 1.7 s fully typed,** then end (about 12.3-12.6 s in total). If the aftermath footage would be static for more than 1.5 s in that tail, end at 1.5 s after the type-on completes rather than freezing.
5. Rebuild, rerun the automated QA (length, layout, still-picture notes, audio running to the new end) and the contact sheet, and check that the box strip timings match the above. No fresh stage-2 round is needed for timing-only changes: report "did not pass QA in 2 rounds, text holds fixed after round 2" to Michael with the new cut.
