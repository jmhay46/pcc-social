# Stage 1 review, 26 Dec 2026 (Boxing Day)

Inputs read: `reviewer-criteria.md`, `learnings.md`, `pitches.md`. Nothing else.
Context: one video a day. Last two formats were relatable (backyard) and greeting (Christmas). Last 4 posts' focus: universal, universal, IND v SL, AUS/BBL. Two Boxing Day Tests start today (MCG AUS v NZ, Centurion SA v ENG). Nothing was played on 25 Dec.
Reject rules: under 4 on #1, #8 or #9 is a reject, and so is a total under 33. Reject by default.

## Summary

| # | Pitch | 1 Scroll | 2 Appeal | 3 Play | 4 Engage | 5 Timely | 6 Honest | 7 Makeable | 8 Sense | 9 Story | Total | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Boxing Day 2010: all out for 98 | 4 | 4 | 3 | 4 | 5 | 4 | 4 | 4 | 4 | **36** | **PASS: pick** (changes below) |
| 2 | Kishan's 82 at Cuttack | 3 | 4 | 3 | 2 | 2 | 4 | 3 | 3 | 2 | 26 | Reject |
| 3 | Two Boxing Day Tests, one couch | 3 | 3 | 2 | 3 | 5 | 3 | 3 | 3 | 1 | 26 | Reject |
| 4 | 54 balls | 4 | 4 | 4 | 3 | 2 | 4 | 2 | 3 | 3 | 29 | Reject |
| 5 | Survive the first hour at Centurion | 2 | 3 | 3 | 3 | 4 | 3 | 4 | 3 | 2 | 27 | Reject |

**Pick: #1, "Boxing Day 2010: all out for 98".** **Runner-up: none.** No other pitch passes. If #1 fails the script review, post from `library/` rather than force one of 2 to 5.

---

## 1. "Boxing Day 2010: all out for 98" (recreated moment, England)

1. **Stops the scroll: 4.** Frame 0 shows AUS 98/9 with the flashback tag: the last wicket of a famous collapse is the tension, sound off. The box as pitched doesn't yet say "16 years ago today" or why 98 matters, so it's not a 5.
2. **Audience appeal: 4.** England fans remember it and Aussies wince. The MCG on Boxing Day is the venue of today's Test. Less pull for India and Pakistan fans, though "all out for 98 on day one" reads for any fan.
3. **Makes them want to play: 3.** It shows a real Test batting view and a genuine edge to the keeper. The game is the medium, not the star, which is fine after 18 Dec.
4. **Engagement: 4.** There's an obvious mate to send it to (England fan to Aussie mate), and Aussies will reply.
5. **Timely: 5.** It's 16 years to the day, at the venue of today's Test, on the morning England start their own Boxing Day Test.
6. **Shows the game honestly: 4.** It's a scene spec plus a seed search for an edge to the keeper: real gameplay. The play-and-miss ball is a dramatisation (not sourced), so the text mustn't claim it happened.
7. **Makeable today: 4.** `scene.py` can set 98/9 with the last man in, and caught behind is a normal result. Check that the game has an MCG Test ground. If not, the tag carries the venue and the footage mustn't pretend.
8. **Makes sense to a cold viewer: 4.** Score 98/9, last man in, edged, all out, England 157/0 at stumps: a fan follows every beat. Two pitched lines need fixing (a real name, and "before tea", which isn't sourced).
9. **One story, told fast: 4.** Setup (98/9), turn (play and miss, then the edge), payoff (all out for 98), then a kicker (157/0). About 11 s. The run-ups must be cut to, and the close mustn't sit still for more than 1.5 s.

**Total 36/45.** It passes every reject rule.
**A viewer would read this as:** "the day Australia got bowled out for 98 by England on Boxing Day, replayed in a pixel game, 16 years ago today". That's the intent.
**Format/spread:** a recreated moment (not relatable or greeting); England focus, Australia as the opponent. Only 1 of the last 4 posts was Australia, so it's allowed.
**Rules check:**
- **Real name on screen:** "HILFENHAUS, ON 0" breaks the spoof-names rule. It must go (fix below).
- "BEFORE TEA ON DAY ONE" isn't in the sources, so drop it.
- Music "fast" is fine. No end card (correct under the 18 Dec rule).

**Slop check:** "EDGED. CAUGHT BEHIND" narrates what the game's own OUT call and the picture already show, so cut it. No stock hooks or hype words. Real numbers (98, 157/0) do the work. The caption is clean.

### Required changes before scripting
1. **Hook box (frame 0, complete on frame 0):** `AUSTRALIA 98/9` / `16 YEARS AGO TODAY`. Keep the fixed tag `FLASHBACK: BOXING DAY TEST, MCG, 2010`. Drop "BEFORE TEA". The bowler is already running in on frame 0 and ball 1 is released inside 2 s (learnings, 22 Dec).
2. **Ball 1 box:** `LAST MAN IN` / `NO. 11, ON 0`. No real names. The game's scoreboard must show spoofed names too.
3. **Ball 2 box:** `ALL OUT FOR 98` / `ON DAY ONE`. Let the game's own OUT call show the caught behind, not repeated in text. Keep the play continuous from edge to catch (no smash cut). Ball 1 and ball 2 should be consecutive real balls, or the text must not imply they are.
4. **Closing line:** `ENGLAND AT STUMPS: 157/0`. It types on over live footage (or the dimmed last frame for 1.5 s at most), then the video ends. No call to action.
5. **Caption (7 words, OK):** `Boxing Day 2010. All out for 98 🏏 #cricket #boxingdaytest #ashes #videogames #pixelart`. YouTube title: `Boxing Day 2010. All out for 98 🏏`.
6. **Log the sources** (Al Jazeera 26 Dec 2010; Mail & Guardian/Reuters): 98 all out on day one, England 157/0 at stumps, last man out caught behind for 0. Say in the log that ball 1 (the play and miss) is dramatised.
7. **App choice:** it fits TikTok (AU/NZ: "don't remind me") and Instagram (recreated moments do well). It goes 14:30 at the earliest, after Let's Play ep 2.

---

## 2. "Kishan's 82 at Cuttack" (recap, India v Sri Lanka)

1. Scroll **3**: the pitch gives no frame-0 hook; a recap title alone isn't a reason to stay.
2. Appeal **4**: Indian fans care, and Instagram's audience is India.
3. Play **3**: sixes look good, but it's an ordinary recap.
4. Engage **2**: recaps got 0 comments and 0 shares from 4 posts (learnings, 23 Dec).
5. Timely **2**: two days old, on the day two Boxing Day Tests start.
6. Honest **4**: real gameplay, but the moments aren't sourced, so beats would be invented.
7. Makeable **3**: makeable, but only with moments nobody has checked.
8. Sense **3**: "his fifty off 37" plus sixes with no sourced order risks a recap that doesn't match the match.
9. Story **2**: three labelled clips is a list, and Michael's 19 Dec rule wants 5 to 7 moments.

**Total 26.** **Reject** (fails #8, #9 and the total).
- IND v SL was already 1 of the last 4.
- A real name on screen and in the caption needs Michael's OK.

**A viewer would read this as** "a few generic pixel clips labelled with an Indian score from two days ago".
**Slop:** fine as words, but it would end up as clips with labels on them.

## 3. "Two Boxing Day Tests, one couch" (split screen, universal)

1. Scroll **3**: a split screen at half size is small on a phone, and nothing happens in frame 0 that matters.
2. Appeal **3**: four countries are named, but neither half is a real moment.
3. Play **2**: tiny footage shows the game badly.
4. Engage **3**: "which one?" gets "both".
5. Timely **5**: both Tests start today.
6. Honest **3**: invented first balls on the day of the real first balls. By 14:30 the real MCG first ball has happened, and ours won't match.
7. Makeable **3**: two scenes plus a split layout, and the split breaks the full-size 13 Dec look.
8. Sense **3**: the question isn't really open; it's a poll.
9. Story **1**: no setup, turn or payoff, as the pitch itself admits.

**Total 26.** **Reject** (fails #1, #8, #9 and the total).
**A viewer would read this as** "two small clips of random balls with a poll on top".
**Slop:** "WHICH ONE ARE YOU WATCHING?" is a question with an obvious answer: template engagement bait.

## 4. "54 balls" (recreated moment, New Zealand)

1. Scroll **4**: a six to reach a record hundred is a strong frame-0 payoff if the box says 94* off 53.
2. Appeal **4**: NZ and Aussie fans know it, and most fans know the name.
3. Play **4**: a big lofted six looks good.
4. Engage **3**: some "fastest ever?" debate.
5. Timely **2**: the event was in February. The only link is that NZ play Australia today.
6. Honest **4**: real gameplay is possible.
7. Makeable **2**: the hundred payoff hits the known 20 Dec game bug: "THREE FIGURES!" is drawn under the shot-info panel, so it fails QA on that frame until the bug is fixed.
8. Sense **3**: none of the facts are sourced. "(AT THE TIME)" may well be wrong: as far as I know, 54 balls is still the fastest Test hundred. A false claim on screen is a fail.
9. Story **3**: two balls with no setup tension is a clip, not a story.

**Total 29.** **Reject** (fails #8, #9 and the total).
- The real name in a hashtag would need the real-name rule applied.

**A viewer would read this as** "a pixel six with a record claim on it", which might also be "that's not right".
**Slop:** "Still ridiculous" is OK. The unsourced record claim is the problem.

## 5. "Survive the first hour at Centurion" (challenge, SA v ENG)

1. Scroll **2**: a leave on frame 0 gives nothing to watch.
2. Appeal **3**: SA and ENG fans get the green-seamer idea.
3. Play **3**: it shows the game's seam movement, at best.
4. Engage **3**: "I'd be gone ball one".
5. Timely **4**: it starts today, with a sourced Bavuma quote.
6. Honest **3**: a run of three near misses picked by seed looks staged.
7. Makeable **4**: easy scene specs.
8. Sense **3**: it's a challenge the viewer can't take part in, and the "edge just short" is close to the banned outcome-reveal shape.
9. Story **2**: three non-events, with no turn and no payoff.

**Total 27.** **Reject** (fails #1, #8, #9 and the total).
**A viewer would read this as** "three balls where nothing happens".
**Slop:** "CAN YOU SURVIVE IT?" is a stock challenge hook.

---

## Verdict
- **Make #1** with the changes above. It's the only pitch that passes.
- **No runner-up.**
- Today's other ideas aren't worth sending back for. If #1 fails at stage 1b, post from `library/`.
