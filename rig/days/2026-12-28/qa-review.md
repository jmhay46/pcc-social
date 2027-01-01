# QA review: 2026-12-28 "Mum, last ball" (fresh reviewer)

## Step 1: Cold read (contact sheet + caption only, written before reading scripts/criteria)

Caption: "Mum's still waiting at the back door 🏡 #cricket #backyardcricket #aussiesummer #videogames #pixelart"

Beat by beat, as a scroller:
- **0.0-1.0 s**: A pixel mum in a pink top stands in an open back door of a weatherboard house, wheelie bin beside her. Box: "MUM: DINNER'S READY!" Instantly readable: someone's being called in for dinner. Bottom ~40% of the frame is plain flat green/empty under the box: a bit dead.
- **1.0-1.25 s**: Dissolve to a backyard pitch (house, fence, Hills-hoist-ish yard). Orange DRIVE / LOFT game buttons fade in at the bottom. Box: "LAST BALL, MUM!" The joke clicks: kid begging for one more go. I never clearly see the kid; the view is from behind the batting end, the batter is small and in the middle, so "who is talking" is inferred, not seen.
- **1.25-3.0 s**: Ball comes down. I can't tell from the sheet what happened to the "last ball". It just seems to pass; no clear outcome before the line changes.
- **4.0-6.0 s**: "ONE MORE, MUM!" Ball hit: "FOUR!" with a tiny sub-line ("Under the Hills hoist and into the fence") that is far too small to read on a phone. The escalation reads.
- **7.0 s**: "REAL LAST ONE". The escalation rule of three lands.
- **8.0-9.0 s**: Stumps fly: "BOWLED!" with tiny "b Lachy Reid". Payoff is clear: the "real last one" ends in getting out.
- **9.9-11.4 s**: Frame dims, "DINNER WAS AN HOUR AGO" types on. Punchline: time has flown, mum's been waiting. Caption reinforces it.

How I'd feel at the end: a small knowing smile ("that was me as a kid"). Relatable, gentle, clear in one watch. Weak spots from the cold read: (1) the first "last ball" has no visible outcome, so beat 1 of 3 feels like dead air; (2) the kid is never clearly seen, so the speaker of the lines is implied; (3) DRIVE/LOFT buttons sit on screen the whole time (it reads as "a game", fine, but it's UI clutter); (4) the FOUR! and BOWLED! sub-lines are unreadable; (5) the closing 1.5 s is a still frame; (6) the opening's lower half is empty flat green.

Not sure what the red/blue tinted columns on the sheet are: assuming they are QA safe-zone overlays, not in the video.

## Step 2: Compare with intent (scripts.md)

Intent: Mum calls him in, he begs "last ball / one more / real last one" and keeps hitting them (SIX, FOUR), then is bowled; DINNER WAS AN HOUR AGO.

My cold read got the story, the escalation, the bowled payoff and the punchline exactly. One gap: I saw no outcome for the first "last ball". Checked the video at 5-10 fps: the SIX is there ("SIX!" / "Onto the shed roof!", about 3.1-3.8 s, ball flight continuous from the shot). The 1-per-second contact sheet sampled 3.0 s and 4.0 s and missed it. So the mismatch is the sheet, not the video, but it shows the SIX call is short (about 0.7 s) and small, high up the pitch. The FOUR call holds about 0.9 s. The "he keeps hitting them" turn still reads; it would read better with the SIX held a little longer (see fixes).

Other notes on the intent: Mum's "angry face, arm waving" reads as a raised hand and neutral face, fine. The kid is small and seen from behind, so who's saying the lines is implied by the quote marks and "MUM!", and that works.

## Stage 2 QA checklist

| Item | Result | Why |
|---|---|---|
| Hook | PASS | Frame 0: Mum in the doorway, "DINNER'S READY!" complete. Clear tension, readable sound off. |
| First frame (28 Dec) | PASS | Opens on a character cutaway; batting view and buttons only after 1.0 s. |
| Music plays the whole time | PASS | Audio 11.433 s = video 11.433 s; QA found no silence. |
| Music is fresh | PASS | chip-393448 is new (only entry in music-used.csv is today's). 150 bpm meets the tempo rule. Minor key: I can't hear it, so Michael should check it still feels cheeky, not gloomy. |
| Not broken | PASS | No black or frozen frames or debug text. The painted-sky mission bar looks like normal sky. The 1.5 s still at the end has text typing on, and the dimmed bowled frame is the point. Ends cleanly. |
| Text readable on a phone | PASS | 64 px Jersey 15, ink/red on cream, box at about y 1350-1470, clear of the bottom and right shaded zones. Each line is up for 2.3 s or more. The game's own sub-lines ("Onto the shed roof!", "b Lachy Reid") are tiny, but they're the game's text and not needed for the story. |
| Text centred and tidy | **FAIL** | Centred on the blue line, layout report empty. But the line breaks fail "no word left alone on a line / similar lengths": "LAST BALL," / "MUM!" and "ONE MORE," / "MUM!" (10 v 4 characters), and worst, "REAL" / "LAST ONE", which splits the phrase, leaves "REAL" alone and puts the red on "LAST ONE" where the other two put it on "MUM!". |
| No smash cuts | PASS | Each ball runs continuously from the shot to its result call. Blends only fall between deliveries. `cuts` is empty. |
| 13 Dec look | PASS | Full-size footage, one dialog box that steps and types on (partial "ONE MORE,", "REAL / LAST" frames seen), soft blends, nothing covers the batter, stumps or result calls. |
| Ending / call to action | PASS (by the 18 Dec rule) | Ends on the payoff with no card and no web address. That fits the 18 Dec pivot and the Promo rule ("CTA is a fail unless Michael asked"). The older Stage 2 "Ending and call to action" line contradicts that and should be updated. |
| Varied | PASS | The last three were a story moment, a recreated match and a recap, all opening on the batting view. This is a relatable backyard joke with a character opening. |
| Music mood | PASS (needs Michael's ear) | 150 bpm, bright 0.12%. See the minor-key note above. |
| Gameplay honest | PASS | Real swings, SIX and FOUR go where the bat sends them, a real swing-and-miss bowled, the game's own calls. Consecutive balls taken on the script's word (seeded, one innings). |
| No real names | PASS | "Lachy Reid" is the game's own story character. No Michael. |
| Length | PASS | 11.4 s (TikTok 8-12). |
| Caption | PASS | 7 words, 1 emoji, 5 hashtags, #cricket first, #videogames and #pixelart, topical #aussiesummer. It adds to the joke rather than repeating it. |
| Makes sense (cold read) | PASS | The cold read matches the intent apart from the sheet sampling gap explained above. No "so what" or "what am I looking at" moment. |
| Intentional, not slop | PASS | Every beat has one job: call, plea + six, plea + four, plea + out, punchline. No padding. |
| Matches the script | PASS | Same beats in order. Timings drift a little (Mum 0-1.0 s v 1.3 s; outro at 9.9 s v 9.3 s); that's harmless. |
| Narrative and pace | PASS | Something new at least every 1.5 s. The 1.5 s still has text typing on and isn't over 1.5 s. |
| Gut check | PASS (once fixed) | An AU/NZ TikTok viewer would watch 11 s to the punchline and smile; it's a "send to your brother" video. |

## Rules
| Rule | Result |
|---|---|
| Font Jersey 15 | PASS (build.py: every text goes through PX = jersey15.woff2) |
| No promo / CTA | PASS |
| Real dev-build gameplay, only timing automated | PASS (as logged; the mission bar was painted over on Michael's instruction, which is a cosmetic hide, not changed gameplay) |
| No "X or out?" | PASS |
| Spoofed names, no Michael | PASS |
| Fresh rig chiptune | PASS |
| No flashes, zoom pulses, wipes, hard dissolves | PASS |
| No "riders" | PASS |
| Nothing offensive, no betting | PASS |

## Slop check
| Check | Result |
|---|---|
| Words | PASS: no stock hooks or hype. The three pleas are the joke's structure, not a filler list. |
| Claims | PASS: no facts claimed; the joke is plainly a joke. |
| Footage | PASS: the game's own SIX, FOUR and BOWLED tell it. |
| Sameness | PASS: new opening shape, no end card, new caption pattern. |
| Pace | PASS: the end still is 1.5 s with text changing. |
| Cold test | PASS: reads like someone who played backyard cricket made it, not an ad. |

## Verdict: FAIL (one item, quick fix)

**Fail 1: Text centred and tidy (line breaks).** Fix in `rig/days/2026-12-28/build.py` lines 24, 27 and 28: put each plea on one line, all in the same style, and add MUM! to the third so all three match:
```python
V.text(t0, t0 + 83, [("\"LAST BALL, MUM!\"", 64, "red")], CY)
V.text(t1, t2,      [("\"ONE MORE, MUM!\"", 64, "red")], CY)
V.text(t2, V.N,     [("\"REAL LAST ONE, MUM!\"", 64, "red")], CY)
```
(If 20 characters at 64 px won't fit the box width inside the safe area, use 60 px for all three so they match.) The box then steps from Mum's two-line box down to one line for the kid, which also separates the two voices nicely. Make sure the box is still centred and that `layout.json` stays empty.

**Recommended in the same re-render (not a fail on its own):** hold the SIX call about 0.3 s longer before the blend to ball 2 (blend at about 4.1 s, not 3.8 s), so the first payoff of the "he keeps hitting them" turn lands as clearly as the FOUR. Keep the total within 12 s; trimming the bowled hold by 0.3 s covers it. Also make a contact sheet frame at about 3.4 s so the next reviewer sees the SIX.

**For Michael:** listen to the minor-key track and check it still feels cheeky.
**For the criteria file:** the Stage 2 "Ending and call to action" bullet contradicts the 18 Dec Promo rule and the pivot; it should say "no CTA unless Michael asked".

## Round 2 (re-render: one-line pleas at 60 px, SIX held longer, major-key chip-393449 at 155 bpm)

Checked the new contact sheet, full-resolution crops of the box, 5-10 fps strips of the SIX, ball 3 and the ending, the silence detector, music-used.csv, the layout report and build.py.

| Item | Result | Why |
|---|---|---|
| **Round 1 fail: text tidy** | **FIXED** | Each plea is now one line: "LAST BALL, MUM!", "ONE MORE, MUM!", "REAL LAST ONE, MUM!", all red at 60 px (build.py lines 24, 27, 28). No word on its own line, the pattern is consistent, and red is always the kid's voice. The box keeps one width (minw 560) and stays centred on the blue line. "REAL LAST ONE, MUM!" fits with about 25 px of padding each side: tight but clean. Layout report: no problems, no cuts. |
| Readable | PASS | 60 px Jersey 15 red on cream reads clearly at full size. Each line is up for 2.5 s or more. The box sits at about y 1370, clear of the shaded zones. The 60 px pleas against the 64 px Mum and punchline lines aren't noticeable. |
| SIX beat | PASS (improved) | "SIX!" / "Onto the shed roof!" now holds about 0.9 s (about 3.2-4.0 s), the blend to ball 2 starts about 4.1 s, and the SIX shows on the contact sheet at 4.0 s. The FOUR still holds about 0.9 s. |
| Music | PASS | chip-393449, 155 bpm, major key: fresh (the only entry in music-used.csv is today's) and the cheeky mood the joke wants. Audio 11.466 s = video 11.467 s; silencedetect (-45 dB, 0.3 s) found no gaps. Bright 0.14%, -14.4 LUFS. |
| Pace / ending | PASS | BOWLED! holds about 1.3 s before the dim, then the punchline types on at about 9.75-10.0 s. Fully still for only about 1.45 s after typing ends; the punchline is the point and needs that read time. |
| No smash cuts, look, hook, first frame | PASS | Unchanged from round 1: Mum's cutaway on frame 0, soft blends between balls only, each ball continuous to its result. |
| Length, caption, rules, slop | PASS | 11.5 s (within 8-12), caption unchanged and valid, Jersey 15 only, no call to action, no real names, slop check clean. |
| Nothing else broke | PASS | No black or frozen frames, no stray text, the painted sky still looks natural, ends cleanly on the punchline. |

**Round 2 verdict: PASS.** Ready for Michael. Note in the post log that the dinner call and the "last ball" lines are staged, and the three balls are real, seeded and consecutive.
Still open, outside this video: the "Ending and call to action" bullet in reviewer-criteria.md contradicts the 18 Dec Promo rule.
