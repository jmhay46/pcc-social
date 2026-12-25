# Stage 2 QA review: 2026-12-23 fastest BBL 100 (14.2 s)

## 1. Cold read (written from the contact sheet + caption only, before reading any other file)

Caption: "32 balls. Fastest BBL hundred ever 🔥 #cricket #BBL #videogames #pixelart #cricketlover"

- 0.0-1.5 s: Behind-the-bowler pixel broadcast view. A small white box types on: "BBL: SIXERS v RENEGADES, 22 DEC / FASTEST 100 IN BBL HISTORY / FRASER-McGURK, LAST NIGHT". Scoreboard says Fraser-McGirk 44(17), 56/0 after 4.1 overs. Bowler runs in, ball delivered by ~1.25 s. I get it quickly: a game is replaying a real record from last night. The box is small (about half the screen width, small text), sitting in the lower-middle of the frame.
- 1.5-3.0 s: Cut to the top-down field view, ball hooked into the air, "SIX!", 75 m. Score goes to 62/0, Fraser-McGirk 50(18). A faint in-game "A FINE FIFTY" banner flashes behind. Feels quick and punchy.
- 3.0-4.0 s: Score jumps to 88/1, 72(24) after 5.4 overs, so time has been skipped (a wicket fell somewhere). A casual viewer won't mind; a cricket fan will see the jump but it reads as "highlights".
- 4.0-5.5 s: Box: "OLD RECORD: 39 BALLS / STOOD FOR 12 YEARS". Clear stakes.
- 6.0-7.0 s: Lofted cover drive for SIX, 78(25).
- 7.5-8.5 s: Score jumps again to 113/1, 94(31). Box: "31 BALLS FACED / 100 NEXT BALL BEATS IT BY 7". Good tension: I know the next ball matters and that it needs a six.
- 9.0-11.0 s: The ball is hit high over the off side; outcome isn't shown as a "SIX!" splash on the sheet, but at 11 s the game's own celebration: "WHAT A KNOCK! Jake Fraser-McGirk, 100 runs", batter with bat raised, 100(32), 119/1.
- 11.8-14.2 s: Dimmed still of the celebration; box types on: "100 OFF 32 BALLS / NEW BBL RECORD / FINISHED ON 130 OFF 50". Ends.
- How I feel at the end: "Nice, that was the record knock from last night done in a video game." Satisfying payoff; the setup (39-ball record, needs it next ball) pays off. Mild flatness in the last 2.4 s (still picture, nothing moving, and the "WHAT A KNOCK" banner under the box is dimmed). I don't learn what the game is called or where to play it, but the caption tag #videogames and the pixel art make clear it's a game.
- Questions a first-time viewer might have: is this a real game I can play? (nothing on screen says so; acceptable under the no-end-card rule). Box spelling "McGURK" vs game "McGirk" (deliberate per house rules, most viewers won't notice). Scoreboard "Melbourne Renega v Sydne..." vs box "SIXERS v RENEGADES": order differs, minor.

(Correction after zooming in: the closing line reads "FINISHED ON 136 OFF 50", not 130. The contact sheet was too small to read it.)

## 2. Cold read compared with the intent (scripts.md v2 + re-review fixes)
The story I got matches the intent: the record and his fast start (44 off 17, then a hooked six to 50 off 18 with the game's "A FINE FIFTY!" call), the stakes (an old record of 39 balls that stood for 12 years), the turn (31 balls faced, 100 next ball beats it by 7), the payoff (six, "WHAT A KNOCK!", 100 off 32), and a short coda (136 off 50). The text agrees with the scoreboard every time. One sentence: "A game recreates Fraser-McGurk's record 32-ball BBL hundred from last night." **Makes sense: PASS.**
The one place my cold read stumbled was reading speed: on the contact sheet, box 3 (the turn) only shows up in one sampled frame. Measured below, it is fully typed for under a second.

## 3. Stage 2 QA items

| Item | Result | Reason |
|---|---|---|
| Hook | PASS | By 0.0-0.3 s "FASTEST 100 IN BBL HISTORY" is on screen with the tag, and the scoreboard shows 44(17). The news is in plain words in the first second. |
| Music plays the whole time | PASS | silencedetect (-45 dB, 0.3 s) finds no gaps. The last 0.5 s averages -20 dB, so there's no cut-off to silence. -14.4 LUFS. |
| Music is fresh | PASS | chip-231557 has never been used (not in music-used.csv). 155 bpm dorian, upbeat, bright 0.14%. |
| Not broken | PASS | No black, glitch, loading or debug frames. The still at 11.8-14.2 is the hundred celebration, then the closing box. It ends cleanly on the held box. |
| **Text readable on a phone** | **FAIL** | Size, contrast (Jersey 15, cream box) and safe area are all fine, but the time on screen is too short. Sampled at 5 fps: **box 3 "31 BALLS FACED / 100 NEXT BALL BEATS IT BY 7"** fades in at about 7.2 s, finishes typing at about 7.8 s and starts fading at about 8.6 s, so it is **fully readable for about 0.8 s**. **Box 2 "OLD RECORD: 39 BALLS / STOOD FOR 12 YEARS"** is fully typed from about 4.0 to 5.2 s, **about 1.2 s**. Neither can be read twice, and box 3 is the turn of the whole story. The speed-up for the re-review's pace fix took too much time away from them. The opening box (about 1.2 s typed plus the fade) and the closing box (about 2.0 s held) are fine. |
| **Text centred and tidy** | **FAIL (small)** | Every box is centred on the blue line, the layout report is empty, and no words hang alone on a line. But the fixed tag is about 540 px wide while the dialog box under it is about 530 px (box 1), **about 450 px (box 2)** and about 490 px (box 3), so the stacked boxes are visibly different widths ("Boxes stacked together are the same width"). |
| No smash cuts | PASS | `cuts` is empty. Every delivery runs from release to the result call. |
| **13 Dec look** | **FAIL** | Full-size footage, one dialog box, soft blends, no wipes or pop-ins: all good. But the **closing box (about y 910-1078) sits over the batter's raised bat** and the dimmed "SIX! / Lofted cover drive" call in the celebration frame. The rule says the box never covers the batter or the game's result call, and the raised bat is the hero image of the payoff. There is empty space between "Jake Fraser-McGirk, 100 runs" (bottom about y 455) and the top of the bat (about y 700). |
| Ending (no end card, 18 Dec pivot) | PASS | It ends on the payoff with a closing line over the dimmed last frame and no call to action, as the house rules want. |
| Varied, not samey | PASS (note) | The format is a recreated moment with a record chase, which differs from the last two posts (relatable backyard, prediction question). **Note for Michael:** the post before last ("Sorry about the fence, Nan", Travis Head) was also Australian. Stage 1 counted it and allowed an Australia pitch (2 of the last 4). It's a different series and format, and suits TikTok's AU/NZ audience, so this isn't a fail, but put it on TikTok first. |
| Music fit | PASS | 155 bpm upbeat chiptune, not chill, not piercing. |
| Gameplay honest | PASS (nit) | Runs add up on every scoreboard (56→62, 88→94, 113→119). The bat goes where the shot goes. Nit: from 5.5 to 7.2 overs there are 8 legal balls, but the batters' balls faced only rise by 7 (JFM 25→31, Peek 2→3). It's staged and nobody will see it, but log it with the other staged numbers. |
| Names | PASS | The game shows "Fraser-McGirk" (spoofed). The overlays use the real name of the subject only (house rule), and no second real name appears (Simmons was removed). No Michael. |
| Length | PASS | 14.2 s. |
| Caption | PASS | "32 balls. Fastest BBL hundred ever 🔥": 6 words, 1 emoji, 5 hashtags with #cricket first, #BBL topical, games and pixel tags. The YouTube title matches. |
| Makes sense (cold read) | PASS | See section 2. |
| Intentional, not slop | PASS | Every beat moves the record chase on, and the lines are real numbers, not adjectives. See the slop check. |
| Matches the script | PASS | It follows the v2 beats in order, with the re-review fixes (box 2 wording, sped run-ups). The game's own "A FINE FIFTY!" call at about 3.3 s is an improvement, not a deviation. The only cost of the speed-up is the reading time above. |
| Narrative and pace | PASS | Something new at least every 1.5 s. The 11.8-14.2 still has the box typing on, then about 2 s of hold, which is the read time for the payoff. The picture is the point. |
| Gut check | PASS once fixed | An AU/NZ fan watches to the end. "100 next ball beats it by 7" makes real tension, and the six plus "WHAT A KNOCK!" pays it off. But the tension line has to be readable, or the turn is lost on a first watch. |

## 4. Slop check
- Words: no stock hooks or hype words. The 🔥 is the only emoji. Every hashtag is relevant. Clean.
- Claims: fastest BBL 100, 100 off 32, old record 39 balls, 12 years (Simmons 2013-14), 136 off 50, 119 at the hundred: all sourced in scripts.md. "31 BALLS FACED / 100 NEXT BALL BEATS IT BY 7" is true by definition. Staged items (the 50 and 100 coming as sixes, 72/78/94, the wicket, bowlers, partner) are logged. Clean.
- Footage: the game's own scoreboard and calls (SIX!, A FINE FIFTY!, WHAT A KNOCK!) tell the story. Clean.
- Sameness: the record-chase structure and the countdown box are new compared with the last 3 posts. Clean.
- Pace: the still notes are covered above. Cold test: reads as made by someone who watched last night. Clean.

## 5. Verdict: **FAIL** (round 1). Three small edit fixes; story, footage, music and caption stay the same.

## 6. Exact fixes
1. **Reading time (must).** Keep boxes 2 and 3 fully typed and still for **at least 1.6 s** before they start fading into the field view. Box 3 needs about +0.8 s and box 2 about +0.4 s. Get it by starting the box (open + type) at the start of the blend into the clip rather than after it, and/or easing the run-up ramp on those two beats only. Don't slow the ball in flight or add stills. The total goes to about 15.4 s, which is fine.
2. **Closing box position (must).** Move the closing box up into the empty dimmed space between the "Jake Fraser-McGirk, 100 runs" line and the top of the raised bat: centre about y 575 (top about 495, bottom about 660 for the current 168 px height). It must not cover the bat, the batter or the dimmed "SIX!" call. If it doesn't fit, cut the padding before the font size.
3. **Equal widths (must).** Give the dialog box a minimum width equal to the tag's (about 540 px) on beats 1-3, so tag and box stack as one block. Centre the text inside it as now.
4. (Log only) Add to the staging log that the balls-faced counts between the 72 and 94 beats are one ball short of the legal deliveries bowled (5.5 to 7.2 overs).

After the fixes, re-run the automated QA (layout, cuts) and send me a new contact sheet with 5 fps samples around 3.5-9.5 s for round 2.

---
# Round 2 (re-render, 15.0 s)

Checked: new contact sheet, /tmp/qa23b/mid.png, /tmp/qa23b/last.png, plus my own 10 fps strips of the beat-2 run-up (3.5-5.6 s) and the closing box (12.4-15.0 s), crops of all three boxes measured pixel by pixel, silencedetect, and the layout report.

| Item | Result | Reason |
|---|---|---|
| Fix 1: reading time | PASS | Box 2 is fully up from about 3.6 to 5.4 s (about 1.8 s) and box 3 from about 8.1 to 9.8 s (about 1.7 s), both before the fade to the field view. |
| "Still picture 3.7-5.5 s" | PASS | At 10 fps the bowler walks in on every frame, the game's target ring appears at about 4.5 s, the ball is released at about 4.7 s and is in flight until 5.5 s. That's real movement the detector doesn't see because the sprites are small. Nothing new for at most about 1.1 s, under the 1.5 s limit. |
| Fix 2: closing box | PASS | The box is at about y 485-650, between "Jake Fraser-McGirk, 100 runs" (about y 455) and the top of the bat (about y 700). It no longer covers the bat, the batter or the SIX call. It opens at 12.5 s, is fully typed by 13.2 s and holds for 1.8 s to 15.0 s. The 12.6-15.0 still has text typing on and then the payoff read, so the picture is the point. |
| **Fix 3: box widths** | **FAIL (not applied)** | Measured in the render: tag about 540 px; box 1 about 531, **box 2 about 463**, box 3 about 499. That's the same as round 1. Cause: `widen()` in `cut.py` pads the lines with spaces, but `E.panel` → `_wrap` → `_greedy` splits on `text.split()`, which drops the spaces. So the panel never gets wider, and the loop runs to n = 40 and returns lines with 40 discarded spaces on each side. |
| **Type-on (13 Dec look)** | **FAIL (new regression)** | Side effect of the same bug: `chars=len(spec[0][0]) + …` now counts the 80 padding spaces, but the drawn rows are stripped. The character budget is about 80 too high, so **line 2 of every box appears complete at once instead of typing on**. Box 1 at 0.0 s already shows "FRASER-McGURK, LAST NIGHT" (in round 1 it was mid-type at 0.25 s), and boxes 2 and 3 fade in with both lines whole. The coordinator's "2 characters a frame" isn't what renders. Pop-ins are a fail on sight, and the 18 Dec type-on is part of the look. |
| Hook, music, not broken, cuts, layout, names, caption, length, makes sense, slop, gut check | PASS | Unchanged from round 1. silencedetect finds no gaps, the layout report is empty, the length is 15.0 s, and the story and text are unchanged. |

## Verdict round 2: **FAIL**
This is one bug, and fixing it fixes both fails. Everything else now passes.

## Exact fix
1. In `pcc_rig/edit.py` `panel()`, add a `minw=0` parameter and set `bw = max(bw, int(minw))` right after `bw` is computed (before `fw, fh = bw, bh`). The text is already centred with `(bw - getlength)/2`, so lines stay centred and the height doesn't change.
2. In `days/2026-12-23/cut.py`, delete `widen()` and its call. Pass `minw=TAG.width - 24` (the panel image includes 24 px of shadow, so match the tag's drawn box) in the `E.panel(...)` call for the dialog box, and in any `E.panel`/`dialog` size call used for the box's open and resize steps, so the open animation uses the same width.
3. Re-render, then check that (a) line 2 types on again in all three boxes, (b) box 2 and box 3 are each still fully typed and still for at least 1.6 s before the fade. The type-on now eats about 0.3 s, so box 2 (currently about 1.8 s) may need 2-4 more frames before the run-up, and (c) the box edges line up with the tag's.

Note: this is past the 2-round limit in reviewer-criteria. If the re-render goes to Michael without another QA pass, mark it "did not pass QA (round 2: box width/type-on bug, fix in hand)". It's worth one quick check of points 3a-c first, though, since everything else passes.

---
# Round 3 quick check (re-render, 15.3 s): the three points from round 2

| Check | Result | Evidence |
|---|---|---|
| a. Type-on is back | PASS | Box 1 at 0.1 s shows "FR", at 0.3 s "FRASER-McGURK,". Box 2 at 4.0 s shows "STOOD FOR 12". Box 3 at 8.1 s shows "100 NEXT BALL BE". Line 1 is there at once and line 2 types on, as the 18 Dec look requires. No pop-ins. |
| b. Boxes 2 and 3 fully typed for 1.6 s | PASS | Box 2 is complete at 4.12 s and still complete at 5.65 s, fading at about frame 171 (5.7 s), so about 1.6 s. Box 3 is complete at 8.32 s and still complete at 9.93 s, fading at about frame 299 (9.97 s), so about 1.65 s. |
| c. Edges line up with the tag | PASS | Pixel scan at 12 timestamps: the tag spans x 275-810 and the dialog box x 275-816 (the extra 6 px is the box's hard shadow). The left edges are identical and the bodies match on all three boxes. Text is still centred. |
| Regression sweep | PASS | silencedetect finds 0 gaps. The layout report is ok with no problems and no cuts. The closing box is unchanged: clear of the bat, fully typed, held to the end. Beat 1 eased to 1.6x and beat 3 got 4 more frames; both still under the 1.5 s nothing-new limit, with the bowler moving throughout. Length 15.3 s. |

## Final verdict: **PASS**
Every Stage 2 item now passes (round 1 table, plus round 2 fixes 1-2, plus this check). It's ready for Michael. Points to tell him:
- The previous post ("Sorry about the fence, Nan", Travis Head) was also Australian. Suggest TikTok first (AU/NZ audience).
- Staged numbers are logged in scripts.md: the 72/78/94 scores, the sixes for the 50 and 100, the wicket, bowlers, partner, and the balls-faced count that is one short between 5.5 and 7.2 overs.
