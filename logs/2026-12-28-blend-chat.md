Status: posted 28 Dec (all five on Instagram 18:19 to 18:28; Aussie mate and Razor Rae on TikTok 19:10 and 19:27)
Focus: AUS v NZ (4), India (1), universal (1)

# 28 Dec 2026: five blended shorts (Michael: "a blend of memes/relatable/reference to real events"; "most will go on insta, and then 1-2 on tiktok")
Code: `rig/days/2026-12-28-blend/` (`lib.py`, `chars.py`, `builds.py <name>`), scenes `rig/scenes/bl-*.json`, dev build 1059. Look: 13 Dec box, 26 Dec character cutaways, no end card, no voice.

| File | Secs | Suggested app |
|---|---|---|
| 2026-12-29-me-at-15 | 15.4 | Instagram, YouTube |
| 2026-12-29-roll-them | 20.6 | Instagram |
| 2026-12-29-leg-gully | 9.8 | TikTok and Instagram |
| 2026-12-29-every-kiwi | 15.9 | Instagram |
| 2026-12-29-razor-rae | 18.5 | Instagram |

Real: Sooryavanshi, 15, hit the first ball of the match for six, 33 came off the second over, 66 off 25 (27 Dec). NZ 109/3 overnight, 174/5 lunch, 259/5 tea, new ball just after lunch. Smith 27 c Phillips at LEG GULLY (not leg slip), 113/4. Beige-shirted NZ fans chanted for Rae; Boland bounced him; Rae run out second ball of day 3.
Staged: every shot (scene.py `shot`), scores between the real ones, "very next ball" and all the quotes. NZ took the lead with a three and Blundell reached 100 with a single; both are shown as fours.

## Second round (Michael, 28 Dec)
- New Year resolution: scrapped.
- Leg gully: cutaways now on the field (`lib.field()`), not in the stand.
- Every Kiwi: rowdier Bay 13 (`lib.crew`, beer snake, beach balls, cups), louder each time.
- Razor Rae: his innings (edged four first ball, beaten, bounced, last ball blocked), stumps, then the run out off Murphy next morning (`bl-raero1`: `run` 0.6 with `shot` v 16; use `python3 -u` to see the search log).
- Roll them: no zinc on his face; new round "DON'T WORRY, WE'LL BOWL THEM OUT BY STUMPS", Blundell's hundred, STUMPS, NZ 346/7 (live feed, stumps day 3).
Real names or spoofs in all of them: don't boost without `PCC_NAMES=plain`.
QA: automated pass on all five; frames looked at by Claude. No separate reviewer agent.

## Posted (Michael, about 18:17 Sydney: all on Instagram about 2 minutes apart, then the best 2 to TikTok later with new captions)
Longer search captions, 5 hashtags, "Link in bio". Files at commit f43fd61. Reels, share to feed. Sydney times as sent:
| Video | Sent | Buffer post | Buffer asset (reuse for TikTok) |
|---|---|---|---|
| roll-them | 18:19 | 6b320d49f9cc51f51ebbb3eb | 6b320d39238beac1b227547d |
| every-kiwi | 18:21 | 6b320dccc62895d0de535c2d | 6b320d3a455aafac34177a62 |
| razor-rae | 18:25 | 6b320e50566862e1b5af6f99 | 6b320d3b615848b06c5e389a |
| leg-gully | 18:28:02 | 6b320ed25e47106afe4ee6cc | 6b320d3d615848b06c5e389c |
| me-at-15 | 18:28:17 | 6b320f5971989f398800de50 | 6b320d3ed1b0069b8e1a1beb |
Five in 9 minutes was Michael's call: leave them out of any posting-rhythm comparison.
TikTok (Michael, about 19:09: "razor rae and the aussie mate on tiktok, 17 minutes apart, lead with the aussie mate"): roll-them 6b32194f566862e1b5b4116a sent 19:10; razor-rae scheduled 19:27. TikTok captions (Search Pixel Cricket Club, no link in bio), AI label off (no voice). Over the 1 a day and 8 to 12 s rules, his call: note that when judging the two-week test.
