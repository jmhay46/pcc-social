# 1 Jan 2027 (Sydney), Project chat: three more (Michael: "Lets make all 3")
Status: batting partner scheduled 1 Jan 18:00 Sydney, TikTok and Instagram (Michael). SCG sim and Who's umpiring are still drafts, not approved.
Focus: AUS v NZ (1), universal (2)
Morning runs: these three use the 100 sims whiteboard, the select screen and the club umpire joke. Don't make another of any of them this week. Ask Michael before offering these again.

Code: `rig/days/2027-01-01-three/` (`chars.py`, `simtest.js`, then `builds.py scg|ump|partner`). Automated QA passed on all three; frames looked at by Claude; no separate reviewer or cold read.

## 1. videos/2027-01-03-scg-sim.mp4, 16.1 s, Instagram, Sun 3 Jan evening Sydney (stale once play starts Mon 4 Jan 10:30)
- A whole Test with the game's own odds, declarations and follow-on. First 100 games of a fixed seed, no picking: AUS 69, NZ 25, draw 5, tie 1. Over 3,000: AUS 62, NZ 34, draw 4.
- XI assumed: Starc for Boland, Renshaw for Weatherald (both reported as firming, not confirmed). With the Melbourne XI (Boland, Weatherald) the first 100 are AUS 57, NZ 40, draw 3, no tie: **if Starc or Renshaw miss out, rerun and re-edit before posting.** Ratings for players the game lacks are our own. No rain in the sim.
- From the sim: game 82, Smith 394 (343 to 349 is the six shown). Game 10, AUS 118 all out chasing 119, Hazlewood last out with Green 42 not out: a tie, so NZ take the series 1-0.
- Staged: the shots. The sim doesn't say how a wicket falls, so the slip catch is our choice.
- Real names: never boost.
- To redo with another XI: `node simtest.js boland`, then point `scg()` at the new numbers and story.
## 2. videos/2027-01-02-whos-umpiring.mp4, 12.6 s, TikTok and Instagram, any day. No real names. All staged.
- New in bowlscene.py: `hit.slip` with `"man": "keeper"` sets a nick behind (first try, scene ump-nick). `finger()` in builds.py draws the slow raised finger.
## 3. videos/2027-01-06-batting-partner.mp4, 27.2 s (second cut; Michael liked it, "but its too quick": stat cards 1.5 s to 2.9 s, calls and balls slower; over QA's 25 s on purpose, everything else passes), TikTok and Instagram, from Wed 6 Jan (a week after Choose your Smith). No real names, can be boosted. All staged.

## Scheduled (Michael, 16:20 Sydney: "Schedule it for 6pm Sydney time today on tiktok and instagram")
- Batting partner, 1 Jan 18:00 Sydney. TikTok 6b37375b5871fb99d53e0bca, Instagram 6b37375b392b2fb2d385d8ce, asset 6b373754ab26feef8bb387e8.
- Fourth post of the day on each app, two days after Choose your Smith (not the planned week). His call: leave today out of posting-rhythm comparisons and note it for the 13 Jan TikTok test.
