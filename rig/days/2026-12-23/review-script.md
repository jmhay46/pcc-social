# 23 Dec script review (Stage 1b): "Fastest 100 in BBL history"

**Verdict: REJECT.** The story is right and the hook is strong. It needs three fixes before recording. All three can be made today, and the story stays the same.

## Stage 1b checks
| Check | Result | One-line reason |
|---|---|---|
| Narrative | PASS | The setup (record 39, 50 off 18), the turn (94 off 31, a six needed) and the payoff (100 off 32) are clear, and the payoff is the last beat. |
| Pace | PASS (with fix 1) | Something new happens every 1 to 1.5 s, run-ups and flight are ramped, and the total is under 18 s. Fix 1 adds about 3 s and still lands under 18 s. |
| Hook | PASS | Second 0 says the news in plain words: what, who, when. |
| Cohesion | **REJECT** | Every dialog line is up for about 1 s in the batting view and is then hidden by the field view. Line 1 is 51 characters, which takes 17 frames to type at 3 a frame plus 4 frames for the box to open. That leaves about 0.3 s of full text, and a phone viewer can't read it even once, let alone twice. The same goes for the 3.5-4.5 and 7-8 beats, and the 1.5 s closing box is tight. |
| Honesty | **REJECT** | The on-screen claim "94 OFF 31 BALLS / A SIX MAKES IT 32" and the beat "he reached 100 with a six" are not in the Facts line (that line has only "100 off 32" and "eight sixes to his hundred") or in the Staged list. 44 (17) → six → 50 (18) has the same problem. Every fact on screen must be sourced and logged (slop check). |
| Honesty / makeable | **REJECT** | The payoff at 8-11 relies on the game's hundred banner. learnings.md (20 Dec) says the milestone call is drawn under the shot-info panel in the field view, so "a hundred/fifty moment will fail QA on that frame" until it's fixed in pcc-dev. |

## Exact fixes
1. **Reading time.** Hold each batting-view beat for at least 2 s with its text fully typed before the swing. Start each clip earlier in the bowler's ramped run-up, so the run-up is still moving and the frame is never still.
   - 0-2: the hook box.
   - 2-3.5: the swing and field view.
   - 3.5-4.5: SIX, 50 (18).
   - 4.5-6.5: the 72 beat.
   - 6.5-9: six to 78.
   - 9-11: the 94 beat.
   - 11-14: the hundred.
   - 14-16: the closing box.

   Total about 16 s.
2. **Source the 94-then-six.** Check the ESPN ball-by-ball. Then do one of the following:
   - If the real sequence is 94 off 31 → six on ball 32, log it in Facts and keep the beat.
   - If he got there another way (for example 96 → four, or 98 → two), stage that and change the overlay to match. For a four from 96, use "96 OFF 31 BALLS / FOUR MORE FOR 100 OFF 32".
   - If the sequence can't be sourced, keep the six but add it to the Staged list, and change the overlay to "31 BALLS FACED / 100 NEXT BALL BEATS IT BY 7". That claim is true whatever the real score was before the ball.

   Do the same for 44 (17) → six → 50 (18): source it or add it to the Staged list.
3. **Hundred banner bug.** Before recording, confirm the milestone-call layering fix is in the dev build. If it isn't, end the jfm-100 field view on the game's SIX call. Then let the closing box (in the batting view or on the dimmed frame, with the scoreboard reading 100 (32)) carry the payoff, and don't show the ghosted banner frame.
4. **Clearer line (slop/clarity).** Change "A SIX MAKES IT 32" to "A SIX = 100 OFF 32" or "SIX FOR 100 OFF 32". As written it's unclear what "it" is. This change only applies if fix 2 keeps the six.
5. **Closing box (optional, reduces repetition).** "OLD RECORD: 39" was already said at 3.5 s. Use "100 OFF 32 BALLS / 7 QUICKER THAN THE OLD MARK" instead, which also says the viewer's intended thought out loud. Hold it at least 2 s after it has typed on.

## Slop check: on-screen lines and caption
- "FASTEST 100 IN BBL HISTORY / FRASER-McGURK, LAST NIGHT": clean. It's plain news with real numbers and no hype words. "LAST NIGHT" holds only if the video posts on 23 Dec (AU time); if it slips a day, change it to "22 DEC".
- "OLD RECORD: 39 BALLS / HE'S ON 72 OFF 24": clean. The second half repeats the scoreboard, but it frames the race, so it's acceptable.
- "94 OFF 31 BALLS / A SIX MAKES IT 32": unclear, and the claim is unsourced (fixes 2 and 4).
- "100 OFF 32 BALLS / OLD RECORD: 39, STOOD 12 YEARS": clean and sourced. Simmons's record is from 2013-14, so 12 years is fine. See optional fix 5.
- Tag "BBL: SIXERS v RENEGADES, 22 DEC": fine. Check which side was home; the convention is home side first.
- Caption "32 balls. Fastest BBL hundred ever 🔥 #cricket #BBL #videogames #pixelart #cricketlover": PASS. It has 6 words, one emoji and 5 hashtags, with cricket first, one topical tag, and the games and pixel tags. It uses a real number and no stock hook. The YouTube title matches the caption.

## Notes (not reject reasons)
- **Real name in the overlay.** I couldn't find the 12 Dec house rule in learnings.md; its Rules line says "Spoof cricketer names". Its exception note says only the person Michael names gets a real-name exception. The criteria's slop check does say overlays add "the real name", and the brief says this is the standing recap rule, so I accepted it. Risk: the spoofed scoreboard name (FRASER-McGIRK) appears next to the overlay's FRASER-McGURK, and a cold viewer may read that as a typo. If the scoreboard shows the batter's name, consider keeping that strip out of the 0-1 s hook frame. Worth adding the 12 Dec rule to learnings.md so later reviewers can find it.
- **Country spread.** This is an Australia story (BBL). It's fine for TikTok's AU/NZ audience; check the last 4 posts' focus before it also goes to Instagram.
- **Ending.** There's no end card and no call to action, which matches the 18 Dec pivot. All added text must be in Jersey 15.

---
# v2 review (Stage 1b, fresh reviewer)

**Verdict: REJECT.** v2 fixes the sourcing and the hundred banner from v1, but two of its changes go too far. Run-ups now play at real speed, so the batting beats sit still too long. Box 2 also puts a second real cricketer's name on screen. All the fixes are small, and the story and footage stay the same.

## Stage 1b checks
| Check | Result | One-line reason |
|---|---|---|
| Narrative | PASS | Record and fast start (50 off 18), then the turn (31 balls faced, a six beats it by 7), then the payoff (100 off 32, new record). "Finished on 136" is a coda inside the payoff box, not a new beat. |
| Pace | **REJECT** | v2 says run-ups now play "at real speed", and the criteria name an un-sped run-up as a reject. The 94 beat (8.6-11.5, 2.9 s) types its 41 characters in about 0.6 s, then holds still text over a real-speed run-up for about 2.3 s, over the 1.5 s limit. The 0-2.3 beat has about 1.6 s of the same. |
| Hook | PASS | By about 0.45 s the first line, "FASTEST 100 IN BBL HISTORY", has typed on, and the fixed tag gives the match: plain news in the first second. |
| Cohesion | PASS (with fix 3) | Each box now has enough reading time, the beats follow on (50, then 72, then 78, then 94, then 100), and no box explains the picture. Fix 3: the closing box's slot (14-16, 2 s) doesn't match the 2.2 s hold v2 promises after typing. |
| Honesty | **REJECT** | "SET BY CRAIG SIMMONS" puts a second real player's name on screen. The house rule (real name in overlays) covers the player the recap is about, and learnings.md says name exceptions "cover only the person he names; every other real person stays out". The name also adds nothing for a cold viewer, especially Instagram's India audience. The rest is sourced or logged as staged: the 94, 50 and 100 coming with sixes, and the 72 and 78 scores. |
| Makeable | PASS (with fix 4) | Hiding the shot panel (hud {hit:false}) avoids the 20 Dec ghosting, and the game's "WHAT A KNOCK!" shows clearly. Fix 4: it needs to be off on every clip, or the look changes between beats. |

## Exact fixes
1. **Ramp the run-ups again (pace).** Play each run-up sped up but continuous (about 1.4x, no cuts inside a delivery) and trim the 0.6 s pre-roll on the 94 beat. Each batting-view beat should then be about 2.0-2.2 s: the box types on, then holds for about 1.5 s fully typed while the bowler is still running in. Nothing should sit still for more than 1.5 s.
2. **Box 2 (honesty).** Change "OLD RECORD: 39 BALLS / SET BY CRAIG SIMMONS" to **"OLD RECORD: 39 BALLS / STOOD FOR 12 YEARS"**. That's sourced (Simmons, 2013-14) and names nobody. It also frames the race, which the Simmons line didn't. The closing box doesn't repeat it, so there's no clash.
3. **Closing box timing.** Its 52 characters take about 0.7 s to type, then hold for 2.2 s, so make the slot 14-16.9 s. Total about 16.5-17 s, still under 18. Place it in measured empty space (the grass gap) on the dimmed frame, not over the game's "WHAT A KNOCK!" banner.
4. **Shot panel off on all four clips** (hud {hit:false} on jfm-50, jfm-72 and jfm-100 alike), so the field view looks the same every time. Check the banner frame on the contact sheet at QA.

## Slop check (v2 lines)
- "FASTEST 100 IN BBL HISTORY / FRASER-McGURK, LAST NIGHT": clean. It still needs a 22 or 23 Dec AU post; if it slips, change to "22 DEC".
- "OLD RECORD: 39 BALLS / SET BY CRAIG SIMMONS": the name is a reject (fix 2). Otherwise plain.
- "31 BALLS FACED / 100 NEXT BALL BEATS IT BY 7": clean and true by definition. "IT" points back to the record from box 2, which is clear enough with the scoreboard showing 94 (31). The game runs on from 94 (31) straight into that same ball within one clip, so "next ball" holds.
- "100 OFF 32 BALLS / NEW BBL RECORD / FINISHED ON 136 OFF 50": clean, sourced and real numbers. The three lines are similar lengths.
- Caption and YouTube title: unchanged from v1, PASS.
- No hype words, stock hooks or rule-of-three lists.

## Notes (not reject reasons)
- The payoff frame shows the game's "Jake Fraser-McGirk, 100 runs" in large text, right after the overlay's FRASER-McGURK. A cold viewer may read the mismatch as a typo. The banner is up for about 0.5 s, so it's acceptable. If the closing box can sit clear of the name line while dimmed, that helps.
- v2 table, 4.3 s: "Blend, next ball" is wrong. From 50 (18) to 72 (24) is six balls on. No on-screen text claims "next ball" there, so it's only a script typo. Don't carry it into the edit notes.
- 12 Dec real-name house rule: still not in learnings.md. Add it (and that it covers the recapped player only) so reviewers don't have to take it on trust.
