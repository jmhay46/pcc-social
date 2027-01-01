# 28 Dec 2026: stage 1 review (independent reviewer)

Read: `pitches.md`, `reviewer-criteria.md`, `learnings.md`, and WORKFLOW "The per-app plan and two-week test". Nothing else. Facts in the pitches were taken as given except where a claim isn't in the checked facts (noted).

**Pick: Pitch 1, "Five more minutes, Mum" (TikTok first, then Instagram), with the fixes below.**
**Backup: none passes every rule.** Pitch 3 (Sooryavanshi) has the scores but fails format variety (it would be the third recreated real-match moment running) and needs Michael's OK for a real name on screen. Hold it for Michael to decide, don't make it as today's video.

## Scores (1-5)

| # | Criterion | 1 Mum | 2 No. 8 | 3 Sooryavanshi | 4 Atkinson | 5 Split No. 8 |
|---|---|---|---|---|---|---|
| 1 | Stops the scroll | 4 | 4 | 5 | 4 | 3 |
| 2 | Audience appeal | 4 | 4 | 5 | 4 | 3 |
| 3 | Makes them want to play | 4 | 3 | 3 | 3 | 2 |
| 4 | Engagement | 4 | 4 | 3 | 2 | 4 |
| 5 | Timely | 4 | 4 | 5 | 4 | 4 |
| 6 | Shows the game honestly | 5 | 4 | 4 | 4 | 3 |
| 7 | Makeable today | 4 | 3 | 4 | 4 | 4 |
| 9 | One story, told fast | 5 | 3 | 4 | 4 | 2 |
| 8 | Makes sense cold | 4 | 3 | 4 | 4 | 3 |
| | **Total /45** | **38** | **32** | **37** | **33** | **28** |
| | **Verdict** | **PICK** | reject | reject (format rule) | reject | reject |

## 1. "Five more minutes, Mum": PICK (38)
1. Stops: 4. A game character calling across the yard with "DINNER'S READY!" reads sound off on frame 0; would be 5 if the frame-0 box carried tension instead of the "SUMMER HOLIDAYS / BACKYARD CRICKET" label.
2. Appeal: 4. Every backyard-cricket kid in AU/NZ (TikTok's audience) knows it, and the "one more ball" joke travels to gully and street cricket anywhere.
3. Want to play: 4. Road to Glory's backyard and its own Mum and "Neighbours" lines are the star; "what game is this?" is the natural reaction.
4. Engagement: 4. Built-in reason to tag one particular person (a brother or sister), which is our weak number (shares).
5. Timely: 4. Universal TikTok relatable (3+ by rule) and it's summer holidays in AU/NZ right now.
6. Honest: 5. Story ground, real consecutive balls, the game's own characters and calls.
7. Makeable: 4. Six, four, bowled in three consecutive balls needs a seed search, but those are ordinary results; the Mum sprite must be confirmed in `comp.py`/`crowd_chars.py` (I couldn't check).
9. One story: 5. Setup (Mum calls), turn (one more, one more), payoff (bowled, dinner was an hour ago); a new beat every 2.5-3 s with the box stepping each ball.
8. Makes sense: 4. Each line matches the ball it sits on; the only thing a cold viewer needs is that the kid's lines are replies to Mum, which the box wording makes clear.

**A viewer would read this as:** a kid in the backyard who keeps saying "last ball" to Mum, smacks a six and a four, finally gets bowled, and dinner's long gone cold. That's the intent.

**Checks:** country spread = `universal` (no team or match); fine after SA/ENG, AUS/NZ, universal-ish, England. Per-app fit: TikTok relatable/backyard, 12 s (top of the 8-12 window). Format: relatable backyard story, different from the last two (recreated real moments, montage). Opens on a character, not the batting view. Similar family-and-backyard shape to "Sorry about the fence, Nan" (22 Dec), which was Instagram's best, but not within the last 3 posts, so OK.

**Required fixes before scripting:**
- **One text element only.** A speech bubble plus the dialog box on frame 0 is two boxes (fail on sight under the 13 Dec look) unless the bubble is the game's own cutscene bubble drawn by the game. Otherwise put Mum's line in the dialog box: frame 0 `MUM: DINNER'S READY!` and drop "SUMMER HOLIDAYS / BACKYARD CRICKET" (a label, not a hook; generic).
- **Trim to 10-11 s.** Each ball must start at or just before release (cut or ramp the run-up); no ball beat over 3 s; nothing static over 1.5 s.
- **Hide the backyard mission tag** ("MISSION Score 50 runs") in every clip (25 Dec rule).
- **No smash cuts:** each ball runs continuously to the six landing / four / stumps; ramp the six's flight.
- "Bowled" must show the game's own bowled call on the bin (no other dismissal type).
- Caption repeats the closing punchline almost word for word. Either keep it (acceptable) or change the caption so the video's last line lands fresh, e.g. `Mum's still waiting at the back door 🏡` (7 words). Hashtags OK: #cricket first, #videogames, #pixelart, two topical (#backyardcricket #aussiesummer).
- Music: fast chiptune, 150+ bpm, fresh via `music.pick()`.
- No end card / CTA on screen (18 Dec), unless Michael asks.

**Slop check:** caption 7 words, one emoji, 5 hashtags: pass. On-screen lines `LAST BALL, MUM!` / `OK, ONE MORE` / `REAL LAST ONE` are an escalation that is the joke itself, not a stock rule-of-three list: pass. `SUMMER HOLIDAYS / BACKYARD CRICKET`: generic label, fix as above. `DINNER WAS / AN HOUR AGO`: specific, human: pass. No hype words, no stock hooks.

## 2. "Your No. 8 when the top order folds": reject (32; criteria 8 and 9 under 4; total under 33)
1. Stops: 4. Six in the air on frame 0 is the payoff.
2. Appeal: 4. Club-cricket truth any fan knows.
3. Play: 3. Generic Test footage; nothing a new player wouldn't see elsewhere.
4. Engagement: 4. "Send this to your No. 8" is a good tag reason.
5. Timely: 4. Both Boxing Day Tests had a No. 8 top score, unnamed.
6. Honest: 4. Real balls, but the collapse is only a scoreboard number.
7. Makeable: 3. Frame-0 box sits on the field view, which has no empty space (no panel there under the 13 Dec rules).
9. One story: 3. Starts with the payoff, then wanders through boundaries; "AND HE'S A BOWLER" is what everyone already knows about a No. 8, so there's no turn.
8. Makes sense: 3. Nothing on screen shows this batter is No. 8 or that the top order folded; "BATS LIKE AN OPENER" is the wrong comparison for slogging.

**A viewer would read this as:** a pixel batter hitting a six and a couple of fours with some text about the batting order. Not the intended "our tailender saved us" truth.
Slop: `BATS LIKE AN OPENER` is a stretch. Caption fine (6 words). "Both No. 8s top-scored" is only half in the checked facts (Cummins yes; Atkinson as England's top scorer not stated).
Fix if reworked: show the collapse (wickets falling, a padded-up No. 8 walking out) before the hitting, and end on a real payoff.

## 3. "15 years old. 66 off 25.": reject today (37, but breaks format variety)
1. Stops: 5. Six landing plus "15 / 66 OFF 25" is the news in plain words on frame 0.
2. Appeal: 5. India's biggest T20 talking point, Instagram's main audience, YouTube search.
3. Play: 3. Recreation; curiosity more than tap-through.
4. Engagement: 3. "He's 15?!" comments likely, but no prompt.
5. Timely: 5. Yesterday's match, a record-year sweep.
6. Honest: 4. Three real sixes; "SEVEN SIXES" text over three sixes is fair as a stat but must not imply all seven.
7. Makeable: 4. Three sixes in a row via seed search on an Indian ground.
9. One story: 4. Clear, but the payoff drifts from the kid to the team score ("INDIA 259 / 3-0 SWEEP").
8. Makes sense: 4. Cold viewer gets it.

**A viewer would read this as:** a 15-year-old's 66 off 25 in last night's India v Sri Lanka T20, recreated in a pixel game. Matches intent.
**Rule breaks:** (a) format: a recreated real-match moment for the third day running; the last two were both that format and the gap over Pitch 1 (1 point) isn't big. (b) Real player's name on screen needs Michael's OK (criteria: cricketers' names are spoofed); and if it's ever paid or boosted, no real name anywhere, including caption, hashtag and YouTube title.
Slop: caption 6 words, 🔥 fine, hashtags fine. YouTube title is search-shaped and under 100 characters: pass.
If Michael wants it anyway (Instagram + YouTube only, today while it's fresh): end on the kid (`66 OFF 25 / AGED 15`) rather than the team score, and get his OK on the name.

## 4. "128 for 6. Then the No. 8.": reject (33; format and series repeat)
1. Stops 4 (payoff four plus situation on frame 0). 2. Appeal 4 (England and SA fans). 3. Play 3. 4. Engagement 2 (no reason to comment or tag). 5. Timely 4 (day-old). 6. Honest 4. 7. Makeable 4 (scene spec 128/6). 9. Story 4 (collapse, rescue, total). 8. Makes sense 4.
**A viewer would read this as:** England's No. 8 rescuing them from 128 for 6 in the Centurion Test. Matches intent.
Rejected: third recreated moment running; same Test as yesterday's Bavuma post; England was also 26 Dec's focus; field-view box placement issue as in Pitch 2. Caption fine.

## 5. "Who'd you rather bat at No. 8?": reject (28; criteria 1, 8, 9 under 4)
1. Stops 3 (split screen is small and text-heavy on a phone). 2. Appeal 3. 3. Play 2. 4. Engagement 4 (real open debate). 5. Timely 4. 6. Honest 3 ("Cummins-style", "Atkinson-style" shots aren't their real moments). 7. Makeable 4. 9. Story 2 (two half-stories, no payoff). 8. Makes sense 3.
**A viewer would read this as:** two random pixel shots side by side with a question about bowlers batting. Not a story.
Slop: `BOXING DAY'S TOP SCORERS / WERE BOTH BOWLERS` isn't supported by the checked facts for England (Atkinson top score not stated). AUS repeat (not over the 3-of-4 limit, but adds lean).

## Spread and variety summary
- Last 4: SA/ENG, AUS/NZ, universal-ish, England. Pick (universal backyard) adds no country weight; fine.
- Pitches: 1 universal, 2 universal, 3 India, 4 England/SA, 5 AUS+ENG. Not all one country; no send-back.
- Per-app: only 1 and 2 are TikTok pitches, both relatable (allowed). 3-5 correctly avoid TikTok.
- Format: 1 is the only pitch both passing and different from the last two formats.
