# QA review, 27 Dec 2026: Bavuma's 84 (2026-12-27-bavuma-84.mp4)

Reviewer: fresh QA subagent. Verdict: **FAIL** (one item: the caption). Everything in the video itself passes.

## Cold read (contact sheet + caption only)
- 0-1.75 s: batting view, SA 213/6, "FLASHBACK: 2ND TEST, CENTURION, 26 DEC 2026 / BAVUMA ON 84 / DUG SA OUT OF 55/4". Read: the SA captain's rescue act, he's closing in on a hundred. Mild question: does he get there?
- 1.75-3 s: field view, "NO RUN, Cover drive". He's set, timing it.
- 4-5 s: "BEATEN, Swing and a miss". A flicker of nerves.
- 6-8 s: box steps to "ATKINSON / TO BAVUMA". Something's coming.
- 8-9 s: field view, "CAUGHT! Taken at Point", scoreboard goes to 213/7.
- 10-10.9 s: dimmed frame, "GONE FOR 84 / CAUGHT BY DUCKETT".
- End feeling: "ah, 16 short", a small groan or grin depending on side. The story is clear. But the caption says "ends at gully" and the screen says "Taken at Point": a cricket fan would notice the mismatch, and it makes the post look careless.

## Compared with the intent
It matches the revised edit: three real balls in a row (driven dot, beaten, caught), closing line GONE FOR 84 / CAUGHT BY DUCKETT. The only change from the script that's still wrong is the caption. The tag date was checked at full resolution on the mp4 frame: it reads 26 DEC 2026, which matches the script.

## Stage 2
| Item | Result | Note |
|---|---|---|
| Hook | PASS | Text is on frame 0 and the release is at 0.87 s. "On 84, dug SA out of 55/4" asks a clear question: does he get to 100? |
| Music plays the whole time | PASS | Automated QA found no gaps. |
| Music is fresh | PASS | chip-261280 is new in stats/music-used.csv. It's upbeat (150 bpm, mixolydian), which fits. |
| Not broken | PASS | No frozen, black or debug frames. It ends cleanly on the dimmed frame. |
| Text readable | PASS | Large, dark on cream, inside the safe area (clear of the right strip and the bottom shading), with plenty of time to read. |
| Text centred and tidy | PASS | Centred on the blue line, lines similar lengths, no hanging words. Layout report is empty. |
| No smash cuts | PASS | `cuts` is empty. The three balls run straight on. |
| 13 Dec look | PASS | One box that steps to new text. Hidden in the field view, so the game's own NO RUN / BEATEN / CAUGHT calls read. Full-size footage. |
| Ending / CTA | PASS | No end card, which follows the 18 Dec promo rule for this post. Ends on the payoff. |
| Varied | PASS (note) | SA v ENG and a new caption shape. This is the third real-match "FLASHBACK" format in a row (after Boxing Day 98 and Warne 700). That was accepted at stage 1, but vary the next one. |
| Music upbeat / not piercing | PASS | 150 bpm, bright 0.11%. |
| Gameplay honest | PASS | Scoreboard adds up: 61.3 to 62.0 overs, Bavuma 84 (134 to 136 balls), 213/6 to 213/7, Atkinsun 1/55 to 2/55. Real attempts at every ball. |
| No real names | PASS | In-game names are spoofed (Bavumah, Jansun, Atkinsun, Rabadah). Overlays use real names, as the 12 Dec team rule says. |
| Length | PASS | 10.9 s. |
| Caption format | PASS on format | 5 words, 1 emoji, 5 hashtags. |
| Makes sense | **FAIL** | The caption says gully; the game says "Taken at Point". |
| Intentional, not slop | **FAIL** (same issue) | The slop check says never claim a dismissal the game didn't show, and the caption does. Every beat in the video earns its place. |
| Matches the script | PASS | The changes (third ball; point not gully; closing line) are explained and more honest. |
| Narrative and pace | PASS | Nothing is static for over 1.5 s apart from the final hold, and the hold is the point. |
| Gut check | PASS (narrow) | Cricket fans following the series will watch 11 s to the end and feel the "so close". It's light on tension, but the BEATEN ball helps. |

## Fix
Caption (and YouTube title) must not name a fielding position. Use:
`Bavuma's 84 ends, caught by Duckett 🏏 #cricket #savseng #testcricket #videogames #pixelart`
That's 6 words, true to the real match, and it agrees with the closing overlay. YouTube title: `Bavuma's 84 ends, caught by Duckett 🏏`.
No re-render is needed. With that caption, the video passes.
