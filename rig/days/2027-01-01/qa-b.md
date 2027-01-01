# QA, B "Trial ball" (2027-01-01-b-trial-ball.mp4, 9.2 s, TikTok first then Instagram)

**Verdict: FAIL** (round 1). Five fixes below; most are small edit or re-record changes.

## Cold read (written first, from the contact sheet and TikTok caption only; also saved in qa-b-coldread.md)
- 0-1.25 s: drawn backyard, "FIRST BALL OF 2027" on the fence. Nan (purple), boy in red with bat at wooden stumps, kid in green arms up. Nearly static. Reads as New Year's Day backyard cricket. Why is the green kid celebrating already? Unclear.
- 1.25-3 s: blend to the game, behind the batter, bowler tiny at the top. The ball is hard to follow in stills.
- 3-5 s: "BOWLED! b Lachy Reid", stumps scattered. Clear: red kid out first ball, bowler is Lachy.
- 5-7 s: back to the drawing. Nan frowns, green kid points at red kid, box "TRIAL BALL." with no name. I guessed the batter said it, but only because of the caption.
- 7-9.2 s: "LACHY: NO TRIAL BALLS IN 2027!" Green kid still pointing. Punchline.
- Feeling at the end: a small smile of recognition (Aus/NZ backyard), no laugh. Nobody really reacts, and the batter smiles the whole way through.

## Cold read v intent
The intent: bowled first ball, calls trial ball, the bowler refuses it. The story came through, so the shape works. The gaps:
- Who says "TRIAL BALL." is a guess, and Lachy points during that line, so you could read it as his line.
- The payoff has no performance: no jump or fury, Nan doesn't react, the batter doesn't react.
- At the BOWLED moment a translucent dashed box covers the batter's legs and the stumps. That's the game's hit-box guide (`store.settings.guide`, core.js ~l.17998). A cold viewer gets "what's that box?", and it hides the stumps breaking.
Result: partial match, so **Makes sense fails**.

## Stage 2 checklist
| Item | Result | Note |
|---|---|---|
| Hook | PASS (weak) | "FIRST BALL OF 2027" plus three characters readable on frame 0. Clear set-up, but no tension: nobody is batting or bowling. |
| First frame | PASS | Opens on the drawn backyard, not the batting view. |
| Music whole time | PASS | No silence over 0.3 s (silencedetect -45 dB), no cut-off; LUFS -14.4. |
| Music fresh | PASS | chip-953483, 155 bpm major, new in music-used.csv, fits a light gag. |
| Not broken | PASS | No black/frozen frames or loading screens; ends cleanly. The hit-box guide is game UI, not debug, but see Makes sense. |
| Text readable | **FAIL** | Our boxes are fine (about 38 px caps, high contrast, centre y about 1400). But the game's BOWLED! / "b Lachy Reid" call sits far right, partly in TikTok's button strip (3.00 s and 4.00 s on the sheet). The turn's key text is under the buttons. |
| Text centred and tidy | PASS | Both boxes centred on the blue line, the same width, no hanging words; layout.json has no problems. |
| Split screens | n/a | |
| No smash cuts | PASS | Ball runs continuously to BOWLED; layout cuts [] . |
| 13 Dec look | PASS | One dialog box that steps and types on, soft blends, full-bleed footage, no frame or end card. |
| Ending | PASS (format) | Ends on the last line, no card or CTA. |
| Varied, not samey | **FAIL (unverified)** | style-used.csv's last two rows are both backyard relatable (28 Dec mum-last-ball, 29 Dec backyard-v-saturday). The file looks stale (30 Dec posts missing). If those were the last two TikTok posts, a third backyard relatable breaks the rule. |
| Music upbeat | PASS | 155 bpm, bright 0.15%. |
| Gameplay honest | PASS | Real swing and miss, the game's own BOWLED, no scoreboard shown, mission bar hidden. |
| No real names | PASS | "Lachy Reid" is the game's fictional bowler; no Michael, no cricketers. |
| Length | PASS | 9.2 s (TikTok 8-12). |
| Caption | PASS | TikTok: one line, one emoji, 5 hashtags, cricket first, #newyear topical. The Instagram caption is in scripts.md and fits the format. |
| Makes sense (cold read) | **FAIL** | Unlabelled "TRIAL BALL." while Lachy points; the hit-box guide box over the stumps at the result. |
| Intentional, not slop | PASS | Every line specific; no stock hooks or hype. The "Every backyard has someone who..." opener is accepted at script stage. |
| Matches script | **FAIL** | The scene change (uncle/girl/bin to red boy/Lachy/wooden stumps) is explained and better, accepted. But script must-fix 3 (finger goes up while "TRIAL BALL." types on) wasn't done, and the 6.4-9 s beat lost "jumps, pointing, furious" and "Nan shakes her head": Lachy just points and Nan goes back to neutral. |
| Narrative and pace | **FAIL** | 0-1.25 s nearly still (only the green kid's arms). 7.5-9.2 s is a still picture after the text finishes typing. The gameplay crop is about 4x, soft and blocky: the batter fills the frame, the bottom 40% is empty pitch, the bowler is a speck at the top edge, and the ball is hard to follow. |
| Gut check | **FAIL** | They'd probably watch to the end (it's short), but "maybe" smile, not laugh: no reaction from anyone sells the joke. |
| Rules (font, promo, dev build, music, no flashes/wipes, riders, offence) | PASS | Jersey 15 boxes; no promo; real dev gameplay; soft blends only. |
| Slop check | PASS | Clean words, no invented facts, the game's own result call carries the turn. |

## Fixes (in order)
1. **Label and act the batter's line.** Make the box `HIM:` / `"TRIAL BALL."` (or the batter's own name if the game has one). The red boy raises one finger, straight-faced, while it types on, and his grin from 0-4 s drops. Lachy stops pointing during this line and only reacts on his own.
2. **Re-record the ball with the hit-box guide off** (Settings, the guide toggle / `store.settings.guide = false`; a real player setting, so it stays honest). The stumps breaking should be clearly visible.
3. **Reframe the gameplay:** zoom out to about 2x and centre on the stumps, so the bowler's run-up, the ball and the BOWLED! / "b Lachy Reid" call all sit inside the safe area (clear of the right-hand button strip). No visible softening.
4. **Sell the payoff:** on "NO TRIAL BALLS IN 2027!" Lachy jumps or stomps with arms out, Nan shakes her head with hands on hips, and that motion continues until the end (no still tail). If the line has finished typing by about 8 s, trim the end to about 8.8 s.
5. **Make the opening move:** from frame 0 Lachy holds the ball in a ready-to-bowl stance (not arms up) and the batter taps his bat. That gives tension in the first second and removes the still 1.25 s. Also update `stats/style-used.csv` with the 30 Dec and 1 Jan posts and confirm that the last two TikTok posts weren't both backyard relatable. If they were, hold B for another day.

---

# Round 2 (re-render, 9.0 s, chip-958269): **PASS**

Checked: the new contact sheet, 15 extracted frames (0 to 8.9 s), a full-res crop of the BOWLED frame, `pcc_rig.qa` (passed, no fails, no notes, LUFS -14.4, bright 0.11%), layout.json (no problems, no cuts), silencedetect (no silence over 0.3 s), music-used.csv.

## Round-1 fixes
1. Speaker: FIXED. The box reads `HIM:` / `"TRIAL BALL."` and the boy points while it's up. Lachy stands still with his arms down, so the line can only be the batter's.
2. Hit-box guide: FIXED. No dashed box; the stumps visibly scatter (3.0 to 4.4 s). Same seeded ball, the game's own BOWLED.
3. Framing: FIXED. Full-size footage. Bowler, ball and batter are all visible, and "BOWLED! / b Lachy Reid" is centred, clear of the right-hand button strip, and up about 1.4 s. DRIVE/LOFT show mid-video only (allowed). The game's batter sprite is a little soft, but that's the game's own render, not our scaling.
4. Payoff: FIXED. From 6.8 s to the end, Lachy hops between pointing and hands on hips, and Nan alternates hands on hips and the head shake. No still tail. The line finishes typing by about 7.2 s, so it's up about 1.8 s (readable twice).
5. Opening: FIXED. The batter switches between two bat stances and Lachy stands ready. There's small but real movement in the first 1.25 s. Variety confirmed: the last two TikTok posts were Let's Play ep 4 and "Choose your Smith" (30 Dec), not backyard.

## Stage 2 checklist (round 2)
| Item | Result |
|---|---|
| Hook | PASS: "FIRST BALL OF 2027", the batter at the stumps and the bowler ready, all readable on frame 0. |
| First frame | PASS: the drawn backyard. |
| Music whole time | PASS: no gap, no cut-off. |
| Music fresh | PASS: chip-958269, 155 bpm, new. (Housekeeping: drop B's two earlier rows, chip-834950 and chip-953483, from music-used.csv if they weren't published.) |
| Not broken | PASS: no black or frozen frames, no debug; clean soft blends; ends cleanly. |
| Text readable | PASS: our boxes and the game's call are both in the safe area and up long enough. |
| Text centred and tidy | PASS: both boxes centred, the same width, no hanging words; layout clean. |
| Split screens | n/a |
| No smash cuts | PASS: continuous from run-up to BOWLED. |
| 13 Dec look | PASS: one stepping dialog box, soft blends, full-size footage, no frame. |
| Ending | PASS: ends on Lachy's line with the characters moving; no card or CTA. |
| Varied | PASS: confirmed above. |
| Music upbeat | PASS. |
| Gameplay honest | PASS: real swing and miss, the game's own BOWLED, the guide off via a real player setting. |
| No real names | PASS. |
| Length | PASS: 9.0 s. |
| Caption | PASS (TikTok one line, one emoji, 5 tags, cricket first; Instagram per scripts.md). |
| Makes sense (cold read) | PASS: set-up (first ball of 2027), turn (bowled by Lachy), batter calls trial ball, Lachy refuses. Every beat reads without the caption. |
| Intentional, not slop | PASS. |
| Matches script | PASS: the scene change is explained and matches the game. Pointing replaces the raised finger and does the same job. |
| Narrative and pace | PASS: something new at least every 1.5 s; the payoff is last. |
| Gut check | PASS: a short, instantly recognisable backyard bit for Aus/NZ, a recognition laugh, ends on the comeback. It's a gentle gag, not a big laugh, so set expectations on reach. |
| Rules and slop check | PASS. |

---

# Michael's change ("can't get out first ball"), 2027-01-01-b-first-ball.mp4, 9.0 s: **PASS**

Same footage and timing as the round-2 pass; only the text and captions changed. I re-checked the items the change touches on the new contact sheet and full-res crops of the fence and both boxes. Layout.json: no problems, no cuts.

**Cold read (sheet plus TikTok caption):**
- 0-1.25 s: a backyard with "CAN'T GET OUT / FIRST BALL" on the fence: the house rule, with the batter at the stumps.
- 1.5-4.4 s: the real ball, BOWLED by Lachy Reid, first ball.
- 5-6.5 s: HIM: "FIRST BALL. NOT OUT." He invokes the rule, pointing.
- 7-9 s: LACHY: "WHO MADE THAT RULE?!" Lachy hopping, Nan shaking her head.

A viewer reads "backyard rule, kid gets bowled, hides behind the rule, bowler outraged". That matches the intent. It's a more recognisable trope than trial ball for Aus/NZ, and the payoff reads without the caption.

| Item | Result |
|---|---|
| Makes sense | PASS: the setup (rule) leads to the turn (bowled), then he invokes it, then the outrage. The game's own BOWLED call against "NOT OUT" is the joke, and the text agrees with the picture. Minor: "FIRST BALL. NOT OUT." echoes the fence line. That's the callback, so acceptable. |
| Slop check | PASS: dialogue in a backyard voice; no stock hooks or hype. "WHO MADE THAT RULE?!" is a character's outburst, not a rhetorical hook. No facts to check. |
| Readable text | PASS: the fence lines are big, white on brown, two lines of similar length, clear of the right-hand strip. Both boxes are about 38 px caps, high contrast, in the safe area, each up about 1.5 s or more. |
| Centred and tidy | PASS: the fence text and both boxes are centred on the blue line; the boxes are the same width; no hanging words; the apostrophe renders in Jersey 15. |
| Caption, TikTok | PASS: two short lines, one emoji, 5 hashtags, cricket first. It repeats the on-screen rule, which is fine for search. |
| Caption, Instagram | PASS: a first line that stands alone, a joke line true to the video ("Bowled first ball and still batting."), a tag line, 5 hashtags with cricket first, one emoji. |
| Music (changed to chip-911462) | PASS: logged once (new, 155 bpm major); no silence over 0.3 s. |
