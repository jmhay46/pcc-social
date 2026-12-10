# QA round 2: 2026-12-11-b-one-job (Script B v2), fresh reviewer

## Step 1: cold read (contact sheet + caption only, written first)
- 0-1.25 s: Test AUS v NZ, 347/8 after 107 overs, N. Lyall 0(0) on strike, bowler coming in. Gold "TAILENDER." over cream "ONE JOB: SURVIVE." Clear premise and mild tension: the No.10 just has to hang on.
- 1.5-3 s: game flips to the overhead field; "BALL 1: BLOCK.", the game's Forward defence panel, then "NO RUN". Reads as "fine, he blocked it".
- 4-6 s: ball 2, same: "BALL 2: BLOCK.", NO RUN. "He's doing his job."
- 7-8 s: back behind the bowler, "BALL 3:" with nothing after it. Suspense: he's about to do something stupid. Stumps broken, "BOWLED! b Kieran Jamison, very early swing, missed the blade".
- 9-10.2 s: "ONE JOB." under the BOWLED banner; scoreboard ticks to 347/9 and J. Hazelwick walks in. Feeling: a small laugh, "every tailender ever", tag-a-mate. The caption ("Just survive") sets it up without spoiling it.

Matches the Script B v2 intent beat for beat.

## Step 2: Stage 2 checklist
| Item | Result | Reason |
|---|---|---|
| Hook | PASS | "TAILENDER. / ONE JOB: SURVIVE." from frame 1, readable sound off. |
| Music plays the whole time | PASS | Automated: no silence, -14.6 LUFS. |
| Music is fresh | PASS | game-03 not in the previous 14 rows of music-used.csv; dorian 108 bpm suits a deadpan fail. |
| Not broken | PASS (nit) | No black/frozen frames, ends cleanly. Nit kept from round 1: at 1.50 s the game's "Opp mid-off" chatter overlaps the Forward defence header for ~1 frame during the camera switch (game UI). |
| Text readable on phone | PASS | Large gold/cream boxes, inside the safe area (right edges just clear of the shaded button column), each up 1.5 s+. |
| Text centred and tidy | PASS | All boxes symmetrical on the blue line; "TAILENDER." and "ONE JOB: SURVIVE." now the same width; no hanging words; "ONE JOB." sits below the BOWLED banner, not over it or the stumps. Layout report empty. |
| No smash cuts | PASS | Layout report `cuts: []`; each ball runs on to NO RUN / BOWLED; wipes only between balls. |
| Varied, not samey | PASS | pixel / none; last two videos are 11 Dec A (none/stamp) and test3 (blinds/card). Structure (count-up of balls to a fail) differs from A's split screen. |
| Ending fits | PASS | `none`: ends on the payoff, BOWLED + "ONE JOB." plus the next batter walking in. |
| Gameplay honest | PASS | Consecutive balls 107.1-107.3; 347/8 to 347/9; game's own box explains the miss; he really swings. |
| No real names | PASS | N. Lyall, K. Jamison, A. Carrow, J. Hazelwick, "Starkey"; no Michael. |
| Length | PASS | 10.2 s. |
| Caption | PASS | "Tailender. One job. Just survive" = 5 words, 1 emoji, 5 hashtags, #cricket first, topical #tailender; no spoiler. YouTube title matches. |
| Makes sense (cold read) | PASS | Cold read = intent; the fail is obvious without the caption. |
| Intentional, not slop | PASS | Setup, block, block, swing, out, punchline: each beat earns its place. |
| Matches the script | PASS | Matches v2 with the documented ending change (ribbon to none) after round 1. |
| Narrative and pace | PASS | One story, payoff at the end, no still-picture notes; scoreboard/batter change keeps the final second moving. |
| Gut check | PASS | Short, relatable, a clean laugh; most would watch all 10 s. |
| Rules | PASS | Not an outcome-guess post (the fail is the joke, no question asked); no flashes/zooms; game music. |

## Round-1 fails
1. Unequal stacked box widths: **fixed** (equal widths; ribbon gone).
2. Ending repeated `ribbon`: **fixed** (`none`, logged in style-used.csv).
3. Still hold 1.6 s at end: **fixed** (10.2 s, no still-picture notes; last frames change as Hazelwick comes in).
Caption nit: **fixed** ("Just survive" replaces "Gone third ball").

## Overall: PASS
Remaining nit only (not a fail): the 1-frame game chatter overlap at 1.50 s.
