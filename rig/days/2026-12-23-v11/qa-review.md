# QA review, stage 2: 2026-12-23-v1-1-live (12.7 s)

**Verdict: FAIL** (round 1). The second half (bowling, CAUGHT BEHIND, launch card) works. The fielding half doesn't make its point: a cold viewer sees a radar-style map with tiny figures, a joystick that never moves, a "Perfect throw" line before anything has been caught, and a "caught" result in text too small to read on a phone.

## Cold read (contact sheet + caption only)

Caption: "Version 1.1 is live. Bowl it yourself 🏏 #cricket #videogames #pixelart #indiegame #cricketgame"

| Time | What a first-time viewer gets | How they feel |
|---|---|---|
| 0-1 s | A dark screen with a round green ground seen from above and lots of small dots. A cream box types on "VERSION 1.1 IS LIVE / NOW YOU FIELD TOO". There are buttons at the bottom (a white octagon, "Bowler's end", "Keeper's end"). | "It's a game update." The news is clear. The picture looks like a minimap, not cricket. |
| 0.3-2.3 s | A ball's arc goes out to the right (leg side). A little figure says "I got it!" and walks into a yellow ring. Game text: "Square leg is after it", "Let go in the green", then **"Perfect throw to the keeper's end"** while the ball is still in the air. The "Keeper's end" button lights up. The octagon (the joystick) stays centred the whole time. | Not sure what's going on. Did I throw? Run someone out? Is that me controlling the fielder, or the computer? Nothing shows "you" doing anything. |
| 2.4-4.4 s | The score changes from 4/0 to 4/1. A small line under the box says "Mistimed glance down the leg side, caught at square leg" (about 18 px tall at 1080: unreadable on a phone at scroll speed). There's no big call. For about 2 s nothing moves. | Most viewers won't notice a wicket fell. "So what?" This is the most likely place to swipe away. |
| 4.5-6.3 s | A soft blend to a different screen: behind the bowler, pitch with length zones ("Good length"), lots of buttons (Seam up, Out-swinger, **In-swinger** lit, **Slower** lit, Bowl). A "Release" bar fills and the button turns green. | "Oh, this is the bowling bit." It reads as a cricket game now. The UI is busy but clear enough. |
| 6.5-8.4 s | The bowler runs in and bowls, and the batter plays at it. | Some tension; watching the ball. |
| 8.5-9.6 s | Big red **CAUGHT BEHIND!** with "In-swinger, good length, 120 km/h / Edged and taken by the keeper". | A clear payoff, small but real satisfaction. It's on screen about 1.1 s before it dims. |
| 9.7-12.7 s | The game dims and the card grows: "BOWLING, REBUILT / VERSION 1.1 IS LIVE NOW / PIXELCRICKETCLUB.COM / FREE. NO DOWNLOAD. PHONE OR LAPTOP." | Clearly an ad for a game update. Fine for a launch, but the headline only mentions bowling, though the video opened with "now you field too". |

The read in one line: "A cricket game has an update. There's a confusing overhead bit, then you bowl an in-swinger and get a caught behind. It's free at pixelcricketclub.com." That is half of the intent: **the bowling lands, the fielding doesn't.**

## Compared with the intent

- Intent: "show off the bowling and fielding". The bowling shows delivery choice (In-swinger and Slower lit), the Release bar, a real edge and CAUGHT BEHIND. ✔
- Intent: "the fielder steered to it, CAUGHT". On screen the joystick never moves. `bowl.py` steers by setting `rf.st` directly, which skips the on-screen joystick, so the knob is never drawn deflected. The fielder looks like it runs by itself. The catch itself is only small text. The throw button was also used on a ball that was then caught, so "Perfect throw to the keeper's end" shows up mid-flight and confuses the story. ✘

## Stage 2 items

| Item | Result | Reason |
|---|---|---|
| Hook | PASS (just) | "VERSION 1.1 IS LIVE" is typed on in plain words in the first second. The picture under it is weak, though (tiny dots on a map). |
| Music plays the whole time | PASS | silencedetect (-45 dB, 0.3 s) found no gaps; it plays to the end. |
| Music is fresh | PASS | New chiptune, seed 231105, 150 bpm; not in the last 14 in `stats/music-used.csv`. Log it there. |
| Not broken | PASS | No black or frozen frames, glitches or debug text. It ends cleanly on the card. |
| Text readable on a phone | **FAIL** | Beat 1's result is only the game's ~18 px line "...caught at square leg". The box and card are fine. CAUGHT BEHIND is large but only fully up for about 1.1 s (8.5-9.5 s), which is about once through, not twice. |
| Centred and tidy | PASS | The box and card sit on the centre line, the box's two lines are similar lengths, and nothing hangs alone. The layout report is empty. During the 4.5 s blend the fading box ghosts over the bowling scoreboard for a few frames (nit, not a fail). |
| No smash cuts | PASS | Each ball runs continuously from bat or delivery to result (field part ramped 1.8x). There's one blend between the two deliveries. `cuts` is empty. |
| 13 Dec look | PASS, with a note | One box, typed on, soft blends, Jersey 15, no frame. Note: `learnings.md` Rules list the field view as a "no panel" screen. Here the box sits in genuinely empty dark sky between the floodlights and covers nothing, so I'm passing it on what's on screen, but Michael should know the rule was bent. |
| Ending and CTA | PASS, with a fix | `cta_card` with the web address button and footer is allowed for a launch (18 Dec). The headline "BOWLING, REBUILT" doesn't fit a video that opens on fielding. |
| Varied, not samey | PASS | The last posts were a BBL 100, Grandma/Travis Head and Warne 700: different format and hook shape. |
| Music mood | PASS | Upbeat 150 bpm, bright 0.17%. |
| Gameplay honest | PASS, with a note | Real balls from build 704; results are the game's own. Scoreboard: beat 1 is India 4/1 (0.2 ov) and beat 2 is India 16/0 (2.4 ov), so the wickets go back to 0. These are two separate matches, which is allowed, but a sharp viewer may read it as a scoreboard that doesn't add up. Easiest difficulty: say so in the log. |
| No real names | PASS | Sharman, Jaiswar and Gilani are spoofed; Michael's name doesn't appear. |
| Length | PASS | 12.7 s (the card is 9.7-12.7). |
| Caption | PASS | 7 words, 1 emoji, 5 hashtags, #cricket first. YouTube title: "Version 1.1 is live. Bowl it yourself 🏏". Nit: it doesn't mention fielding either. |
| Makes sense (cold read) | **FAIL** | Beat 1 invites "what am I looking at?": a minimap, an unmoving joystick, a throw message before the catch, and a wicket you can't read. The viewer's read doesn't match "you steer the fielder and catch it". |
| Intentional, not slop | **FAIL** | Beat 1 doesn't earn its 4.5 s (35% of the video) as cut: it can't be retold as "I steered the fielder and caught it" from the screen. |
| Matches the script / brief | **FAIL** | The brief says the fielder is steered to it and CAUGHT. Neither the steering nor the CAUGHT is visible. |
| Narrative and pace | **FAIL** | The setup works (news) and the payoff is last (CAUGHT BEHIND, then the card), but 2.4-4.4 s is about 2 s of a near-still overhead after the catch, with only tiny text, over the 1.5 s limit. |
| Gut check | **FAIL** | Probably not watched to the end as is: the first 4.5 s are the weakest part. Bowling-first would hold better. |

## Slop check

- Words: "VERSION 1.1 IS LIVE / NOW YOU FIELD TOO", "BOWLING, REBUILT", "Bowl it yourself": plain, no hype words or stock hooks. ✔ Card headline vs. video content: mismatch (see fixes).
- Claims: version and build checked in edit.py's header (pcc-dev 38be30d = live 704). ✔ "Now you field too" is true of 1.1 but not shown, which is the problem.
- Footage: the game's own calls tell the story in beat 2 ✔; beat 1 has no readable call ✘.
- Sameness: the full end card is used under the launch-video exception (18 Dec) ✔.
- Cold test: beat 2 reads like a cricket fan made it; beat 1 reads like a tech demo.

## Exact fixes (round 2)

1. **Make the steering visible.** In `bowl.py`, drive the fielder through the on-screen joystick (pointer down on the octagon, drag towards the ball, hold, release on the catch) instead of writing `rf.st` directly, so the knob is drawn pushed towards the ball. If the game only draws the knob from real pointer input, use Playwright `mouse.down/move/up` on the joystick's coordinates. Re-record the same seed and scene.
2. **Don't press a throw button on a ball that's caught.** Drop the throw step for this take, so "Let go in the green / Perfect throw to the keeper's end" doesn't appear before the catch. (Throws can be a separate beat later, not in this video.)
3. **Make the catch readable.** On the catch frame, step the one dialog box (same box, `edit.dialog` step, typed on) to "CAUGHT AT SQUARE LEG" in the accent colour, replacing line 2. That is the game's own result made readable, not a new claim. Hold it about 1.2 s, then blend. Also cut the after-catch hold from 44 to about 30 frames so nothing sits still for more than 1.5 s.
4. **Consider bowling first** (strongly suggested): open on the bowling ball (busy, cricket-looking, Release bar, CAUGHT BEHIND), then the field-view catch, then the card. If kept field-first, fixes 1-3 are the minimum.
5. **Hold CAUGHT BEHIND longer:** about 1.6-1.8 s fully up (about 15 more frames) before the card dims the game.
6. **End-card headline to match both halves:** for example "BOWL IT. FIELD IT." (short, fits the width) with "VERSION 1.1 IS LIVE NOW" under it. Optional caption tweak: "Version 1.1: bowl it, field it 🏏 #cricket #videogames #pixelart #indiegame #cricketgame" (6 words).
7. Nit: in the log, note that both balls were on the easiest difficulty and that the two balls are from different matches (4/1 then 16/0).

---

# Round 2 (re-cut, 15.5 s)

**Verdict: FAIL.** Two things fail: the order and the second ball's recording. The round 1 content fixes all landed: the joystick knob is visibly pushed, there's no throw message, the game's CAUGHT! call is big and the box steps away for it, CAUGHT BEHIND! is held, and the card headline fits. But the 1.1 news now arrives at 9 s, the bowling screen is shown twice, and the score goes backwards between the balls.

## Cold read (contact sheet + caption only)

Caption: "Version 1.1: bowl it, field it 🏏 #cricket #videogames #pixelart #indiegame #cricketgame"

| Time | What a first-time viewer gets | Feel |
|---|---|---|
| 0-1.6 s | A cricket game's bowling screen: behind the bowler, pitch with length zones, In-swinger and Slower lit, Bowl, then a Release bar that fills. No text of ours. | "A cricket game." Mild curiosity; no news, no question. |
| 1.75-3.4 s | The bowler runs in and bowls; the batter plays at it. | Some tension. |
| 3.8-5.6 s | **CAUGHT BEHIND!** "In-swinger, good length, 120 km/h / Edged and taken by the keeper". The score goes from 16/0 to 16/1. | Clear payoff, readable. |
| 5.8-8.9 s | Another bowling screen: Bowl, Release bar, run-up, bowled again. **The score is now India 6/1 at 3.2 ov** (it was 16/1 at 2.5), and Rohan Sharman, who was just caught behind, is batting again on 4(12). | "Didn't I just see this?" An attentive viewer: "the score went backwards". |
| 9.0-11.0 s | Overhead field view. The box types on "VERSION 1.1 IS LIVE / NOW YOU FIELD TOO". The joystick knob is pushed (yellow, bottom right) and "Square leg is after it". Tiny figures; a fielder moves to the ball. | Now the news lands, more than halfway in. The steering reads if you look at the knob. |
| 11.0-12.2 s | The box steps away, then a big **CAUGHT!** "Mistimed glance down the leg side, caught at square leg / He wasn't ready for the slower one". The score is 6/2. | Payoff, but fully up only about 1.0 s before the game dims. |
| 12.3-15.5 s | Card: "BOWL IT. FIELD IT. / VERSION 1.1 IS LIVE NOW / PIXELCRICKETCLUB.COM / FREE. NO DOWNLOAD. PHONE OR LAPTOP." | Clear launch call to action that fits what was shown. |

The read in one line: "A cricket game: a bowler gets a caught behind, bowls again, then (oh, it's a 1.1 update) a fielder catches one, and it's free at pixelcricketclub.com." The pieces are now right, but in the wrong order, and the news is a late reveal instead of the hook.

## Stage 2 items

| Item | Result | Reason |
|---|---|---|
| Hook | **FAIL** | Nothing in the first 2 s says it's an update or gives a question or payoff: just a bowling UI. The news first appears at 9.0 s (58% in). The criterion (and learnings, 10 Dec) wants the news in plain words in the first 1-2 s. Launch posts already hold only 2-3 s. |
| Music plays the whole time | PASS | No silence over 0.3 s (-45 dB); runs to the end. |
| Music is fresh | PASS | Seed 231105, new chiptune, 150 bpm, not in the last 14. Log it in `stats/music-used.csv`. |
| Not broken | PASS | No black or frozen frames, glitches or debug text. Clean end. |
| Text readable on a phone | **FAIL** | The box (9.0-11.0 s, about 2 s including type-on) is just enough. CAUGHT BEHIND! is fine (about 1.7 s). **CAUGHT! is fully up only about 1.0 s** (11.2-12.2 s) before the card dims it. |
| Centred and tidy | PASS | Box and card centred, even lines, nothing hanging. The box never covers the result call. Layout report empty. |
| No smash cuts | PASS | Each ball runs continuously to its result; one blend between them. `cuts` empty. |
| 13 Dec look | PASS | One box, typed on, steps away, soft blends, Jersey 15, no frame. Same note as round 1: the field view is listed as a no-panel screen, but the box sits in empty sky and covers nothing. |
| Ending and CTA | PASS | `cta_card`, allowed for a launch (18 Dec); the headline "BOWL IT. FIELD IT." now fits. |
| Varied, not samey | PASS | Different from the last posts. |
| Music mood | PASS | 150 bpm, bright 0.17%. |
| Gameplay honest | **FAIL** | The score goes backwards between the two balls: **India 16/1 (2.5 ov) to India 6/1 (3.2 ov)**, and the batter caught behind (Rohan Sharman) is back in on 4(12). They're two separate innings, but the cut makes it look like consecutive play, and that is exactly the "scoreboard doesn't add up" look learnings.md warns about. The score line is large; people will notice. |
| No real names | PASS | Spoofed (Sharman, Jaiswar, Gilani). |
| Length | PASS | 15.5 s. |
| Caption | PASS | 6 words, 1 emoji, 5 hashtags, #cricket first. YouTube title: "Version 1.1: bowl it, field it 🏏". |
| Makes sense (cold read) | **FAIL** | The read doesn't match the intent ("1.1 is live; look, bowling and fielding"). It reads as a bowling clip, a repeat, then an update reveal. The score jump invites "what am I looking at?". |
| Intentional, not slop | **FAIL** | 5.8-8.9 s repeats the bowling screen, Release bar and run-up just seen at 0-3.4 s, with the same delivery (In-swinger, slower, about 120 km/h). Those 3 s add nothing new; they're only there to lead into the field view. |
| Matches the brief | PASS, with a note | Everything asked for is now in it, but in an order that buries the news. |
| Narrative and pace | **FAIL** | Setup (news) comes after the first payoff, and there is a repeated beat. Something moves every second, but the second ball's lead-in isn't a new beat. |
| Gut check | **FAIL** | Probably not watched to 9 s to learn it's an update. Fix the order and it likely passes. |

## Slop check

- Words: box, card and caption are plain and specific. ✔
- Claims: all on screen are the game's own calls. ✔
- Footage: repeated bowling lead-in ✘; score regression ✘.
- Sameness: the full card is used under the launch exception ✔.

## Exact fixes (round 3)

1. **Open on the field ball, from the hit.** Start j2-20 at the moment the field view comes up (one ball, continuous from the hit to CAUGHT!, so no smash cut). The box "VERSION 1.1 IS LIVE / NOW YOU FIELD TOO" types on from frame 0 during the chase (the news is in the first second), and the knob is visibly pushed. The box steps away before CAUGHT!.
2. **Drop j2-20's bowling lead-in** (its Bowl, Release and run-up, about 5.8-8.9 s now). The bowling is shown once, by the second ball.
3. **Hold CAUGHT! about 1.8 s** fully up (about 25 more frames) before blending to the next ball.
4. **Then the bowling ball, with a score that follows on.** Its starting score must follow the field ball's end state (6/2, 3.3 ov, new batter). Cheapest honest way: re-record the bowling ball with `scene.py` from 6/2 at 3.3 ov and seed-search an edged in-swinger caught behind (results that are merely unlikely are fine). Bonus: use a different delivery from the field ball's slower in-swinger (for example an out-swinger) so the two balls aren't the same ball twice. Keep the Release bar, run-up and CAUGHT BEHIND! held about 2 s, with no box.
   - If a re-record isn't possible today, the other way round also works: re-record the field ball from 16/1 at 2.5 ov (Gilani on strike) and keep p2-17 as is. Then the order stays bowling first, and the box would still need to be in the first 2 s, which the bowling screen has no room for. So prefer the field-first order above.
5. **Card unchanged** ("BOWL IT. FIELD IT."). The new total is about 11-12 s, still within 10-25.
6. Log: easiest difficulty, real pointer input on the joystick, two consecutive (or same-innings) balls, seed 231105.
