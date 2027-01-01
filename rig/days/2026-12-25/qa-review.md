# QA review (stage 2), 25 Dec: "It was a trial ball"

**Verdict: FAIL (round 1). One problem, pace in the last 4 seconds; everything else passes.** The story, the joke and the look are right. But 6.3 to 10.3 s is two dead holds of about 1.8 to 2.0 s each, and the video ends on 1.8 s of a completely frozen frame. The script review's pace fix wasn't applied as written.

## Cold read (contact sheet and caption only, before the notes)
- 0 to 1.6 s: a backyard, the box says CHRISTMAS DAY BACKYARD / COUSIN'S ON STRIKE. "OK, family cricket." The bowler is tiny at the far end, so it feels slow.
- 1.6 to 3.6 s: he lofts it, the game says SIX! ("Onto the shed roof!", too small to read on a phone). "Big hit."
- 3.8 to 5.8 s: NEXT BALL, run-up, the bat lifts and the ball goes under it into the stumps: BOWLED! b Lachy Reid. "Ha, gone."
- 6.0 s: "THAT WAS A TRIAL BALL", then STILL BATTING AT PAVLOVA over the dimmed frame. "Classic cousin." A small laugh, and you'd send it to the cousin.
- That matches the intent, and the separate cold reader got the same thing. What we both noticed: the hook is gentle, and the small game text and mission bar are game UI (honest, but tiny).

## Checklist
| Item | Result | One line |
|---|---|---|
| Hook | PASS (weak) | The premise is on frame 0, the ball is released at 0.87 s and the hit comes at 1.6 s. Tension is faint (fix 3 is optional). |
| Music plays the whole time | PASS | silencedetect (-45 dB, 0.3 s) found no gaps. |
| Music is fresh | PASS | chip-62677 is new, picked by music.pick(), not in the last 14 entries in music-used.csv. |
| Not broken | PASS | No black frames, glitches or debug text. The end freeze is a pace problem (see below). |
| Text readable on a phone | PASS | Box text is in Jersey 15, cream on ink, inside the safe area. Each line is up 1.5 s or more. The game's own subtitles are small, but the story doesn't depend on them. |
| Centred and tidy | PASS | Every box sits on the centre line. No word is left alone on a line ("THAT WAS / A TRIAL BALL", "STILL BATTING / AT PAVLOVA"). The layout report has no entries. |
| No smash cuts | PASS | Both deliveries run on to their results. There's one blend between balls, and `cuts` is empty. |
| 13 Dec look | PASS | Full-size footage. One dialog box opens once and steps sizes; it stays up through the wicket, clear of the BOWLED call and the stumps. 8-frame blend. |
| Ending / no promo (18 Dec rule) | PASS | It ends on the payoff line, with no end card and no web address, as the 18 Dec rule says. |
| Varied | PASS | The last two posts were the v1.1 launch and the IND v SL sim. This is a backyard relatable joke, a different format. |
| Music fits | PASS | 155 bpm major chiptune, bright 0.14%, upbeat and festive. |
| Gameplay honest | PASS | Ball 1 is a real lofted swing; 6/50 on the mission bar adds up. Ball 2: at 5.3 to 5.6 s the bat lifts (a real swing) and the ball goes under it into the stumps. They're real consecutive balls. |
| No real names | PASS | Lachy Reid is fictional. |
| Length | PASS | 10.3 s. |
| Caption | PASS | 6 words, 1 emoji, 5 tags with #cricket first and #christmas as the topical tag. The YouTube title matches. |
| Makes sense (cold read) | PASS | The cold read matches the intent. The shed roof instead of the pool is fine, because the box no longer names where it went. |
| Intentional, not slop | PASS | Every line is specific ("trial ball" and pavlova are real backyard lines) and nothing is repeated. |
| Matches the script | **FAIL** | The beats match, and the shed-roof change is explained. But the reviewed pace fix (trial ball 7.0 to 8.5, pavlova 8.5 to 10.5) wasn't followed. The trial-ball line is fully typed by 6.3 s and then sits over a static frame until 8.2 s. |
| Narrative and pace | **FAIL** | Frame-difference check at 10 fps: 6.3 to 8.1 s is near-static (under 0.1% of pixels change) for about 1.8 s. 8.5 to 10.3 s is a total freeze (0 pixels change) for 1.8 s, with the text already typed by 8.5. Both are over the 1.5 s limit, and the joke's landing is where pace matters most. (0 to 1.6 s is OK: the bowler is moving and the ball is released at 0.87 s. The SIX hold at 2.7 to 3.6 s is about 1 s, also OK.) |
| Gut check | PASS once fixed | A fan would laugh and tag the cousin, but a dead 2 s freeze at the end invites a swipe before the share. |

## Exact fixes (re-edit only, no re-record)
1. **Trial-ball beat:** let BOWLED! sit alone for about 0.3 s first. Start typing "THAT WAS A TRIAL BALL" at 6.3 s (typed by about 6.6 s), and step the box to STILL BATTING AT PAVLOVA at 7.8 s, so that line is up about 1.2 s after typing.
2. **Ending:** start the dim at 7.8 s and spread it over about 20 frames (to about 8.5 s), so the picture keeps changing while the line types on. Hold no more than 1.5 s after that and end at about 10.0 s. That keeps it inside the 10 s minimum. Better still, if the raw take keeps running after the wicket (the game's lives message the script mentions, or the reset to the next ball), run that real footage under the dimmed closing line instead of a freeze. The game giving him another go is the honest version of "still batting".
3. **Optional, recommended since it's being re-edited anyway:** opening box CHRISTMAS DAY BACKYARD / COUSIN'S ON STRIKE (HE NEVER WALKS), as the script review suggested. It makes the tension plain on frame 0. Keep the lines similar in length (for example, a third line, HE NEVER WALKS).

After the fix, re-run qa.py. It passes if no "still picture" note is over 1.5 s, the length is at least 10.0 s and the layout is still OK.

---

# Round 2 (re-edit, 10.2 s, chip-411408)

**Verdict: FAIL (round 2 of 2). The pace is fixed, but the punchline is now too short to read.** "THAT WAS A TRIAL BALL" is fully typed from about 7.2 s and steps away at about 7.7 s. That's about 0.5 s of the complete line: the joke the video exists for, gone before a viewer can read it once, let alone twice. Everything else passes.

## Checks
| Item | Result | One line |
|---|---|---|
| Pace (frame diffs at 10 fps) | PASS | 6.0 to 7.0 s, the delivery and BOWLED: moving. 7.1 to 7.6 s: near-static for 0.5 s. 7.7 to 8.6 s: the box step and the dim. 8.7 to 10.2 s: frozen for 1.5 s, right at the limit. 4.3 to 6.0 s: the bowler is moving all the way (130 to 430 px change per frame), the same as the opening, so it's OK. The 2.7 to 3.6 s SIX hold is about 1 s. |
| Text readable (on screen long enough to read twice) | **FAIL** | The trial-ball line is complete for about 0.5 s (frames 7.2 to 7.6). It needs at least 1.5 s. |
| Music | PASS | No silence (-45 dB, 0.3 s). chip-411408 is new and logged once, 155 bpm, bright 0.11%. Minor key, but quick and bouncy, so it still fits. |
| Layout, centring, look, cuts | PASS | Layout report clean, no cuts. The boxes are centred, the 3-line opening box has similar line lengths, one box stays up, no word is left alone on a line. |
| Hook | PASS | HE NEVER WALKS on frame 0 makes the tension plain. |
| Everything else from round 1 | PASS | No change. |

## Slop check, new lines
- HE NEVER WALKS: OK. Specific, it sets up the payoff and agrees with the caption.
- EYEING THE SHED AGAIN: OK. It sets up the hubris before the turn and is up long enough (4.3 to 6.9 s). It leans on the game's tiny "Onto the shed roof!", but the shed is visible top right, so it holds up.
- **Nit:** "COUSIN'S ON STRIKE." has a full stop and no other line does. Drop it.

## Exact fix
1. Keep "THAT WAS A TRIAL BALL" fully typed for at least 1.5 s. It's typed by about 7.2 s, so step to STILL BATTING AT PAVLOVA at about 8.7 s (the box holds about 54 frames after the result instead of 34). The BOWLED frame is static from 7.2 to 8.7 s, which is exactly 1.5 s, so it stays inside the limit.
2. Then the 30-frame dim and pavlova line as now, with no more than 1.5 s of hold after the dim ends, finishing at about 10.9 s.
3. Remove the full stop after STRIKE.

These are the only changes. Round 2 was the last QA round, so per the criteria the video now goes to Michael marked "did not pass QA", unless the coordinator makes this timing fix and confirms it with a frame check before handing it over.
