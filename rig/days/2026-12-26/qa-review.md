# QA review: 2026-12-26-boxing-day-98 (stage 2)

**Verdict: FAIL** (round 1). The story is clear and the facts add up, but the pace and the dismissal break the rules. Four fixes are below. All are things the rig can do.

## 1. Cold read (written from the contact sheet, the caption and extra frames only)

Caption: "Boxing Day 2010. All out for 98 🏏 #cricket #boxingdaytest #ashes #videogames #pixelart"

- **0.0-1.0 s:** Batter's-eye Test view. Tag "FLASHBACK: BOXING DAY TEST, MCG, 2010" and the box "AUSTRALIA 98/9 / 16 YEARS AGO TODAY" are complete on frame 0. The scoreboard reads Test, Australia v England, 98/9, 42.3 ov, "B. Hilfenhouse 0(0)", "C. Tremlet 3/26". The bowler is already running in at the far end. Viewer: "Aus nine down for 98 at the MCG in the 2010 Ashes. I remember that." The tension is clear: will they get to 100?
- **0.9-1.6 s:** Ball 1. The batter swings early and misses: DOT BALL, "Early swing, bat outside the line". He's survived one.
- **1.6-3.5 s:** Nothing moves. The box retypes to "LAST MAN IN / NO. 11, ON 0" (done by about 1.8 s), then about 1.7 s of frozen picture. It adds a little stakes, but the scoreboard already says 9 down and 0(0). This is the first dead spot.
- **3.5-5.2 s:** A soft blend to ball 2. The bowler runs in, but he's a figure about 80 px tall at the far end, mostly behind the umpire. On a phone this reads as more waiting.
- **5.2-5.9 s:** Ball 2. Early swing again, BOWLED!, stumps everywhere, "Early swing, missed the blade". 98/10 at 42.5. The box types "ALL OUT FOR 98 / ON DAY ONE". The moment lands.
- **5.9-8.1 s:** Fully frozen: BOWLED! and the box, with no motion at all for about 2.2 s.
- **8.1-10.1 s:** The tag disappears and the box snaps narrower in one frame. The picture dims over 1 s, "ENGLAND AT STUMPS / 157/0" types on, then about 1 s of still frame and the end.

**How a viewer feels at the end:** The last line is the joke ("98 all out, then England batted all day without losing one"). An England fan grins and an Aussie winces. That works. But the last 4.2 s have no game motion at all, and 1.6-5.2 s is mostly waiting. A fan who remembers the day thinks "Hilfenhaus nicked it to Prior, he wasn't bowled". The video's big red BOWLED! sits under a FLASHBACK tag that says this is a recreation.

## 2. Cold read compared with the intent

Intent (script): AUS 98/9, last man in; he survives one ball, then **edges behind**; all out for 98; punchline England 157/0 at stumps.

What a viewer gets: the same setup, turn and punchline, in the right order. **But the turn is a bowled**, the game's own call in large red text, and not the real caught behind. Nearly half the running time is still. The story is right. The route is slow and one beat isn't true to the real moment.

## 3. Stage 2 items

| Item | Verdict | Reason |
|---|---|---|
| Hook (first 2 s) | PASS | The news is in plain words on frame 0 (AUSTRALIA 98/9, 16 YEARS AGO TODAY, the tag), the bowler is running in on frame 0, and the ball is released at about 0.9 s. |
| Music plays the whole time | PASS | silencedetect (-40 dB, 0.3 s) finds nothing. The audio runs to 10.1 s and eases off at the end (momentary loudness -16 to -21 LUFS over the last 0.3 s), with no hard cut. |
| Music is fresh | PASS | chip-261206 appears once in `stats/music-used.csv` (this video). New rig chiptune. |
| Music mood (150+ bpm, bright < 3%) | PASS | 155 bpm, dorian, bright 0.14%, -14.4 LUFS. A minor-ish mode suits a collapse. |
| Not broken | PASS | No black, glitch, loading or debug frames. The still spells are the game sitting after the ball, not a frozen encode (judged under Pace). |
| Text readable on a phone | PASS | Large Jersey 15 on cream, high contrast. Each box is fully typed for at least 1.5 s (the hook for 1.5 s, LAST MAN IN for 3.9 s, ALL OUT for 2.2 s, the stumps line for 1.8 s). Everything is inside the safe area. |
| Text centred and tidy | PASS | The box and tag sit on the centre line. Lines are balanced with no hanging words. The layout report is clean. The tag's top edge just touches the bottom of the pitch strip (about y 1272-1305) but covers nothing in play. |
| No smash cuts | PASS | Each ball runs continuously to its result. The only join is an 8-frame blend between the two balls (3.47-3.73 s). `cuts` is empty. |
| 13 Dec look | **FAIL** | At 8.1 s (frame 243 to 244) the dialog box snaps to a narrower width in one frame, and the FLASHBACK tag disappears for the closing line. The rule is one box that steps to new sizes over 4 frames, and a fixed tag that is never animated. The script also says "fixed tag ... the whole time". Cause: the outro branch of `rig/pcc_rig/short.py` (`draw`, `if i >= END`) builds `E.panel(outro, ...)` with no `minw` and never pastes `TAG`. |
| No end card or call to action (18 Dec rule) | PASS | Ends on the payoff line. No card, no web address, no promo. (This overrides the older "Ending and call to action" item.) |
| Varied, not samey | PASS (note) | The last two posts were a backyard relatable and a Christmas greeting, so this is a different format. **But** `2026-12-26-warne-700` is also built for today. It's another Boxing Day MCG Aus v Eng flashback with the same "Early swing, missed the blade" bowled and the same dimmed closing box. Only one of the two should go out today. If both go, they need to be days apart. |
| Gameplay honest | PASS | The batter swings at both balls. The scoreboard adds up: 98/9 at 42.3, dot at 42.4, W at 42.5 for 98/10. Hilfenhouse goes 0(0), 0(1), 0(2). Tremlet's over dots end in W. |
| No real names | PASS | Spoofed: Hilfenhouse, Tremlet, Harriss. No Michael. |
| Length | PASS (just) | 10.1 s. Watch this after the pace fix (see Fix 1). |
| Caption | PASS | 7 words, 1 emoji, 5 hashtags, #cricket first, #videogames and #pixelart included. It uses two topical tags (#boxingdaytest, #ashes) where the guide example has one. Both are accurate, so not blocking. YouTube title: "Boxing Day 2010. All out for 98 🏏". |
| Facts on screen | PASS (one log error) | 98 all out, day one, 42.5 overs, England 157/0 at stumps and 16 years ago today all match Al Jazeera and Mail & Guardian/Reuters, 26 Dec 2010. Tremlet shows 3/26 before the last ball, which fits his real 4-26 with 0 off the wicket ball. **But** "Changed while recording" says Tremlett's real final figures 4/26 show on the game's scoreboard. They don't: at 98/10 the scoreboard swaps the figures for the over dots. Correct the log, or show it (Fix 1 option a). |
| Makes sense (cold read) | **FAIL** | The text matches the picture and the beats follow on. But the FLASHBACK tag presents this as the real moment, and the deciding ball shows the wrong dismissal in the game's biggest text. The real one was Hilfenhaus c Prior b Tremlett 0. A fan who knows the day can fairly say "that's not what happened", and an Ashes post invites exactly that comment. The slop check says every fact on screen is checked; "No on-screen text names the mode of dismissal" isn't true, because the game's BOWLED! is on screen for 4 s. |
| Matches the script | **FAIL** | Two beats changed. (1) Edge behind became bowled. The change is explained, but it is worse than the script, not better. (2) The tag is dropped for the closing line (see the 13 Dec look). The length change is explained and fine. |
| Narrative and pace | **FAIL** | Measured with frame diffs on the whole frame, the bowler's end and the box area: **1.60-3.47 s still** (1.9 s, with only the box retyping in its first 0.25 s); **5.90-8.10 s still** (2.2 s, fully frozen, over the 2 s slop limit, and no text changes after 5.9 s); 8.1-9.1 s dim only; **9.1-10.1 s still**. From 5.9 s to the end there is no game motion at all (4.2 s, 42% of the video). The 3.8-5.2 s run-up does move, but the bowler is tiny and mostly hidden by the umpire, so it reads as waiting, not action. The holds come from the spec: `hold=66` on b1 and `hold=75` on b2. |
| Intentional, not slop | PASS | Every line earns its place. Nothing is generic. Nothing is padded except the holds above. |
| Gut check | **FAIL** | Would the target audience watch to the end and feel something? "Maybe." The punchline is good, but a viewer has to sit through 1.9 s of nothing after ball 1 and a 4 s freeze at the end to get it. "Maybe" is a fail. Fixing the pace should fix this. |
| Font | PASS | Our text is Jersey 15. "Early swing ..." is the game's own result call. |

## 4. Fails and the exact fixes

1. **Pace (stills of 1.9 s and 2.2 s, 4.2 s of no motion at the end).**
   In `rig/days/2026-12-26/build.py`:
   - set b1 `hold` from 66 to about 22, so ball 2's blend starts about 0.7 s after the DOT BALL call;
   - set b2 `pre` from 46 to about 30, or speed the run-up 2x with `style.ramp`, so the far-end run-up is under 1 s;
   - set b2 `hold` from 75 to about 36 (1.2 s on BOWLED! / ALL OUT FOR 98).

   That brings the video to about 7.5 s, under the 10 s minimum. Make the length back up with real footage, not holds:
   - (a) **preferred:** let the take run on into the game's own move to its innings scorecard, about 2 s after the last wicket. It's real and consecutive, it keeps the picture changing, and it should show Tremlet's 4/26, which makes the log's claim true. Put "ENGLAND AT STUMPS / 157/0" there (`outro_cy` in a measured empty band; if the scorecard has none, keep the closing line over the dimmed batting view, but no longer than 1.5 s still);
   - (b) or open one real ball earlier (the 9th-wicket ball, with Hilfenhaus coming in), but only if that wicket is sourced and logged.

   Target: nothing still over 1.5 s, apart from the closing line's last second.
2. **Wrong dismissal under a FLASHBACK tag.** Re-seed `mcg10-98-allout` for an edge **caught** by the keeper (or at worst slip) at 98/9 at 42.4-42.5. Try set-ups not in the 190 so far: the batter's skill at 1-2, a different swing timing (late, not early, to get an outside edge), and a seam or swing bowler type if the scene allows it. If the game still can't produce a catch in a bounded search (say 30 more minutes), don't ship it silently. Send it to Michael with the first line saying "real dismissal was caught behind; the game shows bowled". It's his call whether a recreated moment can change the mode of dismissal. Either way, correct the "Changed while recording" note: BOWLED! is on screen for about 4 s, so the mode of dismissal is named on screen, and 4/26 isn't shown.
3. **The closing box snaps and drops the tag (13 Dec look, script's "tag the whole time").** In `rig/pcc_rig/short.py`, in `draw()` under `if i >= END:`, build the outro panel with `minw=(TAG.width - 24) if TAG else 0` (as `box()` does). Paste `TAG` above it at `OCY - (o.height - 12) / 2 - (TAG.height - 12) / 2 + 2`. Step the size change from the last beat's box over 4 frames instead of swapping in one frame. This is a shared rig fix, so re-check `2026-12-26-warne-700` and the 25 Dec videos' outros too.
4. **Gut check:** this is fixed by 1. Re-judge it on the new cut.

## 5. Re-check list for round 2
- Frame diffs: no still over 1.5 s except the final second.
- Length 10 s or more, made from real footage only.
- The dismissal shown matches c Prior b Tremlett, or Michael has been told at the top.
- The tag is on every frame that has the box. The outro box changes size over 4 frames.
- The log matches what's on screen (figures, dismissal).
- Decide which of boxing-day-98 and warne-700 goes out today.

## Round 2

**Verdict: FAIL** (round 2 of 2). Most of round 1 is fixed. One fail is left: the 2.1 s freeze after the wicket. It's a one-number fix in `build.py`. The dismissal mismatch is not a QA fail on its own, but it's Michael's call and must be the first line he reads.

### Cold read (contact sheet, caption and extracted frames only)
- **0-1.2 s:** Test batting view. Scoreboard: Australia v England, 98/9, 42.2 ov, B. Hilfenhouse 0(0), C. Tremlet 3/26. Tag "FLASHBACK: BOXING DAY TEST, MCG, 2010" and box "AUSTRALIA 98/9 / 16 YEARS AGO TODAY" are complete on frame 0. Viewer: "Aus nine down at the MCG in the 2010 Ashes, last pair in."
- **1.2-2.5 s:** Swing and miss, DOT BALL. "He's hanging on."
- **2.5-4.4 s:** Blend to the next ball. The box types "TREMLETT ON 3 WICKETS / ANDERSON HAS 4". Very late swing, over the bat, DOT BALL. "Tremlett's after one more." This lands for England and Aus fans. A neutral viewer gets less from it than from "last man in", but the scoreboard backs it up.
- **4.4-7.0 s:** Blend, ball 3, early swing, BOWLED!, stumps everywhere, 98/10 in 42.5 overs.
- **7.0-9.4 s:** "ALL OUT FOR 98 / IN 42.5 OVERS". The picture is frozen for about 2 s.
- **9.4-11.3 s:** The picture dims and "ENGLAND AT STUMPS / 157/0" types on. The tag stays.
- **At the end:** England fan grins and Aussie winces. The punchline is clear and it reads like it was made by someone who watches cricket. The one sag is the freeze before the punchline. A fan who remembers the day will say "Hilfenhaus nicked it to Prior".

This matches the round-2 script's intent, except that the "footage runs on after the wicket" beat (7.3-9.5) doesn't actually move.

### Round-1 fails, re-checked
| Round-1 fail | Status |
|---|---|
| 1. Pace | **Partly fixed.** Ball 1 and ball 2 holds are fine now (still spans 0.73 s and 0.63 s). The 1.9 s dead spot is gone. **Still failing:** frame diffs (540x960, whole frame and game area above the box) show **7.33-9.43 s fully still** (2.1 s). The only change is a one-frame encoder blip at 8.33 s with no visible content, which is probably why the QA tool reported no still notes. The box finished typing at 7.3 s, so no text changes in that span either. Cause: b3 `hold=80` in `build.py` (round 1 asked for about 36). |
| 2. Wrong dismissal | **Handed to Michael.** About 200 seeded tries over five set-ups, no catch at 98/9. The script now logs it as a known mismatch, flagged as the first line, and the log no longer claims the dismissal isn't on screen. My decision: **acceptable to send with that flag**, not a hard fail. Whether a flashback may change the mode of dismissal is a policy question only Michael can answer, and our box never names the mode. If he says no, the video can't be made with the current game. |
| 3. Closing box snap and tag dropped | **Fixed.** The tag is on every frame, including the outro. The box stays 293-786 px wide (centred at x 540) across every beat. The height changes by 4 px in a single frame at 7.0 s and 9.47 s, which is invisible. Pass. |
| 4. Gut check | Re-judged below. |
| Log claimed 4/26 shows | Fixed. The round-2 notes no longer claim it. |

### Stage 2 items (round 2)
| Item | Verdict | Note |
|---|---|---|
| Hook | PASS | News in plain words on frame 0. Ball released at about 1.2 s. |
| Music whole time, fresh, mood | PASS | chip-261206, 155 bpm, bright 0.14%, -14.4 LUFS. The automated check found no silence. |
| Not broken | PASS | No black, glitch or debug frames. The 8.33 s blip isn't visible. |
| Text readable / centred / tidy | PASS | Jersey 15. Box centred, lines balanced. Each box is up for at least 1.7 s after typing. The layout report is clean. |
| No smash cuts | PASS | Three real consecutive balls joined by blends. `cuts` is empty. |
| 13 Dec look | PASS | One box, fixed tag, soft blends. |
| No end card or CTA (18 Dec) | PASS | |
| Varied, not samey | **OPEN (not this video's fail)** | Round 1 noted that `2026-12-26-warne-700` is also a Boxing Day MCG Aus v Eng flashback with the same bowled call and dimmed outro. Still unresolved: only one goes out today. |
| Gameplay honest | PASS | Three swings at three balls (early, very late, early). Scoreboard 98/9 at 42.2, dots, then W for 98/10 at 42.5. Hilfenhouse goes 0(0) to 0(3). |
| Names | PASS | In-game names are spoofed (Hilfenhouse, Tremlet, Harriss). Real names in the overlay (TREMLETT, ANDERSON) follow WORKFLOW.md "Overlays use real player names" and the slop check's "overlays add ... the real name". |
| Facts | PASS | Tremlett 4-26 and Anderson 4-44 final, so 3 and 4 before the last ball. 98 in 42.5 overs, England 157/0 at stumps. All are sourced in scripts.md. |
| Length | PASS | 11.3 s. Still 10.3 s or more after the fix. |
| Caption | PASS | 7 words, 1 emoji, 5 hashtags, #cricket first. |
| Makes sense | PASS (flagged) | The beats follow on and the text matches the picture. The dismissal is the flagged exception (see above). |
| Matches the script | **FAIL (minor)** | The script's "7.3-9.5 footage runs on" beat is a frozen frame. The fix below makes it true to the length intended. |
| Narrative and pace | **FAIL** | The 2.1 s still at 7.33-9.43 is over the 1.5 s limit and over the 2 s slop limit, with no text changing. It sits right before the punchline. |
| Intentional, not slop | PASS | |
| Gut check | PASS after the fix | The story is fast up to the wicket and the punchline is good. With the freeze it's a "probably". Without it, yes. |

### Fail and exact fix
1. **2.1 s freeze after the wicket (7.33-9.43 s).** In `rig/days/2026-12-26/build.py`, line 10, change b3 `hold=80` to `hold=50`. That holds BOWLED! / ALL OUT FOR 98 for about 1.1 s after the text finishes typing, then goes into the outro dim. New length is about 10.3 s, which is still 10 s or more. Re-render, then check with a frame diff that nothing is still for over 1.5 s apart from the final second (the outro's last still is 0.87 s now).

### What goes to Michael
This was QA round 2 of 2, so the criteria say it goes to Michael marked **"did not pass QA"** even after the fix. Put these lines at the top, in this order:
1. "Real last wicket was Hilfenhaus caught behind (c Prior b Tremlett). The game shows BOWLED!: about 200 seeded tries never gave a catch. Your call whether a flashback can change how he was out."
2. "Did not pass QA round 2: a 2.1 s freeze after the wicket. Fixed with b3 hold 80 to 50." Re-render, re-run the frame diff, and say whether it passed.
3. "Only one of boxing-day-98 and warne-700 should go out today."
