# QA: A "NZ lead 1-0" (Instagram, 12.2 s)

Reviewer: fresh QA agent, 2 Jan 2027. Verdict at the bottom: **FAIL** (round 1).

## Step 1: cold read (contact sheet + caption only, written before reading the script)

- **0-2.9 s:** a backyard with a tin shed and a brick path. An Aussie dad and a small kid, both in green and gold, both frowning. Dad holds something small and brown (can't tell it's an album). Box: "NZ LEAD THE SERIES 1-0. / SCG TEST, MONDAY." Read: Australia are behind against New Zealand and there's a Test on Monday; these two are worried. Clear news, but the picture barely changes for almost 3 s (dad shifts a little, the text is already complete). A non-Aussie gets "NZ winning" and not much more.
- **3-4.5 s:** KID: "WHEN DID NZ LAST WIN A SERIES HERE?" Read: so NZ winning here is rare. Fine.
- **4.5-6 s:** a big open page reading "1985-86" with a faded photo fades in next to dad at chest height, standing in mid-air against the shed; DAD: "ASK YOUR MUM." Read: the answer is 1985-86, a long time ago, and dad won't say it. But "ask your mum" is ambiguous: dodging? mum's older? mum's a Kiwi? The "1985-86" reads big and clear on a phone, but the thing it's on reads as a pop-up graphic card, not an album he threw. The right half of the card sits under the TikTok right rail.
- **6-9 s:** cut to the game: Test, Australia v New Zealand, 31/2 then 31/3, a batter bowled, stumps flying, "BOWLED! Early swing, missed the blade". DAD: "NOT MONDAY. PLEASE." Read: dad imagining/dreading a collapse on Monday. That works. Then BOWLED! just sits there for about 2 s.
- **9-12.2 s:** back in the yard, card still floating. KID: "SO WE MIGHT LOSE?" Dad puts both hands on top of his head and holds. End.
- **How they'd feel at the end:** a mild smile from an Aussie fan at "ask your mum"; the last beat restates the worry rather than paying it off ("so what?"). A fan from elsewhere: "ok, Australia might lose". Not a laugh, not tension. Faces never change expression, which flattens every beat.

## Step 2: compared with the script

The script's story (dad shoves the album away, it falls open on 1985-86 on the path, he fears Monday, he covers his eyes) mostly survives, but three beats changed in the edit and all three made it weaker:
1. The album doesn't get shoved or fall open on the path: a large page fades in (about 0.4 s dissolve) at chest height, floating beside dad, partly under the right rail. It reads as an overlay card, not a prop, which is a pop-in by the 13 Dec rules.
2. Dad doesn't cover his eyes: he puts his hands on his head once (about 10.6 s) and holds; there's no move at 9.5 and 11 as scripted. The kid never looks at the album.
3. The opening beat holds 2.9 s (the script said 2.5) with no new text or action.

The cold read matched the intent on the news and on the Monday fear, but not on the turn: "ha, he knows" came out as "huh, what does mum have to do with it?".

## Stage 2 checklist

| Item | Result | Note |
|---|---|---|
| Hook | pass (weak) | News in plain words on frame 0. |
| First frame | pass | Opens on the backyard and characters. |
| Music the whole time | pass | No silence over 0.3 s (silencedetect -45 dB found none). |
| Music fresh / fits | pass | chip-16736, 150 bpm, first use in music-used.csv; bright 0.19%. |
| Not broken | pass | No black or frozen frames (freezedetect found none), ends cleanly. |
| Text readable on phone | pass | All boxes large and high contrast; "1985-86" reads clearly at phone size. |
| Text centred and tidy | **fail** | The dialog box is centred, but the album page carrying "1985-86" sits off to the right and its right half is under the TikTok right rail (red on the sheet). Layout report itself is empty. |
| Ball matches story | pass | A bowled dismissal, as the text implies. |
| No smash cuts | pass | Delivery runs on to BOWLED; `cuts` is empty. |
| 13 Dec look | **fail** | Album page pops in with a dissolve instead of being a prop action. One dialog box that steps and types on: fine. The box on the game screen sits in empty pitch space clear of batter, stumps, scoreboard and result call: fine. |
| Ending | pass (form) | Ends on the last beat, no end card. |
| Varied | pass | Fresh format against the last two (prediction sims, select screen). |
| Gameplay honest | pass | Batter plays (early swing), scoreboard goes 31/2 to 31/3, new batter C. Grean 0(0) comes in. |
| No real names | pass | Smyth, Henree, Claytun, Grean are spoofed; none in the caption. |
| Length | pass | 12.2 s. |
| Caption | pass | First line stands alone, checked fact line, one "tag the mate", 5 hashtags, one emoji. Fact checked by maker (NZ's last series win in Australia 1985-86). |
| Makes sense (cold read) | **fail** | "ASK YOUR MUM." doesn't read as a dodge to a cold viewer (mum could be older, or a Kiwi). The floating card doesn't read as dad's album. |
| Intentional, not slop | **fail** | The last beat only restates the worry; the floating card has no reason to be there as a card. |
| Matches the script | **fail** | Album fall and eye-cover changed, and neither change is better (see above). |
| Narrative and pace | **fail** | 0-2.9 s: nothing new after frame 0 (only idle sway). About 7.0-8.9 s: BOWLED! held still for about 1.9 s after the text finished typing at about 6.4 s. About 10.8-12.2 s: a 1.4 s hold on the hands-on-head pose (borderline). |
| Gut check | **fail** | Probably wouldn't make a viewer laugh. The payoff is flat. |
| Slop check | pass on words | No stock hooks or hype words. "Tag the mate who won't talk about 1985" is fine and fits. |

## Verdict: FAIL

Fixes, in order:
1. **Album beat (13 Dec look, centring, matches script):** make it the prop from dad's hands. He shoves it, and it lands open **on the brick path**, smaller, centred or left of centre, fully inside the safe area (clear of the right rail), with no dissolve or fade-in. "1985-86" stays as big as it is now. Keep it on the path for the last beat, and have the kid turn to look at it.
2. **Dad's line (makes sense):** replace "ASK YOUR MUM." with a line that can only mean a dodge, and ties to the caption. Suggested: `DAD: "WE DON'T TALK ABOUT IT."` The album on the path then gives the answer. If the maker keeps "ask your mum", they need to say why it's better; as it stands it's ambiguous.
3. **Payoff (matches script, gut check):** dad covers his eyes as scripted, with moves at about 9.5 and 11 s (for example hand over eyes, then both hands over his face). Give dad a changed expression if the rig has one. End 0.5 s after the last move.
4. **Pace:**
   - Start the kid's question at 1.5 s, so the opening hold is at most 1.5 s.
   - Cut back to the yard at about 7.8 s, so BOWLED! holds at most about 1 s after the stumps go.
   - Trim the end hold to 0.5 s or less.
   - That takes the video to about 10.5 to 11 s, which is fine.
5. Re-run automated QA and the contact sheet, then send it back for round 2.

Round 1 of 2.

---

# Round 2 (re-render, 9.2 s, music chip-793624)

Checked: the new contact sheet, all frames at 5 fps, the album throw and the ending frame by frame, silencedetect (no gaps) and freezedetect (none). The layout report and automated QA are both clean.

## Fixed since round 1
- **Pace:** the news holds 0-1.5 s. The kid's line types on at 1.5-2.3 s. Dad throws the album at about 3.5 s. The ball runs from about 5.0 s, BOWLED! holds about 1.0 s, and we're back in the yard at about 7.2 s. Nothing is static for over about 1.2 s.
- **Dad's line:** "NEXT QUESTION." is a plain dodge. A cold viewer gets "he knows and won't say it", and the album then gives the answer. Passes makes sense for the turn.
- **The album:** it's now a real throw. The small closed album leaves dad's hand, arcs about 0.3 s to the right, and lands as a smaller open page reading "1985-86". It sits inside the safe area, clear of the right rail, and doesn't cover anything. "1985-86" is about 28 px tall on a 1080-wide frame, about the size of the dialog text, and it's on screen about 3 s in total: readable on a phone.
- **Music:** chip-793624, 150 bpm, first use. The Dorian mode suits the worried mood. No silence, bright 0.21%.
- **Game clip:** the hit-box guide is off. The delivery runs continuously to BOWLED, the scoreboard goes 31/2 to 31/3, and the names are made up.
- **Caption and length:** unchanged and fine. 9.2 s.

## Still failing
1. **The ending doesn't match the change note or the script (matches the script, payoff, gut check).** Dad never covers his eyes:
   - about 7.6-8.6 s: both hands on top of his head;
   - from about 8.7 s to the last frame (9.17 s): **one arm raised beside his head, hand above head height, eyes open** (see `f_9.1.png`).

   Nothing crosses his face at any point. On the final frame the pose reads as a raised hand ("me, sir" or a wave) at least as much as despair. So the story's last beat, the one the gut check rests on, lands on an ambiguous pose. The change note says "hand over his eyes at 0 s and 1.5 s". The frames show no such pose, so the rig's pose may not be what the maker thinks it is.
   **Fix:** draw or pick a pose where dad's hand is flat across his eyes, at eye level, covering them. Hold it as the final 0.5 s (from about 8.7 s). The both-hands-on-head pose before it is fine.
2. **Minor (would not fail it alone):** the album snaps from a tiny closed book to a large open page between two frames (about 3.83 s to 3.87 s), about five times the size, standing upright rather than lying on the path. It reads as a cartoon landing, so I'm letting it go. Smoother: land it closed, then flip it open over 3 or 4 frames, or throw it already open at its final size.

## Verdict, round 2: FAIL
This was the last round. Per the criteria, it goes to Michael marked **"did not pass QA"**, for this reason: the final pose isn't a hand over the eyes, and it reads as a raised hand. Everything else in Stage 2 now passes. The one-pose fix above would turn it into a pass. If the maker re-renders with a real eyes-covered final pose, I'd expect it to pass on a quick look at the last second only.

**Extra check (past the two-round limit, report it to Michael that way): PASS.** The last 2.2 s now work:
- Dad's forearm is flat across his eyes from about 7.1 to 7.7 s.
- Both hands are on his head from about 7.7 to 8.5 s.
- His hand is back across his eyes from about 8.6 s to the last frame, which reads as a clear facepalm (`r3/last.png`).

The first 7 s match round 2. Length 9.17 s, automated QA and layout report clean, no silence.

**One change that wasn't in the note:** the music is now chip-145389 (155 bpm, Dorian, first use, bright 0.15%) instead of chip-793624. It still passes every music item. But music-used.csv now logs three tracks against this one video (lines 133-135), which blocks the two unused tracks for 14 videos. Drop lines 133 and 134 unless that's intended.
