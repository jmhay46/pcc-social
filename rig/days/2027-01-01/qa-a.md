# QA A cold read (written before reading script/criteria)

Beat by beat, as a first-time viewer:
- 0.0-1.75s: A pixel boy in a blue India-style kit stands by a wall calendar, "JANUARY", with the 3 circled, "INDIA v ZIM / SUN 3 JAN". He points at it and does fist pumps. I get it at once: he's excited about an India match on Sunday.
- 1.75-3.9s: A woman in pink walks in from the left. A box "MUM:" types out "IT'S ONLY ZIMBABWE". Read: Mum is unimpressed, it's a small match.
- 4-5s: Cut to cricket gameplay, batting view with a scoreboard (ODI, India v Zimbabwe 148/2) and DRIVE / LOFT buttons; a box says "IN HIS HEAD, SUNDAY:". Read: this is what he's picturing. The scoreboard text is tiny, I wouldn't read it, but the box tells me enough.
- 5-6s: He hits it; the camera follows the ball, RUN / CANCEL buttons.
- 6-8s: An overhead field map with "SIX!" in yellow. The SIX word is small and the shot is a far-away map, so the big moment feels a bit flat; 6s and 7s look almost identical (held still).
- 8-9.8s: Back in the room, both standing there, "HIM: A SIX IS A SIX, MUM." Mild smile: he doesn't care who it's against.

Feeling at the end: small warm smile, relatable ("every match counts"). Clear story. Weak spots: the six itself is the least exciting picture in the video (small far-off map, small "SIX!"); "It's only Zimbabwe" could read as a dig at Zimbabwe for some viewers, though the punchline sides against Mum. No sound judged.

# QA verdict: FAIL (2 fixes, both small)

## Cold read v intent
Intent: fan counting down to India v Zim (setup), Mum says it's only Zimbabwe (turn), he's already seeing a six in his head on Sunday and answers "a six is a six, Mum" (payoff). The cold read matches beat for beat; "IN HIS HEAD, SUNDAY:" makes the imagined match clear, and the ODI India v Zimbabwe scoreboard backs it up rather than confusing. Makes sense: pass.

## Stage 2
- Hook: PASS. Frame 0 is a fan by a calendar with INDIA v ZIM / SUN 3 JAN, the 3 circled: the news in plain words in the first second.
- First frame: PASS. Opens on the character, not the batting view.
- Music the whole time: PASS. QA tool found no silence; -14.5 LUFS.
- Music fresh: PASS. chip-582373 (155 bpm, major) isn't in the 14 before it in music-used.csv; upbeat fits.
- Not broken: PASS. No black or frozen frames, no debug text, ends cleanly.
- Text readable / safe area: **FAIL.** The calendar's "SUN 3 JAN" sits in the right-hand covered area: the "N" of JAN (about x 900-960, y 640-710) is under the shaded strip in every room frame (0-3.9 s and 7.3-9.9 s). It's the date, the one fact the hook relies on. The dialog boxes are fine (centred, single line, up 2+ s).
- Centred and tidy: PASS. Every box is centred on the blue line, one line each, no hanging words; layout report is empty.
- Split screens: n/a.
- No smash cuts: PASS. Bat to SIX runs on continuously (batting > follow cam > field map); layout `cuts` empty.
- 13 Dec look: **FAIL.** The "IN HIS HEAD, SUNDAY:" box stays over the field view from about 5.2 s to 5.9 s (the bottom of the boundary circle, where the rules say no panel), then disappears in one frame at about 5.93 s, a pop-out. In the room it comes back already open at full size during the blend (7.3 s) and retypes. Soft blends between clips are fine.
- Ending: PASS. Ends on the payoff line over the room; no end card, no call to action.
- Varied: PASS. Character scene + real ball + punchline; India, not the same as the last two posts (Smith / sickie, AUS). It shares the "drawn room" opening with B and C today, but different slots and apps.
- Music upbeat, not piercing: PASS. 155 bpm, bright 0.14%.
- Gameplay honest: PASS. Real swing (Timing: Perfect, sweet spot), lofted straight drive 94 m goes straight. Scoreboard adds up: 148/2 at 27.3 > 154/2 at 27.4, 135 > 134 balls left, RR 5.38 > 5.57, Iyar 38(41) > 44(42), Razza 1/31 > 1/37.
- No real names: PASS (note). S. Iyar, V. Kholi, S. Razza (and the game's "Heads up, Razza!") are spoofs, but "Kholi" is a common misspelling of the real name, so this post must never be boosted. No real names in the caption.
- Length: PASS. 9.9 s.
- Caption: PASS. First line stands alone, one facts line, a tag line that echoes the payoff, 5 hashtags with cricket first, one emoji. Facts (1st ODI, Eden Gardens, Sun 3 Jan) must be in the facts log before posting; I didn't see a log.
- Makes sense: PASS (see above).
- Not slop: PASS. Every beat earns its place; lines are specific ("IT'S ONLY ZIMBABWE", "A SIX IS A SIX, MUM."), no stock hooks or hype words.
- Matches the script (with review fixes): PASS. All three review fixes are in. Changes: the scoreboard shows (script said zoom it out) and Mum enters from the left. The scoreboard change is explained and better (it puts India v Zimbabwe ODI on screen for the "Sunday" match, and it's the game's own real scoreboard).
- Narrative and pace: PASS. Something new at least every 1.5 s; the SIX map holds about 1.4 s (5.93-7.3); the end line finishes typing at about 7.9 s and holds 2 s with him cheering.
- Gut check: PASS, just. An Indian fan watches 10 s and smiles at "a six is a six, Mum", and it's sendable to the friend who's counting down. The weakest picture is the six itself (small field map, the game's small "SIX!"), but it's real and short.

## Rules
Font Jersey 15 on every added word: PASS. No promo: PASS. Dev build, only timing automated: PASS (maker). No outcome-guess: PASS. Nothing offensive: PASS (Mum unimpressed, not a dig at Zimbabwe's players).

## Fixes
1. Calendar: move it (or narrow it) left by about 80 px so every letter of "SUN 3 JAN" and "INDIA v ZIM" ends by x 880, clear of the right-hand strip. Check the room frames at the start and the end.
2. Dialog box: close it with the dialog's own step-down (over 4 frames) as the follow cam becomes the field map (about 5.2 s), instead of keeping it over the field and dropping it in one frame at 5.93 s; then open it again with the normal open/step and type-on as the room blends back in at 7.3 s. (If the rig can't close and reopen cleanly, fade it out with the 8-frame blend into the field map and back in with the blend into the room.)

---

# Round 2 (re-render, 9.9 s): PASS

Checked: the new contact sheet, the automated QA (passed, no notes, -14.4 LUFS, bright 0.11), the layout report (no problems, no cuts), and extra frames at 3.4-4.4 s, 4.3-5.0 s (every frame), 4.9-6.3 s and 7.0-8.0 s, plus full frames at 2.6 s and 9.0 s.

Round 1 fixes:
1. Calendar: FIXED. It now runs x 460-880 and every letter of INDIA v ZIM / SUN 3 JAN and the circled 3 clears the right strip in every room frame (0-3.9 s and 7.3-9.9 s).
2. Box: FIXED. "IN HIS HEAD, SUNDAY:" is fully typed by 3.4 s, so it's up about 1.2 s or more before it goes. It leaves on the frame where the game itself swaps DRIVE/LOFT for RUN/CANCEL as the ball is hit (about 4.63 s), so the game's own change hides the exit and it doesn't read as a pop-out. No panel on the follow cam or the field map. HIM: opens during the blend into the room at about 7.3 s and types on. With no close animation in the rig, leaving on the game's camera change is the right call.

Every Stage 2 item again:
- Hook: PASS. Fan + calendar with INDIA v ZIM / SUN 3 JAN on frame 0.
- First frame: PASS. Opens on the character.
- Music the whole time: PASS (QA, no silence).
- Music fresh: PASS. The track changed to chip-606498 (155 bpm, minor). It's used only here in music-used.csv, and it's upbeat.
- Not broken: PASS. No frozen or black frames, no debug text, ends cleanly.
- Readable / safe area: PASS. All the calendar and box text is outside the shaded areas, large and high contrast.
- Centred and tidy: PASS. Boxes centred on the blue line, one line each; layout report empty. Note: with the calendar moved left, the room is weighted to the left and Mum's body is cut by the left edge while she speaks (2-3.9 s; it was already like this in round 1). Her face is fully in frame and it reads fine, so this isn't a fail. Worth a nudge right next time.
- No smash cuts: PASS. Bat to SIX runs on continuously (batting view, follow cam, field map with the ball flying, SIX at about 6.0 s).
- 13 Dec look: PASS (see fix 2). Soft blends, one box style, no frame or wipes.
- Ending: PASS. Ends on HIM: "A SIX IS A SIX, MUM." with him cheering; no end card.
- Varied: PASS.
- Music upbeat, not piercing: PASS. 155 bpm, bright 0.11%.
- Gameplay honest: PASS. Real perfect-timed lofted straight drive, 94 m straight; scoreboard 148/2 at 27.3 becomes 154/2 at 27.4 and adds up.
- No real names: PASS. Spoofs only. Never boost it ("V. Kholi" is close to the real spelling).
- Length: PASS. 9.9 s.
- Caption: PASS. Facts are logged (India v Zimbabwe 1st ODI, Eden Gardens, Kolkata, Sun 3 Jan 2027; Wikipedia, via the maker).
- Makes sense: PASS. The cold read still matches the intent.
- Not slop: PASS.
- Matches the script: PASS. The review fixes are in, and the changes are explained.
- Narrative and pace: PASS. Something new at least every 1.5 s; the SIX holds about 1.3 s before the blend; the end line finishes about 7.9 s and holds 2 s with him cheering.
- Gut check: PASS. An Indian fan smiles at the payoff and can send it to the friend who's counting down.
Rules (font, no promo, dev build, no outcome-guess, nothing offensive): PASS.
