# QA review: 2026-12-25-santa-18-off-3 (S. Claus, 18 off 3)

## Cold read (contact sheet + caption only, written first)
- 0–1.75 s: snowy ground, real scoreboard "North Pole v Australia, Need 18 off 3". Box: "S. CLAUS NEEDS 18 OFF 3 / FIRST STOP: THE SNOW". Clear tension straight away: Santa is batting and needs a big finish. The picture barely moves for about 1.5 s, and no Santa is visible (the batter is a small figure in a yellow kit).
- 1.75–3 s: field view, "SIX! Lofted straight drive, 82m". Scoreboard goes to need 12 off 2. Satisfying.
- 4–7 s: blend to a sunny Aussie backyard. "12 OFF 2 / NEXT STOP: AN AUSSIE BACKYARD". About 2 s waiting for the bowler, then "SIX! Over the fence and into the pool next door". This is where the "Santa's delivery round" joke lands.
- 8–11 s: Mumbai lane with fairy lights. "6 OFF 1 / LAST STOP: A MUMBAI LANE". Under it the game says "MISSION: 0/25, 24 balls left", which jars: 1 ball or 24? Another wait, then "SIX! … Chintu gives it six."
- 12 s: "GIFTS DELIVERED. GAME WON." Payoff.
- 13–17 s: back in the snow with five red-kit characters in Santa hats, one with a white beard. "HOWEVER YOU'RE PLAYING TODAY / IN THE SNOW OR THE HEAT", then "MERRY CHRISTMAS / FROM THE PCC TEAM". Warm. But the scoreboard behind them says "Need 18 off 3" again and the bowler is back at the start of his run-up, so the game you were just told was won looks unwon.
- Feeling at the end: a smile and a nice festive card, slightly undercut by the reset scoreboard.
- Story in one sentence: Santa needs 18 off 3 and gets them with one six on each stop of his round (snow, an Aussie backyard, a Mumbai lane), then the PCC team wishes you Merry Christmas.
- Against the intent: the story matches. Two places don't: the lane's "24 balls left" against "6 OFF 1", and the scoreboard resetting on the closing card.

## Stage 2 items
| Item | Verdict | Note |
|---|---|---|
| Hook | PASS | Frame 0 has the full task and the real scoreboard (18 off 3). Release at 1.0 s. |
| Music the whole time | PASS | No silence over 0.3 s at -45 dB. 17.0 s, ends cleanly. |
| Music fresh | PASS | chip-5038 used once (this video); not in the last 14. |
| Music mood | PASS | 150 bpm, major, festive. bright 0.14%. |
| Not broken | PASS | No black, frozen or debug frames. |
| Text readable | PASS | Big Jersey 15, cream boxes, inside the safe area, each line up long enough to read twice. |
| Text centred and tidy | PASS | All boxes centred on the blue line. No hanging words. Layout report is empty. |
| No smash cuts | PASS | `cuts` is empty. Every six runs on to the game's own call. |
| 13 Dec look | **FAIL** | One dialog box with soft blends, good. But on the closing card the box sits over the batter's bat and stumps (y about 780–930), and the backdrop is ball 1's footage replayed (bowler restarting his run-up). |
| Ending and CTA | PASS (waived) | Michael asked for the greeting card. No web address on screen. |
| Varied | PASS | A new "greeting" format, different from trial-ball (relatable) and v1.1 (launch). |
| Gameplay honest | PASS | Ball 1 is a real exhibition scoreboard. The three-ground tally is plainly a story device. |
| No real names | PASS | Greenway, Archway and S. Claus are made up; Chintu is a game character. |
| Length | PASS | 17.0 s. |
| Caption | PASS | "Santa's got a game to finish 🎅": 6 words, 1 emoji, 5 tags, #cricket first, topical #merrychristmas. |
| Makes sense (cold read) | **FAIL** | (a) The closing scoreboard shows "Need 18 off 3, 160/7" again right after "GAME WON". (b) The lane's own HUD says "MISSION: 0/25, 24 balls left" right under "6 OFF 1". A cold viewer can fairly ask "wait, what?" at both. |
| Intentional, not slop | **FAIL** | Repeated footage without a reason: the closing backdrop is the opening run-up played again. Every other beat earns its place. |
| Matches the brief | PASS | Snowfield, three grounds, one six each, S. Claus, Santa joke, hats drawn on, the greeting text Michael asked for. |
| Narrative and pace | **FAIL** | Bowler run-up waits are not sped up: backyard about 4.7–6.9 s (about 2.2 s still) and lane about 7.8–10.2 s (about 2.3 s, with only the typing changing for the first half). Both are over 1.5 s. The opening's 1.5 s still has the full hook on screen and the release at 1.0 s: borderline, accepted. |
| Gut check | PASS (after fixes) | The delivery-round joke and the hats would make a fan smile. Fix the two contradictions and it lands. |
| Font | PASS | Jersey 15 throughout. |
| Slop words | PASS | No stock hooks or hype words. "In the snow or the heat" is Michael's line. |

## Overall: FAIL (3 must-fixes, 1 optional)
1. **Closing card backdrop.** Don't replay ball 1's run-up under the card. Use a single held Snowfield frame where no unfinished score can be read. Preferred: a Snowfield frame with the game's HUD hidden (or the ground before the match HUD draws). Fallback: hold one frame, dim it to about 35% and blur it so the scoreboard can't be read (no fake score). Move the dialog off the stumps and bat: put it up in the empty sky, sized to the same width for both lines.
2. **Lane HUD contradiction.** Re-record the Mumbai lane ball with the Gully mission set to its last ball (for example 19/25 with 1 ball left) via `scene.py`, so the game's own "1 ball left" agrees with "6 OFF 1" and the six completes the mission. Ideally do the same in the backyard (Road to Glory at 44/50, so the six makes 50/50). If the Gully mission state can't be set, blend from the lane straight after the game's SIX call and keep the box clear of the HUD. That is a weaker fix: say so to Michael.
3. **Run-up waits.** In the backyard and the lane, start each clip later or ramp the run-up (`style.ramp`) so the release comes within about 1 s of the blend. This takes the video to about 14–15 s, which is fine.
4. Optional, but it makes the joke read without the caption: if exhibition allows a North Pole kit in red and white, re-record ball 1 in it so "S. Claus" looks like Santa on the pitch (a game kit choice, not a new cosmetic).

After fixes, re-run auto QA and check the closing card on the contact sheet (no score readable, box clear of the action).

## Round 2 re-check (15.7 s render)
| Round 1 fail | Verdict | Note |
|---|---|---|
| Closing scoreboard reset / repeated footage | PASS | One held Snowfield frame, blurred and dimmed. The scoreboard can't be read and nothing restarts. |
| Box over stumps on the closing card | PASS | Box sits at about y 630–760 over the far end of the pitch, clear of the bat and stumps. Centred, same width for both messages. |
| Lane HUD contradiction | PASS | The game's bar now reads "MISSION: 19/25, 1 ball left" under "6 OFF 1", then "25/25, 0 balls left" after the six. The game now backs up the story. |
| Run-up waits | PASS | Backyard: text types 4.0–4.5 s, ball bowled about 4.7 s, hit about 5.5 s, SIX call 6.5 s. Lane: ball in flight by 8.6 s. freezedetect's 1.9 s stretch in the backyard is only the small ball moving; something is always happening. |
| Greeting card still (11.9–15.7 s) | PASS | The card is the point, and its text changes about every 2 s. |
| Optional red kit | Not done (accepted) | The batting view looks from behind the batter, so a red kit wouldn't show. The caption and the hats carry the Santa idea. |

Unchanged passes: hook (frame 0 text, release 1.0 s), music the whole time (no silence), layout report empty, no cuts, Jersey 15, caption format, no real names, length.

Cold read, round 2: the same story, with neither contradiction. Ends on a warm greeting card after a clear win.

## Overall: PASS
