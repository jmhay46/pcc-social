# QA review, video B "Jamieson's 100th" (27 Dec 2026)

## Cold read (contact sheet + caption only)
- 0-2 s: Aus v NZ Test, 74/2. Box: HEAD ON 48 / JAMIESON ON 99 WICKETS. Clear tension: who gets their milestone? Head leaves one: DOT BALL.
- 2-4.7 s: another dot ball, early swing past the bat. Tension builds.
- 4.7-6 s: JAMIESON / TO HEAD, run-up, release.
- 6-8 s: field view. A "Smyth is quick … SAFE" bar with big RUN / CANCEL buttons comes up, then CAUGHT! Diving catch at Point. For a moment it's hard to tell what's happening: SAFE and CAUGHT are on screen together.
- 8.4-10.1 s: screen dims, 74/3, box: JAMIESON'S 100TH / 25 TESTS, LEVEL WITH HADLEE. The caption makes it clear Head fell 2 short.
- How a viewer feels at the end: the story lands (Head misses his 50, Jamieson gets his 100th), with a small "nice" for NZ fans. The run panel muddies the moment of the wicket.

## Stage 2
| Item | Result |
|---|---|
| Hook | PASS: both milestones are on frame 0 |
| Music the whole time | PASS (automated QA) |
| Music fresh | PASS (150 bpm, not used before) |
| Not broken | PASS |
| Text readable on a phone | **FAIL**: the HIGHLIGHTS tag is about 1% of frame height (roughly 7 pt on a phone), so it can't be read. The main lines are only body-text size, and the box takes up about 46% of the frame width |
| Centred and tidy | PASS (layout report clean) |
| No smash cuts | PASS (no cuts) |
| 13 Dec look | PASS: one dialog, soft blends, hidden on the field view |
| Ending / CTA | PASS: no end card, as the team rule says |
| Varied | PASS (country spread waived by Michael) |
| Music upbeat, not bright | PASS (bright 0.09%) |
| Gameplay honest | PASS: the scoreboard adds up, 74/2 → 74/3 |
| No real names in game | PASS: Heed, Jamiesun, Smyth, Grean |
| Length | PASS, 10.1 s (only just) |
| Caption | PASS: 5 words, 1 emoji, 5 tags |
| Makes sense | **FAIL**: the run prompt ("SAFE", RUN / CANCEL) covers the bottom third during the catch, so SAFE and CAUGHT are on screen together |
| Not slop | PASS: every beat builds to the 100th |
| Matches script | PASS |
| Narrative and pace | PASS |
| Gut check | PASS once the two fixes are in |

Note (not a fail): in the real match the catch was at first slip; the game shows point. The overlay never claims where.

## Verdict: FAIL
1. Readability: widen the dialog to about 70% of the frame width, make the text about 1.4x bigger, and bring the HIGHLIGHTS tag up to at least 60% of the main line's height.
2. Run prompt: find a seed or take where the run panel doesn't come up before CAUGHT, or start the dim and the payoff box as soon as CAUGHT appears, so the panel is on screen for under 0.3 s.
