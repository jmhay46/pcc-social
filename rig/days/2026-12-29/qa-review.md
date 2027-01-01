## Cold read

Seen only the contact sheet and the caption ("Middled it all week at training 😭 #cricket #clubcricket …"). About 8 s long.

**Beat by beat**

- **0.00–1.00 s.** A split screen with two identical pixel-art batting views, one on top of the other, with the same batter and bowler. A small label bar in the middle reads "▲ TUESDAY NETS / ▼ SATURDAY, BALL ONE". I get the setup straight away because it's a well-known format (nets you vs match you). For the first second the two halves are frame-for-frame the same, so for a moment it looks like a mirrored or duplicated clip rather than two different days.
- **1.25–1.75 s.** The halves split apart. Bottom (Saturday): the batter swings across the line and "BOWLED!" pops up, with tiny text underneath ("Very late swing, missed the blade"). Top (Tuesday): the batter connects and the camera cuts away. That's the punchline already, at 1.75 s, and it lands: the duck is obvious and funny.
- **2.00–4.00 s.** The top half becomes a wide view of the ground with fielders, a "LEG SIDE / OFF SIDE" ring and the ball's path drawn out over point, then "SIX!" with tiny text ("Slash over point, 71 m", plus a commentary line I can't read). The bottom half freezes on BOWLED! with the stumps broken.
- **5.00–8.00 s.** Everything dims. A card builds up: "GOLDEN DUCK." and then "FELT GREAT IN THE NETS." It holds there until the end.

**What it says or claims:** "I bat like a god at training, then get bowled first ball on match day." It's the classic club-cricket complaint, and it's true to life.

**How I'd feel at the end:** I'd smile in recognition. It's a mild laugh, not a big one, because the joke has already landed by about 2 s and the last 3+ s only repeat it in words.

**Confusing or off**
1. **The nets aren't nets.** "Tuesday nets" shows a full ground with fielders, a crowd and a six over point. Any cricketer will notice: you don't hit sixes over point in the nets, and there are no fielders. The joke still works, but the wrong setting is the first thing a club player will point out in the comments.
2. **The order is backwards.** The duck (1.75 s) comes before the nets six (4 s). The setup ("I middled it") should land before the punchline (bowled), or at least at the same moment. As it is, the top half's six looks like an afterthought once the joke is over.
3. **The two halves use different cameras.** After 1.75 s the top changes to an overhead field map while the bottom stays behind the bowler, so the side-by-side comparison stops being side by side.
4. **The opening second looks like a glitch.** Two identical halves give nothing to compare until the bowler releases.
5. **The small text can't be read on a phone:** the "Slash over point, 71 m" line, the commentary line and the "Very late swing…" line. The middle label bar is small too, and it carries the whole premise. It needs to be bigger.
6. **The end card says what the caption already says.** "Felt great in the nets" repeats both the caption and the picture.

**Staged, filler or AI slop?** It doesn't read as AI slop. It's real game footage in a familiar meme format, and the "😭" caption feels human. The staged part is the "nets" with a crowd and fielders. The filler is 5–8 s: a dimmed, static screen while the card spells out the joke. Ending at about 5 s, or on "GOLDEN DUCK." alone, would hit harder. The end card sits centrally and clear of the red zones, though its right edge is close to the button column. BOWLED! and SIX! are in safe space.

**Would I watch to the end?** Yes, because it's only 8 s, though I'd probably start scrolling during the dimmed end card. **Would I send it to a mate?** Maybe, to the one mate on my club WhatsApp who always does this. It's relatable enough to tag someone, but the wrong nets setting and the slow ending make it a "ha" rather than a must-send. If the top half looked like actual nets (net sides, no fielders) and the six and the duck landed at the same moment, it would be much more shareable.

## Round 2

### Stage A: cold read (contact sheet + caption only, written before reading anything else)

Caption: "Unbeatable in the backyard, though 🏡 #cricket #clubcricket #backyardcricket #videogames #pixelart"

**Beat by beat, as an Aussie cricket fan scrolling TikTok:**
- **0.0–1.5 s:** Split screen. Top: a backyard with a paling fence, a shed, a dog, and a batter in a red shirt facing a kid bowler. Bottom: a proper pitch with a club batter in green. The label in the middle says "IN THE BACKYARD ▲ / SATURDAY, BALL ONE ▼", so I get the setup straight away: same bloke, two settings. Nothing moves for about 1.5 s, though. Both batters just stand there, and the only motion is the tiny bowler at the top. The hook is the label, not the action.
- **1.5–3 s:** The top batter swings. "SIX! Onto the shed roof!" Classic. Every Australian has hit, or lost, one onto the shed. Nice local touch. The bottom half is still waiting.
- **~4 s:** The bottom batter is beaten. "BOWLED!" fades in with a line under it ("Very late swing, missed the blade") that's far too small to read on a phone. The stumps going over is down at the bottom of the frame, in or next to the red caption zone, so the actual dismissal is partly hidden behind the TikTok caption.
- **5 s:** The label becomes "GOLDEN DUCK." This is the punchline, and it lands.
- **6–8 s:** The whole frame dims, then the card adds "FELT GREAT IN THE BACKYARD." It's a static, dimmed screen for about 3 s that says what I already got. I start thumbing away here.

**The claim:** Backyard legend, Saturday golden duck. You're a hero at home and nothing on match day. Relatable, self-deprecating club-cricket humour.

**How I'd feel at the end:** A small smile of recognition ("that's me / that's Dave"). I might tag a clubmate. The last 3 s deflate it a bit. The caption's "though" reads like a sarcastic afterthought and works, but it's the third time the joke is told (picture, end card, caption). I couldn't tell which game this is from the video alone, but "#videogames #pixelart" covers it.

**Confusing / staged / filler / slop:**
- The dead first ~1.5 s: no motion in either half before the swing.
- The bottom wicket falls in the lower red zone, and the sub-line under BOWLED! is unreadable.
- The six and the duck don't happen at the same moment. It plays as top, then bottom, which is fine, but the bottom's ball is barely visible.
- 6–8 s: a dimmed static end card restates the joke. That's filler.
- No slop feel. It's real game footage and the backyard details (shed, dog, fence) feel specific rather than generic.

### Stage B: full QA (criteria, learnings, script "Changes after the first cold read", layout report, frames pulled with ffmpeg)

**Cold read v intent.** They match. The script's story is "backyard six, Saturday golden duck, excuse", and that's what I read cold. The order fix (six first, then the duck) and the shared camera both worked, and the "nets look like a match" problem is gone. What I flagged cold that the script didn't plan: about 1 s with almost no motion at the start, the stumps scattering at about y 1700–1800 (in the bottom caption zone, though BOWLED! at about y 1330 is clear), and the end restating the joke.

**Checked against yesterday's post.** 28 Dec "Mum's still waiting at the back door" (`videos/2026-12-28-mum-last-ball-qa.png`, both apps) used the same Road to Glory Backyard level: house, fence, wheelie bins, dog, Lachy bowling. It had the same game call "SIX! Onto the shed roof!", a BOWLED! payoff, and the same ending, a closing line in the box over the dimmed frame. Its caption used the same 🏡 emoji and #backyardcricket. Stage 1 passed this pitch as *club cricket / nets* and said it differed from yesterday's backyard video. Round 2 moved the top half into that same backyard.

| # | Item | Verdict | Note |
|---|---|---|---|
| 1 | Hook | PASS | The box is complete on frame 0 and sets up a clear contrast (▲ backyard / ▼ Saturday, ball one). The six lands at 2.3 s. Frames 0–0.7 s are nearly still apart from a tiny bowler. Acceptable because the label carries it. |
| 2 | First frame | PASS | Opens on the backyard with no DRIVE/LOFT buttons. |
| 3 | Music plays the whole time | PASS | silencedetect (-45 dB, 0.3 s) finds nothing. Audio and video both run 8.00 s. |
| 4 | Music is fresh | PASS | chip-345218 appears once in music-used.csv (today only). |
| 5 | Music (upbeat, not piercing) | PASS | 155 bpm, bright 0.09%. The minor key suits a self-deprecating duck. |
| 6 | Not broken | PASS | No frozen or black frames, and it ends cleanly. The faint dashed box round the stumps in both halves is the game's own see-through-batter feature, not debug text. |
| 7 | Text readable on a phone | PASS | Our box text is large, high contrast and up for 5 s. "FELT GREAT IN / THE BACKYARD." is up complete for about 1.6 s. That's tight but readable twice. The box's right edge (about x 885) is a few px inside the button column. The game's own sub-lines ("Onto the shed roof!", "Very late swing…") are small, but they're the game's text. |
| 8 | Text centred and tidy | PASS | One box, centred on the blue line, no hanging words, lines of similar length. Layout report: no problems. |
| 9 | No smash cuts | PASS | `cuts: []`. Each half runs continuously from release to result. |
| 10 | 13 Dec look | PASS | One dialog box that opens once, steps to new sizes and types on. It sits on the seam and covers no batter, stumps or result call (the dark bar under it is the club ground's stand; the crop starts below the HUD scoreboard per build.py). No wipes or pop-ins. |
| 11 | Ending | PASS | Ends on the punchline beat with a plain closing line over the dimmed frame. No CTA. |
| 12 | **Varied, not samey** | **FAIL** | Same Backyard level, same "SIX! Onto the shed roof!", same bowled payoff, same dimmed closing-line ending and same 🏡 #backyardcricket as yesterday's Mum post on the same two apps. The split-screen format differs, but the setting, beats and caption pattern repeat. Stage 1 rejected pitch 1 for exactly this. |
| 13 | Gameplay honest | PASS | Real swing and six. A real late swing and bowled. "Golden duck" is true (bowled first ball faced). |
| 14 | No real names | PASS | No names on screen or in the caption. |
| 15 | Length | PASS | 8.03 s (TikTok 8–12). |
| 16 | Caption format | PASS | 5 words, 1 emoji, 5 hashtags, cricket first, plus games and pixel tags. |
| 17 | Makes sense (cold read) | PASS | The read matches the intent beat for beat, and the text agrees with the picture. Minor: the stumps scattering sits in TikTok's caption zone, but BOWLED! is above it and carries the beat. |
| 18 | **Intentional, not slop** | **FAIL** | The joke is told three times: picture, closing line "FELT GREAT IN THE BACKYARD." and caption "Unbeatable in the backyard, though". Round 1's item 6 (end card repeats the caption) is not fixed, just reworded. |
| 19 | Matches the script | PASS | SIX! at 2.3, BOWLED! about 4.0, GOLDEN DUCK. at 5.0, excuse at 6.2, 8.0 s, exactly as in "Changes after the first cold read". |
| 20 | Narrative and pace | PASS | One story: setup, turn, payoff. No still-picture notes. The 1.8 s static tail is the allowed closing line. |
| 21 | Gut check | PASS (narrowly) | An Aussie club cricketer would smile and might send it to the clubmate it describes. It's a better joke than round 1. For anyone who saw yesterday's post, though, it plays as a rerun (see 12). |
| 22 | Rules: font, promo, dev build, no "X or out?", no flashes/wipes | PASS | Jersey 15. No CTA. Not an outcome-guess post. No flashes or wipes. |
| 23 | **Slop check: sameness** | **FAIL** | Same as 12: same structure and ending, and the same caption pattern (🏡, #backyardcricket) as the last post. Words, claims and footage are otherwise clean, and it passes the cold test (reads as made by someone who plays). |

**Overall: FAIL** (items 12, 18 and 23). This is round 2 of 2, so if it isn't fixed it goes to Michael marked "did not pass QA".

**Fixes:**
1. **Sameness (12, 23):** don't post it in the next slot after the Mum video. Hold it for the library until at least two different posts have gone out since 28 Dec (the rule Stage 1 applied to pitch 1), then post it unchanged apart from the caption below. To post today instead, the top half has to leave the Road to Glory backyard. That puts it back where round 1 failed (a nets that looks like a match), so holding is the better fix.
2. **Repetition (18):** keep the closing line (it's the payoff) and give the caption a new angle that doesn't say "backyard" again, with a different emoji and tags from yesterday's. For example: `Should've brought the wheelie bin stumps 😭 #cricket #clubcricket #cricketlover #videogames #pixelart` (6 words, 1 emoji, 5 tags). Or cut the closing line, end on GOLDEN DUCK. and keep the caption, but the excuse line is the funnier ending.
3. Optional, not a fail: if the clip is re-cut, start the top half about 0.3 s later in the run-up so the ball arrives in the first second.
