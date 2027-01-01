# 2 Jan 2027: script review (Stage 1b)

Fresh reviewer. I read only `scripts.md`, `reviewer-criteria.md` and `learnings.md`. The reading times follow Michael's 1 Jan rule: a card with several lines stays up about 3 s and its last line at least 1.5 s; a spoken line gets about 1 s.

| Script | Verdict | Main problems |
|---|---|---|
| A. NZ lead 1-0 | **REJECT** | the hook card is up for only 1 s; the album beat is static for 2 s; the dad answers and then says he won't talk about it; the Monday ball has no speaker |
| B. His bat | **REJECT** | real ball 2 is in daylight between the dusk and night scenes; the night payoff is static for 3 s; the opening lines are up for 1 s; the speaker label "HIM" |
| C. 264 at Eden | **REJECT** | 3 s of run-up before the shot; "ROHIT v SRI LANKA" is filler; the game's scoreboard shows guessed figures under a HIGHLIGHTS tag; no YouTube caption |

All three are close. Each is fixable in the script without a new idea. The story lines hold up: A is "the Aussie dad can't face Monday", B is "the kid with the bat won't give it up till dark", C is "before his 300th at Eden, remember 264 and the drop".

---

## A. "NZ lead 1-0": REJECT

**Narrative:** OK in outline. Setup: the news. Turn: the 1985-86 album and the fear. Payoff: dad covers his eyes (the last beat).
**Hook:** the news in plain words on frame 0, on characters rather than the batting view. It passes on content, but fails on reading time (problem 1).

Problems and fixes:
1. **Unreadable hook (0-1 s).** "NZ LEAD 1-0. / SCG, MONDAY." is a two-line news card up for 1 s. It can't be read twice. It also doesn't say what NZ lead. **Fix:** "NZ LEAD THE SERIES 1-0. / SCG TEST, MONDAY." held from 0 to 2.5 s, with the dad shifting on his feet from frame 0 and the kid tugging his sleeve at about 1.3 s, so something new still happens inside 1.5 s.
2. **Not cohesive (1-5 s, then 8.5-10.5 s).** The dad answers "1985-86" straight away, then says "WE DON'T TALK ABOUT IT." The second line contradicts the first. It is also a stock meme line (the Encanto song), which fails the slop check. **Fix:** reorder so the album says what the dad won't:
   - KID: "WHEN DID NZ LAST WIN A SERIES HERE?" (2 lines, 2.5 s)
   - DAD: "ASK YOUR MUM." He shoves the album into the shed. (1.5 s)
   - The album slips and falls open on "1985-86". (1.5 s, no text or "1985-86." only)
   - The Monday ball.
   - KID: "SO WE MIGHT LOSE?" Dad covers his eyes.
3. **Slow (3-5 s).** A close-up of the album with the dad "worried" is a still picture for 2 s. **Fix:** this goes away with the reorder in problem 2 (the album falling open is the action). Otherwise cut it to 1.5 s, or have the page turn at the 1 s mark.
4. **Unclear voice on the Monday ball (5-8.5 s).** Every other line has a speaker. "MONDAY? PLEASE NO." has none. Without one, a cold viewer may read staged footage of Smyth being bowled at an SCG-style ground as a real highlight. **Fix:** give it to the dad, e.g. DAD: "NOT MONDAY. PLEASE." Keep the run-up sped up and the ball continuous to the stumps, as scripted.
5. **Fact log.** The Source column covers the drawing only. "NZ lead 1-0" and "SCG, Monday" need a logged source before recording. The 1985-86 claim is right: NZ won 2-1 in Australia, and Australia haven't lost a home series to them since.

**Caption:** it follows the Instagram format (a first line that works alone, the facts, a tag-a-mate line, one emoji, 5 hashtags with cricket first). After fix 2, change the tag line to "Tag the mate who says 'ask your mum'", or keep "won't talk about 1985". Either works, because the album still tells the story.

New timeline after the fixes: about 14 s, which is fine for Instagram.

---

## B. "His bat": REJECT

**Narrative:** the strongest of the three. Setup: "one more ball". Turn: still batting at dusk. Payoff: night, the mate asleep, "LAST ONE." (the last beat). It's relatable backyard cricket, which is right for TikTok.
**Hook:** the tension is clear on frame 0, on a drawn yard rather than the batting view.

Problems and fixes:
1. **Not cohesive: the time of day jumps back (5.5-8 s).** Only the drawn scenes are tinted, so real ball 2 plays in full daylight between the dusk scene and the night scene. A viewer sees the day go dusk, then day, then night. **Fix:** play both real balls before dusk. The drawn scenes then carry the passing time:
   - 0-1.5: day. LACHY: "MY BAT YET?" / HIM: "ONE MORE BALL."
   - 1.5-4: ball 1, a four.
   - 4-5: a short day cut-in. LACHY: "NOW?" / "ONE MORE."
   - 5-7.5: ball 2, a four.
   - 7.5-9: dusk. LACHY, hands on hips: "NOW??" / "ONE MORE."
   - 9-11: night. "LAST ONE."
2. **Slow payoff (8-11 s).** The night scene is one line held for 3 s with nothing moving. **Fix:** keep "LAST ONE." up at least 1.5 s and add one drawn action at about the 1.2 s mark: a pixel "Zz" rising from Lachy, or the kid tapping his bat at the crease. Then end. Total 11 to 11.5 s.
3. **Reading time (0-1 s).** Two speakers' lines in one second is too fast. Michael's rule is about 1 s per spoken line. **Fix:** hold the opening box to 1.5 s (as in the timeline above). Also confirm the box really stays on screen on the batting view until the ball is hit. If it's hidden from the first ball frame, it needs a full 2 s on the drawn yard.
4. **Run-up.** The script doesn't say the two real balls are sped up. **Fix:** ramp both run-ups (`style.ramp`). Each ball runs continuously from release to the fence and the game's "Clattered the wheelie bins" call.
5. **Speaker label "HIM".** It reads wrong as a label. **Fix:** use "KID:". If you name him, don't use "TRAVIS": on an Aussie backyard video, viewers would read it as Travis Head.
6. **Hide the Backyard mission tag** in both clips (Michael, 25 Dec).

**Captions:** the TikTok caption is short, with one emoji and cricket first, but it has no video-game tag. **Fix:** `#cricket #backyardcricket #aussiesummer #videogames #pixelart`. The Instagram caption's format is OK. Two fixes: swap `#summerholidays` (India, which is most of Instagram, isn't on summer holidays in January) for `#videogames`, and cut "Then one more." so it isn't padding: "Every backyard had one. 'One more ball.'"

---

## C. "264 at Eden": REJECT

**Narrative:** OK. Setup: the 300th ODI at Eden tomorrow. Turn: the six and the 264. Payoff: "DROPPED ON 4." then "THANKS, THISARA." (the last beat).
**Hook:** the news in plain words on frame 0, opening on a bowler already running in. Passes.

Problems and fixes:
1. **Slow (0-3 s).** The bowler runs in for 3 s and the shot only comes at 3 s. Nothing new happens for over 1.5 s. It also breaks "ball released inside 2 s" (learnings, 23 Dec). **Fix:** ramp the run-up so the ball is released by about 1.0 s and hit by about 1.5 s. Keep the play continuous to the six landing at about 3.5 s. The two-line headline can stay up 0 to 3 s for reading.
2. **Filler label (3-5 s).** "ROHIT v SRI LANKA" just labels the picture and adds nothing. The tag already says it's v Sri Lanka at Eden. It also leaves the link between tomorrow and 2014 unsaid on screen. **Fix:** replace it with "AT EDEN IN 2014:". That leads straight into the 264 card and joins "tomorrow" to the highlight.
3. **Staged scoreboard shown as highlights.** The game will show "India 361/4, Rohit 231 (160)" and "Kulasekara 0/68", and the script says these figures are guesses. Under a HIGHLIGHTS tag, a fan takes them as real, and Indian fans know this innings. **Fix:** take the real score at that ball from the ESPNcricinfo ball-by-ball commentary (it gives the team score, the batter's score and the bowler's figures for every ball), stage exactly that, and log it. If the figures can't be found, pick a ball whose score is documented (e.g. the ball that brought up his 250, or the 264th run).
4. **Card timing (5-9 s).** The timeline gives it 4 s but the note says 3.5 s. **Fix:** 3 s. Type line 2 ("33 FOURS. 9 SIXES.") on at about the 1.2 s mark, so line 2 is up 1.8 s and something new happens inside 1.5 s.
5. **Static ending (11-14 s).** One short line over the fan for 3 s. **Fix:** cut it to 2 to 2.3 s, with the fan's clap or laugh animating from the start.
6. **Fact log.** "Rohit's 300th ODI" and "Eden, tomorrow" (India v Zimbabwe) aren't sourced in the script. Log them before recording. The 264 figures are right: 173 balls, 33 fours, 9 sixes, 13 Nov 2014, 4th ODI, Eden Gardens, dropped on 4 by Thisara Perera. Real names in overlays are allowed (Michael, 12 Dec). Never boost this post. The in-game bowler stays spoofed.
7. **Caption.**
   - Instagram: "The last time he had a big day there" is vague and hard to check. Change it to "His ODI best came there: 264 off 173 balls v Sri Lanka, 13 Nov 2014. Dropped on 4."
   - Hashtags: there are three topical tags and no video-game tag. Change them to `#cricket #rohitsharma #indvzim #videogames #pixelart`.
   - YouTube: there is no YouTube caption, only a title. Add one or two short lines with one emoji, e.g. "Rohit's 264 at Eden, dropped on 4 🏏 #cricket #rohitsharma #videogames #pixelart". The title is good (search words, true to the video, under 100 characters). Optionally add "v Sri Lanka 2014".
8. **A note for Michael, not a reject reason:** on 1 Jan he didn't like the India v Zimbabwe fan countdown video. This one is tied to the same match. It's a recreated moment rather than a countdown, so it's a different format.

New timeline after the fixes: about 12 s.

---

## Slop check, every line
- A: "WE DON'T TALK ABOUT IT." is a stock meme line (fix 2). "MONDAY? PLEASE NO." needs a speaker. The rest is plain.
- B: clean. "One more ball. Then one more." in the Instagram caption is padding (trim).
- C: "ROHIT v SRI LANKA" is generic filler (fix 2). "The last time he had a big day there" is a vague claim (fix 7). "THANKS, THISARA." is good: a specific line a fan would say.
- No hype words, "wait for it", POV-by-habit or emoji stacks in any script. One emoji per caption.

---

# Round 2 (re-review of the rewritten scripts.md)

Same Stage 1b rules and the same reading times (Michael, 1 Jan). All facts are now logged with sources (scripts.md, top). The dates add up: today is Sat 2 Jan, so the ODI is Sun 3 Jan and the Test is Mon 4 Jan.

| Script | Verdict | Remaining fixes |
|---|---|---|
| A. NZ lead 1-0 | **PASS** | none |
| B. His bat | **PASS** | one recording note (the Zs) |
| C. 264 at Eden | **REJECT** | the headline is up only 1.5 s; the ending is still 3 s with one action; "AT EDEN IN 2014:" repeats the tag |

## A. "NZ lead 1-0": PASS
All round-1 fixes are in.
- **Narrative:** the dad deflects ("ASK YOUR MUM."), the album gives away 1985-86, he fears Monday, and the payoff of him covering his eyes is the last beat.
- **Hook:** the news in plain words on frame 0 (what's happening and where), over characters.
- **Pace:** something new happens at least every 1.5 s, including the moves at 9.5 and 11 s in the last beat. The Monday ball is ramped and runs on to the result.
- **Reading times:** the news card is up 2.5 s, the kid's two-line question 2 s, and the other spoken lines at least 1.5 s.
- **Cohesion:** fixed. The Monday ball is now the dad's line, so it doesn't read as a highlight.
- **Slop check:** clean.
- **Caption:** matches the format.
- **For QA:** "1985-86" on the album page has to be big enough to read in 1.5 s on a phone.

## B. "His bat": PASS
All round-1 fixes are in.
- **Cohesion:** both real balls are in daylight, then the drawn scenes go day, dusk, night, so the time of day no longer jumps back.
- **Hook:** the tension is there on frame 0.
- **Narrative:** the payoff ("LAST ONE.", Lachy asleep) is the last beat.
- **Pace:** fine. Both run-ups are ramped, the balls play one after the other, and the mission tag is hidden.
- **Length:** 11 s, inside TikTok's 8 to 12.
- **Captions:** both match the format and both now have #videogames.
- **Recording note (needed for the pass):** from 9.2 to 11 s the only movement is the drifting Zs. Make them rise continuously, with a new Z about every 0.8 s. If it ends up as a single Z, end the video at 10.5 s.
- **For QA:** check that "NOW?" / "ONE MORE." is still up for at least 1.5 s in total across ball 2's batting view and the dusk scene.

## C. "264 at Eden": REJECT (small fixes)
Fixed since round 1:
- The opening is now on a character.
- The release comes 0.3 s into the footage, and the play runs continuously to the six.
- The filler label is gone.
- The stat card is 3 s, with line 2 up for 1.8 s.
- Facts are logged, including "his ODI best" (264 is also the world ODI record).
- There's now a YouTube caption. The captions match the format.

Closing the footage in so the unrecorded scoreboard is out of shot is honest. QA must check that it's a whole-number, sharp-pixel scale, that the batter and the ball's path stay fully in shot, and that no border appears.

Still failing:
1. **The headline can't be read in time (0-1.5 s).** "ROHIT'S 300TH ODI: / EDEN GARDENS, TOMORROW." is a two-line card up for 1.5 s; the rule is about 3 s. **Fix:** hold the fan shot and the headline from 0 to 2.5 s, with a new fan action at about 1.3 s (jumps up or waves a flag). The footage then starts at 2.5 s, with the release at about 2.8 s.
2. **The text repeats the tag.** "AT EDEN IN 2014:" says what the HIGHLIGHTS tag just above it already says. **Fix:** make the box line "HIS ODI BEST:" during the footage. It's new, it's checked, and it leads straight into the 264 card. If the closed-in footage has no measured empty space for the box, leave the box out there; the tag carries the link.
3. **The ending is static.** Still 3 s with one action; round 1 asked for 2 to 2.3 s. **Fix:** 2.3 s, or add a second fan action at about 1.3 s into the shot (e.g. turns to a mate and points).

New timeline after the fixes:

| s | What |
|---|---|
| 0-2.5 | fan, headline |
| 2.5-5.5 | footage, "HIS ODI BEST:" |
| 5.5-8.5 | the 264 card |
| 8.5-10.5 | "DROPPED ON 4." |
| 10.5-12.8 | "THANKS, THISARA." |

About 12.8 s in total.
