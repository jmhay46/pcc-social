# QA round 2: Video A "Same ball." (2026-12-11-a-same-ball)

Reviewer: fresh QA agent. Overall: **FAIL** (1 item: text tidy / overlaps). Both round-1 fails are fixed.

## Step 1: cold read (contact sheet + caption only, written before reading anything else)
- 0-1.5 s: split screen, two identical deliveries in sync (same scoreboard 0/0, same bowler). Gold "SAME BALL." up top. Read: "same ball twice, what's going to differ?" Genuinely open: no labels yet.
- 1.6-2 s: at the swing, cream "EARLY" pops on the top half and "PERFECT" on the bottom half. Top: stumps go, BOWLED!, game box "early swing, missed the blade". Bottom: the game switches to its overhead field view with "Lofted cover drive / Timing: Perfect". Read: "ah, it's timing".
- 2-4.4 s: top holds on BOWLED; bottom: thin ball line arcs to the rope. 4.4-5.3 s: SIX! 94 m. Read: "same ball, out vs six. Nice."
- 5.3-10.3 s: dimmed, "COULD YOU TIME IT?", ball icon, PLAY FREE, pixelcricketclub.com, built in stages. A direct challenge.
- Feeling at the end: small "ha, timing is everything", a dare to try. Caption "Two very different endings" matches. The dimmed EARLY/PERFECT labels poke out half-hidden behind the stamp boxes, which looks messy.

## Step 2: checklist
| Item | Result | Reason |
|---|---|---|
| Hook | PASS | "SAME BALL." over two synced deliveries; clear question in the first second. |
| Music plays the whole time | PASS | Auto QA: no silence, -15 LUFS. |
| Music is fresh | PASS | game-08 last on 8 Dec rope-or-catch, 15 rows back (14 videos between): just outside the window. 152 bpm major fits. |
| Not broken | PASS | No black/frozen frames; view switch and BOWLED fade are the game's own. |
| Text readable on phone | PASS | Labels and stamp large, high contrast, clear of red zones; SIX! is the game's own and sits above the caption band. |
| Text centred and tidy | **FAIL** | (a) 6-10 s: the dimmed "EARLY" box is half covered by "COULD YOU TIME IT?" and "PERFECT" by PLAY FREE / the URL: half-hidden boxes peek out from behind the stamp. (b) 0-1.7 s: "SAME BALL." overlaps the bottom edge of the scoreboard panel. (c) ~1.6 s: "SAME BALL." and "EARLY" stack touching with different widths. Layout report is empty but these are visible on the frames. |
| No smash cuts | PASS | cuts []; flight runs continuously to SIX!. |
| Varied, not samey | PASS | none/stamp vs last two (blinds/card, pixel/none); split screen is a new format. |
| Ending fits | PASS | Stamp, centred, staged, readable (apart from the overlap above). |
| Gameplay honest | PASS | Same seed, same scoreboard to the swing; 0/1 and new batter after BOWLED; off-side cover drive goes off side. |
| No real names | PASS | T. Heald, M. Labouchard, B. Bolte, O. Kawara; no Michael. |
| Length | PASS | 10.3 s. |
| Caption | PASS | 6 words, 1 emoji, 5 hashtags, #cricket first. YouTube title correct. |
| Makes sense (cold read) | PASS | Read matches the intent: same ball, timing decides bowled vs six. |
| Intentional, not slop | PASS | Every beat has a job; the stamp ends on a dare that ties to the story ("COULD YOU TIME IT?"). Stamp is ~half the runtime: borderline, but each piece lands ~1.2 s apart. |
| Matches the script | PASS | v3 beats line up: labels at swing (~1.6 s), SIX ~4.4 s (script 4.3), stamp 5.3 s with stages at the scripted times. |
| Narrative and pace | PASS | "Still picture 2.3-4.3 s" is the ball's flight to the rope: the bottom half moves continuously (line grows visibly every second) and the flight is the beat; top BOWLED hold is the contrast, i.e. the point. Not a true still. |
| Gut check | PASS (marginal) | Short, loopable, satisfying contrast every cricket gamer gets; ends on a dare. Would watch to the end. |

## Round-1 fails
1. Matches script / pace (SIX at 3.9 s, 1.7 s full-frame still): **fixed**. SIX ~4.4 s, double result held ~0.9 s, stamp at 5.3 s.
2. Gut check (EARLY/PERFECT from frame 1): **fixed**. Labels pop at the swing (~1.6 s); "which is which?" stays open until then.

## Fix needed (overlay only, no re-record)
1. At 5.3 s, when the dim starts, remove the EARLY and PERFECT labels (fade them with the dim), so no half-covered box sits behind the stamp.
2. Move "SAME BALL." down so it clears the scoreboard panel (gap of ~10 px at 1080 wide), and either hide it as EARLY pops (~1.6 s) or give the two stacked boxes the same width.
Then re-run pcc_rig.qa and check the 1.6 s and 6-10 s frames.
