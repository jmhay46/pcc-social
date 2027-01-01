# Script review, 29 Dec: "Tuesday nets v Saturday"

**Verdict: REJECT** (two fixes, both small; the idea itself is strong)

## Checks

| Check | Result | Note |
|---|---|---|
| Narrative | Pass (with fix 2) | One sentence works: six at Tuesday nets, bowled by the same ball on Saturday. Setup (two days), turn (same ball in both), payoff (six up top, bowled below). One joke, beats follow each other. |
| Slow | **REJECT** | The six lands with its SIX call at about 5 s (3 s + about 2 s of sped-up flight). Then 6 to 7.5 s is "both halves hold" plus a box step that `edit.dialog` does in 4 frames, so nothing new happens from about 5 s to 7.5 s: about 2.5 s dead, over the 1.5 s limit. |
| Weak hook | Pass | Frame 0: same bowler in both halves in his last strides, box complete with TUESDAY NETS ▲ / SATURDAY, BALL ONE ▼. The premise is readable at once and the release comes inside 1 s. |
| Not cohesive | **REJECT** | The closing line SAME BALL. / DIFFERENT DAY. restates what the split screen has already shown (text explaining the picture) instead of adding a payoff. |
| Can't be made honestly | Pass | One real delivery, same seed, only the swing timing differs. An early-swing bowled is unlikely, not impossible, so the seed search covers it. The "nets" label is staged framing and has to be logged as staged. |
| 28 Dec opening rule | Pass, if the crop holds | Each half is cropped above the DRIVE/LOFT buttons and below the scoreboard, so frame 0 has no buttons. QA has to confirm that no part of a button shows in either half. |
| TikTok 8 to 12 s | Pass | 9.5 s as written. Keep it at 8 s or more after the trim in fix 1. |
| Slop: TUESDAY NETS ▲ / SATURDAY, BALL ONE ▼ | Pass | Plain, specific, sounds like a club cricketer. |
| Slop: SAME BALL. / DIFFERENT DAY. | **REJECT** | A stock "Same X. Different Y." pattern (a riff on "same sh*t, different day") written as two short punchy fragments: template wording that could sit on any comparison video. |
| Slop: caption "Middled it all week at training 😭 #cricket #clubcricket #cricketlover #videogames #pixelart" | Pass | 6 words, one emoji, 5 hashtags with #cricket first, plus a video-games tag and a pixel tag. Sounds like a real club player. |

## Fixes

1. **Slow, 5 to 7.5 s:** cut the "both halves hold" beat. Bring the closing line in straight after the SIX call: dim and the box steps at about 5.5 s, the line types on, and it holds to about 8 to 8.5 s. That keeps the total at 8 s or more for TikTok and leaves no gap over 1.5 s.
2. **Closing line:** replace SAME BALL. / DIFFERENT DAY. with a line the picture can't say by itself, ideally the excuse every club batter gives walking off, for example **"FELT GREAT IN THE NETS."** That makes the closing line the payoff instead of a summary. It also ties to the caption and gives viewers a reason to tag their own net legend.

## Risks for QA (not rejects now)
- **Box on the seam:** half of a 150 px box sits at the top of the bottom half, which is where that half's bowler runs in. Measure it on real frames. If it covers the bowler or the stumps, shrink the box or move the seam, keeping the box centred.
- **"Nets" over match footage:** fielders, the crowd and the game's own SIX call in the top half all say "match". Keep the crop tight on the batter, stumps and bowler so the nets label reads as a joke and not as a mistake.
- **Split-screen format:** check `stats/style-used.csv` so that this isn't the same format or hook shape as either of the last two posts.
- **Log as staged:** the "Tuesday nets" label (the footage is a match delivery).

---

## Round 2

**Verdict: PASS**

| Check | Result | Note |
|---|---|---|
| Narrative | Pass | The closing line is now the payoff: the excuse he gives walking off. The one-sentence story ends on it. |
| Slow | Pass | Release, swing, contact or bowled, the SIX call at about 5 s, then the dim and closing line at 5.5 s. No gap is over 1.5 s before the end. The last line types on by about 5.8 s and holds to 8.5 s. That hold is the punchline being read, so it is allowed. |
| Weak hook | Pass | Unchanged from round 1. |
| Not cohesive | Pass | FELT GREAT / IN THE NETS. adds something the picture can't show and fits the nets label and the caption. There is one joke. |
| Can't be made honestly | Pass | Unchanged. Log the nets label as staged. |
| 28 Dec opening rule | Pass | No buttons are in either crop. QA must confirm this. |
| TikTok 8 to 12 s | Pass | About 8.5 s. |
| Slop: on-screen lines and caption | Pass | The lines are a club cricketer's real cliché, not a template. The two lines are a similar length and break sensibly. The caption is unchanged and passes. |

Nits (not rejects):
- The 3–6 row overlaps the 5.5–8.5 row in the table. Record to "SIX call at about 5 s, dim at 5.5 s".
- If the frames show the end hold reading long, trim it to 8.0 s, but no shorter.
- The round 1 QA risks still apply: the box on the seam over the bottom bowler, a tight crop so "nets" doesn't read as a mistake, a format check against `style-used.csv`, and logging the label as staged.
