# QA round 3: Video A "Same ball." (2026-12-11-a-same-ball)

Reviewer: fresh QA agent. Overall: **FAIL** (1 item: text centred and tidy, unequal stacked boxes in the stamp). All three round-2 fails are fixed.

## Step 1: cold read (contact sheet + caption only, written before reading anything else)
- 0-1.5 s: split screen, two identical deliveries in sync (same 0/0 scoreboard, same bowler, same batter). Gold "SAME BALL." sits on the top half, clear of the scoreboard. Read: "same ball twice, what happens differently?"
- 1.75-2 s: at the swing, "EARLY" pops on top and "PERFECT" on the bottom (SAME BALL. has gone). Top: stumps go, BOWLED!, "early swing, missed the blade", the next batter comes in at 0/1. Bottom: the game switches to its overhead field view, "Lofted cover drive, Timing: Perfect". Read: "ah, it's about timing."
- 2-5 s: top holds on BOWLED; bottom: the ball's line arcs out to the rope and SIX! lands around 5 s. Read: "same ball, out vs six."
- 6-10.2 s: the frame dims, then "COULD YOU TIME IT?", ball icon, PLAY FREE and PIXELCRICKETCLUB.COM build in. Read: a dare to try it.
- How they'd feel at the end: small "ha, timing is everything" plus "could I do that?". The caption ("Two very different endings") matches. The end is clean now: no half-hidden labels. The one thing that looks off is that the yellow PLAY FREE button is narrower than the white URL strip right under it.

## Step 2: checklist
| Item | Result | Reason |
|---|---|---|
| Hook | PASS | "SAME BALL." over two synced deliveries asks a clear question in the first second. |
| Music plays the whole time | PASS | Auto QA: no silence, -15 LUFS. |
| Music is fresh | PASS | Unchanged from round 2 (game-08, outside the 14-video window). |
| Not broken | PASS | No black or frozen frames. The view switch and the BOWLED fade-in are the game's own. Ends cleanly. |
| Text readable on phone | PASS | Overlays are large, high contrast and clear of the red zones. The game's own SIX! sits just above the caption band, and its small reason box under SIX! touches the band edge. That is game text, and the payoff word is readable. |
| Text centred and tidy | **FAIL** | Everything is centred on the blue line (measured: question box, icon, PLAY FREE and URL are all centred at about x=107.5 of 216). But in the stamp (7.6-10.3 s), PLAY FREE (about 95/216 wide, ~475 px at 1080) sits stacked about 30 px above the URL strip (about 111/216, ~555 px), so the stacked boxes are different widths. This is the same rule that failed B's "PLAY FREE ribbon narrower than ONE JOB." (qa-b.md). Minor: on the 0.00 s pop-in frame "SAME BALL." is slightly smaller and left of centre; it is centred from 0.25 s on, so this is only noted. |
| No smash cuts | PASS | Layout report `cuts: []`. Both halves run on to their results. |
| Varied, not samey | PASS | none/stamp, split screen. This differs from the last two videos. |
| Ending fits | PASS (with the width fix) | The stamp is designed, staged, centred and readable over the dimmed split. |
| Gameplay honest | PASS | Same seed and same scoreboard up to the swing. 0/1 and the new batter after BOWLED. The cover drive goes off side. |
| No real names | PASS | T. Heald, M. Labouchard, B. Bolte, O. Kawara. |
| Length | PASS | 10.3 s. |
| Caption | PASS | 6 words, 1 emoji, 5 hashtags, #cricket first. Title = words + emoji. |
| Makes sense (cold read) | PASS | The cold read matches the intent: same ball, and timing decides bowled or six. |
| Intentional, not slop | PASS | Each beat has a job, and the stamp question ties back to the story. |
| Matches the script | PASS | v3 beats: labels at the swing (~1.6-1.75 s), SIX ~4.4-5 s, stamp from 5.3 s with staged pieces at 6.4/7.6/8.8 s. |
| Narrative and pace | PASS | The "still picture 2.3-4.3 s" note is the ball's flight: the line visibly grows across the 2, 3 and 4 s frames, and the frozen BOWLED on top is the contrast, which is the point. |
| Gut check | PASS (marginal) | A clear, loopable contrast that ends on a dare. |

## Round-2 fails
1. Half-covered EARLY/PERFECT labels behind the stamp (6-10 s): **fixed**. The labels are gone from 6.00 s.
2. "SAME BALL." clipping the scoreboard: **fixed**. There is a clear gap below the scoreboard panel (0-1.5 s).
3. Mismatched stacked SAME BALL./EARLY boxes at ~1.6 s: **fixed**. SAME BALL. is gone by 1.75 s, and EARLY shows alone.

## Fix needed (overlay only, no re-record)
1. Make PLAY FREE and the PIXELCRICKETCLUB.COM strip the same width (pad the PLAY FREE button to the URL strip's width, or narrow the URL strip to match), keeping both centred. Optionally anchor the "SAME BALL." pop-in scale at the box centre so frame 0 is centred too. Then re-run pcc_rig.qa and check the 8-10 s frames.

Note: this is round 3, so under the rules the video goes to Michael marked "did not pass QA" unless the caller applies the one-line fix and does a quick check.
