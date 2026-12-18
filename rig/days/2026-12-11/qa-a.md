# QA: Video A "Same ball." (2026-12-11-a-same-ball)

Reviewer: fresh QA agent. Overall: **FAIL** (2 items).

## Step 1: cold read (contact sheet + caption only, written before reading the script)
- 0-1.7 s: split screen, two identical deliveries (same scoreboard 0/0, same bowler running in, in sync). Gold "SAME BALL." up top, "EARLY" on the top half, "PERFECT" on the bottom half. Read: "same ball, one swing early, one perfect". The labels already tell me which one goes well.
- 1.75-2 s: top: stumps go, BOWLED!; bottom jumps to an overhead field circle (brief "what's this view?" but the ball line explains it).
- 2-4 s: ball sails to the rope, SIX! with a shot panel ("Timing: Perfect"). Top stays on BOWLED.
- 4-6 s: nothing new on either half: both results just sit there.
- 6-10 s: dimmed, "COULD YOU TIME IT?", icon, PLAY FREE, pixelcricketclub.com.
- Feeling at the end: "neat, timing matters" (mild nod, not a wow). Caption "Two very different endings" matches the picture. Premise understood, but predictable from frame 1, and the last ~6 s add nothing to the story.

## Step 2: compare with script
Story matches the script's intent (same seed, early = bowled, on time = six). Two drifts: the six lands at ~3.9 s, not 5.0 s, so the frame holds still 3.9-5.6 s; and the script expects the viewer to wonder "which one's which?", but the EARLY/PERFECT labels answer that from 0.0 s.

## Stage 2 checklist
| Item | Result | Reason |
|---|---|---|
| Hook | PASS | "SAME BALL." + two synced deliveries is a clear premise in the first second. |
| Music plays the whole time | PASS | Auto QA: no silence, -15 LUFS. |
| Music is fresh | PASS | game-08 last used 8 Dec (rope-or-catch), 15 videos back: just outside the 14 window. Upbeat 152 bpm major fits. |
| Not broken | PASS | No black frames or glitches; BOWLED fade-in at 1.75 s is the game's own animation. |
| Text readable on phone | PASS | SAME BALL./EARLY/PERFECT and the stamp are high contrast and clear of the red zones; SIX! sits just above the caption area. EARLY/PERFECT are on the small side. |
| Text centred and tidy | PASS | All boxes on the centre line; layout report empty. |
| No smash cuts | PASS | cuts []; the bottom view switch is the game's own camera, the flight is continuous. |
| Varied, not samey | PASS | Transition none + stamp differ from the last two (pixel/ribbon, blinds/card); split screen is a new structure. |
| Ending fits | PASS | Stamp, built in stages, centred, readable. |
| Gameplay honest | PASS | Same seed, scoreboard adds up (0/1 after bowled, new batter), shot goes off side as a cover drive. |
| No real names | PASS | Spoofed (T. Heald, M. Labouchard, Brent Bolte, O. Kawara); no Michael. |
| Length | PASS | 10.1 s (at the floor). |
| Caption | PASS | 6 words, 1 emoji, 5 hashtags, #cricket first. |
| Makes sense (cold read) | PASS | The read matches the intent: same ball, different timing, different ending. |
| Intentional, not slop | PASS | Every beat has a reason; the stamp is short and staged. |
| Matches the script | FAIL | SIX lands ~3.9 s, not 5.0 s; this creates the still hold (see next). |
| Narrative and pace | FAIL | The whole frame is still 3.9-5.6 s (1.7 s > 1.5 s): both results sit unchanged, then dim at ~6 s. |
| Gut check | FAIL | Outcome telegraphed by EARLY/PERFECT from frame 1. The last result lands at ~3.9 s, then ~6 s of hold + stamp (60% of the runtime). "Maybe" watch to end. |

## Fixes
1. **Pace / script timing:** re-ramp the bottom half's flight (style.ramp slower through the flight, close to real speed for the last metres to the rope) so SIX! lands at ~5.0 s as scripted. Hold the double result ≤1.0 s, then start the stamp (~6.0 s). Keeps the length ≥10 s without padding. Re-run pcc_rig.qa: no "still picture" note over 1.5 s.
2. **Gut check / tension:** show only "SAME BALL." from 0 to ~1.6 s, then pop "EARLY" and "PERFECT" onto their halves at the swing (~1.6-1.7 s), so "which one's which?" is open until the bat moves, as the script intends. Optionally enlarge EARLY/PERFECT ~20% (keep them centred and the same width).
