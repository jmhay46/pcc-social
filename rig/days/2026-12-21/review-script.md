# Script review, 21 Dec: "Last ball before tea" (Stage 1b + slop check)

**Verdict: REJECT.** Two things need fixing before recording: the closing line is wrong, and the result is held too long with nothing new on screen. The story is strong, so it should pass once these are fixed.

A viewer would read this as: "Bavuma batted all day to keep a huge chase alive, and edged the very last ball before tea." That is what the script intends.

## Stage 1b checks

| Check | Result | Reason |
|---|---|---|
| Narrative | PASS | It fits in one sentence. Setup: 81*, last ball before tea, 249 needed. Turn: he plays at the new ball. Payoff: edge, caught, OUT. The closing line follows from the payoff and adds nothing new. |
| Slow | **REJECT** | From 5 to 8 s the game's OUT call is "held on the result" for up to 3 s, and the box is hidden in the field view, so no new text or action arrives for more than 1.5 s. The run-up (ramped up to 6x) and the cut to the delivery are fine. |
| Weak hook | PASS | In the first second "BAVUMA 81 NOT OUT / LAST BALL BEFORE TEA" over his batting view makes the tension clear, and the tag says where it happened. |
| Not cohesive | **REJECT** | The closing "249 TO WIN TODAY" clashes with the "YESTERDAY" tag. It is also not true: tea on day 4 still left the evening session, so the target on day 5 (today) is not 249. "ENGLAND TAKE THE NEW BALL" suggests the new ball was taken on this ball, but it was the second new ball, taken earlier. "SA NEED 249 MORE" repeats the game's own board, which shows the 551 target. |
| Can be made honestly | PASS, with a flag | A caught-behind edge is an unlikely result rather than an impossible one, so the seed search covers it. The score adds up: 551 − 302 = 249, and the score becomes 302/6 after the wicket. The in-game names are spoofed. **Flag:** Stage 1b in reviewer-criteria lists "a real player's name on screen without Michael's OK" as a reject, and learnings.md says real-name exceptions cover only people Michael names (Clayton). The slop check (13 Dec) and your brief allow real names in overlays. I've followed the brief, but the docs disagree and should be brought into line. |
| Length (10 to 25 s hard limit) | At risk | The script runs about 10 to 11 s, right at the floor. Shortening the hold (the fix below) without adding time elsewhere would take it under 10 s and fail QA. |

## Slop check

- Words: PASS. There are no stock hooks or hype words, and every line is a plain fact.
- Claims: **FIX.** "249 TO WIN TODAY" is not correct on 21 Dec. Everything else matches the facts logged as real.
- Footage: PASS. The game's own OUT call and scoreboard tell the result, and the overlay adds only the real situation and name. One risk: the script hides the box on the field view and brings it back later. Make sure it reappears with the dialog stepping to its new size, not popping in, since pop-ins fail on sight.
- Sameness: minor. The caption "One ball before tea. Gone 😩" follows the same pattern as "First ball of the Test. Gone" from 12 Dec. That is fine if it isn't in the last 3 posts. Otherwise use "Last ball before tea. Edged 😩".
- Cold test: PASS. It reads like something made by a person who watches cricket.
- Caption format: PASS. It has 5 words, one emoji and 5 hashtags with #cricket first. The YouTube title is correct.
- Ending: PASS. There is no end card and no call to action, as the 18 Dec rule requires.

## Fixes (concrete)

1. **Closing line:** change it to `SA 302/6 AT TEA / STILL 249 SHORT`, or to the real stumps score on day 4 if it has been checked and logged (for example `STUMPS: SA [x]/[y], [z] TO WIN`). Do not use "TODAY".
2. **Result hold:** keep the OUT call at real speed for 1 s at most past the catch, then start dimming at about 6 to 6.5 s.
3. **Keep it at least 10 s:** use the time saved from the hold on the closing panel. Step it in two lines (line 1 at about 6.5 s, line 2 at about 8 s) and hold to about 10.5 to 11 s. The video then lands near 11 s with something new every 1.5 s.
4. **Second line:** replace `SA NEED 249 MORE` (the board already says it) with `ALL DAY. 161 BALLS`, the real ball count, which raises the stakes the board can't show. Or keep it only if the game's board does not show the runs still needed.
5. **Third line:** change it to `SECOND NEW BALL` or `ATKINSON, SECOND NEW BALL` so it's accurate.
6. **Box on the field view:** if the catch cuts to the field view, bring the box back only at the closing panel, stepping open to the new size.
7. **Docs:** ask the main agent to bring the real-name rule into line across reviewer-criteria Stage 1b, Stage 2 and learnings.md.

---

# v2 review (21 Dec, after the coordinator's 07:25 change)

**Verdict: REJECT.** v2 fixes all the timing and wording problems from v1. But the dismissal is now one that never happened, inside a video that is tagged as a flashback of a real ball.

| Check | Result | Reason |
|---|---|---|
| Narrative | PASS | Setup, turn and payoff are still clear, and the payoff comes last. |
| Slow | PASS | The hold is now 1 s and the closing panel steps in at about 6.5 s and 8 s, so something new arrives within every 1.5 s. The run-up is ramped. |
| Weak hook | PASS | It is unchanged from v1 and still makes the tension clear in the first second. |
| Length | PASS | About 11 s, inside the 10 to 25 s limit. |
| Can be made honestly | **REJECT** | Under the FLASHBACK: WANDERERS tag, the script recreates a named real ball, and the real ball was a faint edge caught by the keeper. v2 shows him missing it and being bowled. The game can't make the real result here (more than 1,600 tries, and the game never gives catches to the keeper), so by Stage 1b this beat "needs something the game can't do". Leaving the mode of dismissal out of the text doesn't fix it, because the stumps going is the picture itself. |
| Makes sense / cold test | **REJECT** | The target audience for this video is SA and England fans who followed day 4. Many saw the edge, and they would fairly think "that's not what happened". The slop check fails anything a fan could call made up. A miss and bowled also changes the story: "the new ball found his edge" (line 3 of the script) turns into "he missed a straight one". |
| Script consistency | **REJECT** | The script contradicts itself. Line 3 still says "finds his edge". Line 15 still says "held 1 s past the catch". The note on line 26 still describes a catch in the slips or gully. Only the v2 note says the take is bowled. |
| Claims | Check | "BATTED ALL DAY" is not in the real facts that are logged. 161 balls is real, but whether he batted from the start of day 4 isn't recorded. Check it and log it, or say "161 BALLS" only. |
| Caption, ending, words | PASS | No change from v1. |

## Ways forward (pick one)

1. **Change the moment (preferred).** Recreate a different real moment from the Wanderers Test that the game can play honestly: a bowled, an lbw, a catch in the field or a milestone. "Last ball before tea" only works if the ball is right.
2. **Accept a catch near the real one only if Michael agrees.** An edge caught in the slips is closer to the real ball than a bowled, but it is still not the keeper. It needs Michael's OK and an honest line in the caption or log. If the slips edge also won't carry, drop this ball.
3. **Fix the game (not for today).** Allow catches to the keeper in pcc-dev (core.js filters the keeper out of catchers). Caught behind is the most common Test dismissal, so this gap will keep blocking recreated moments.

Whichever way you go, update lines 3, 4, 15 and 26 of the script so they describe what will actually be filmed.
