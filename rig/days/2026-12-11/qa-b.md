# QA: 2026-12-11-b-one-job (Script B v2), fresh reviewer

## Step 1: cold read (contact sheet + caption only, written before reading anything else)
- 0-1.5 s: a Test match, AUS v NZ, 347/8, N. Lyall 0(0) on strike; gold "TAILENDER." over cream "ONE JOB: SURVIVE." Clear tension: a No.10 has to hang on.
- 1.5-3.4 s: the camera flips to an overhead field circle; "BALL 1: BLOCK." and the game's "Forward defence" panel, then "NO RUN". A cold viewer reads it as "he blocked it, fine". The circle view is a bit "what is this?" for a moment, but NO RUN makes it clear.
- 4-6 s: the same again: "BALL 2: BLOCK.", NO RUN. "He's doing his job."
- 7-8 s: back behind the bowler, "BALL 3:" with nothing after it. Suspense: something is about to go wrong. Then the stumps are broken, "BOWLED! b Kieran Jamison, very early swing, missed the blade", and 347/9.
- 9-10.3 s: "ONE JOB." and a "PLAY FREE: PIXELCRICKETCLUB.COM" ribbon over the wreckage. Feeling: a small laugh, "every tailender ever", maybe tag a mate. The caption ("Gone third ball") gives the ending away before the video does, but the joke still lands.

## Compared with the intent
The cold read matches Script B v2 beat for beat: setup (survive), two blocks, swing, bowled, "ONE JOB." The story is told and understood.

## Step 2: Stage 2 checklist
| Item | Result | Reason |
|---|---|---|
| Hook | PASS | "TAILENDER. / ONE JOB: SURVIVE." on frame 1: clear tension, sound off. |
| Music plays the whole time | PASS | Automated QA: no silence, -14.6 LUFS. |
| Music is fresh | PASS | game-03 appears once in music-used.csv (this video); dorian at 108 bpm suits a deadpan fail. |
| Not broken | PASS (nit) | No black or frozen frames. Nit: at 1.50 s the game's "Opp mid-off" chatter line briefly overlaps the Forward defence panel header for about one frame during the camera switch (game UI, one frame). |
| Text readable on phone | PASS | Large gold and cream boxes, inside the safe area; each line is up 1.5 s or more. |
| Text centred and tidy | **FAIL** | Centred on the blue line, but the stacked boxes are different widths: the cream "ONE JOB: SURVIVE." box is clearly narrower than the gold "TAILENDER." box (0-1.5 s), and the "PLAY FREE" ribbon is narrower than "ONE JOB." (8.7-10.3 s). The rules say stacked boxes are the same width. |
| No smash cuts | PASS | The layout report has no `cuts`; each ball runs on to NO RUN or BOWLED; wipes only between balls. |
| Varied, not samey | **FAIL** | Transition (pixel) is fine, but the ending is `ribbon`, the same as 2026-12-10-e-pov-jack-clayton, which is one of the last two videos in style-used.csv (e, test3). The ending has to differ from the last two. |
| Ending fits | PASS | A designed, centred ribbon over the last gameplay frame. |
| Gameplay honest | PASS | Real consecutive balls 107.1 to 107.3; 347/8 becomes 347/9; the game's own box explains the miss. |
| No real names | PASS | Spoofed names only (N. Lyall, Kieran Jamison, A. Carrow, J. Hazelwick, "Starkey"); no Michael. |
| Length | PASS | 10.3 s. |
| Caption | PASS | 6 words, 1 emoji, 5 hashtags with #cricket first; the YouTube title matches. Nit: "Gone third ball" spoils the payoff; "Tailender. One job. Just survive 🫠" would keep it open. |
| Makes sense (cold read) | PASS | The cold read matches the intent; the fail looks like a fail without the caption. |
| Intentional, not slop | PASS | Every beat earns its place (setup, block, block, swing, out, punchline). |
| Matches the script | PASS | Timings and text match v2, including the ribbon ending. |
| Narrative and pace | **FAIL** (borderline) | The QA tool flags a still picture at 8.7-10.3 s (1.6 s, over the 1.5 s limit). The payoff hold is partly the point, but under reject-by-default it is over the limit. |
| Gut check | PASS | Short, relatable, a clean laugh; people would watch the whole 10 s. |

## Overall: FAIL (3 items, all cheap fixes, no re-recording needed)
1. **Unequal stacked box widths.** Fix: give "ONE JOB: SURVIVE." the same width as "TAILENDER." (pad the narrower box to match), and the ribbon the same width as "ONE JOB." (or shrink "ONE JOB." to the ribbon's width). Keep both centred.
2. **Ending repeats `ribbon` from 2026-12-10-e.** Fix: re-pick the ending with style.pick excluding ribbon and card (test3 used card), so `stamp` or `none`. `none` fits best: end on BOWLED + "ONE JOB." Video A already uses `stamp`, so `none` also keeps the pair varied. Update style-used.csv.
3. **Still hold 1.6 s at the end.** Fix: trim the end by 0.2 to 0.3 s (to about 10.0-10.1 s, still at least 10 s), or bring "ONE JOB." in 0.3 s later so something new lands inside every 1.5 s.

Optional: change the caption so it doesn't give away the ending (see the caption nit).
