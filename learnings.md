# Learnings

Read before pitching. Update after each 7-day result. Keep it short: replace old lines rather than piling up.

## What works
- Best organic posts so far: "rain on 99*" and "Shane Warne 99*". Both are a tense moment with a payoff people want to see.
- Hook: show the payoff in the first 2 seconds, then make people watch to the end.
- Questions that invite a comment ("six or out?", "can you do better?").
- Showing the actual features being talked about: kit bag spin, story cutscenes, bowling, exhibition setup.
- Pixel-block wipes, large clear callouts, our own chiptune at high energy.
- A designed end card (icon, PLAY FREE NOW, bat/bowl/career/story, web address, cheering characters, fireworks): `pcc_rig.endcard`, but not on every video (see below).
- 8 Dec test 2 ("Survive one over", "Three timings"): Michael said "much better" overall. Premises that are genuinely open and labels that match the game's own meter work.
- Moment clips (a fail, a near miss, a close call) hold viewers 7 to 9 s on TikTok. Launch, trailer and announcement posts hold about 2 to 3 s: people scroll past anything that looks like an ad.
- Comments come from a direct question or a relatable fail (six or out: 8, "hate when this happens": 10).
- TikTok reaches about 3 to 5 times more people than Instagram for the same video.

## What doesn't
- Photos and stills.
- Gameplay that looks fake: batter dodging the ball, scoreboards that don't add up, shots going the wrong way off the bat.
- Flashes, abrupt zoom-blur, the zoom "beat" pulse. Slow-mo unless it's the point.
- Premises that don't hold up on screen. 8 Dec "Rope or catch?": the flight made it obvious it wasn't a catch, so the question had no tension (Michael). The question has to be genuinely open when it's asked, or it looks made up.
- **No "X or out?" outcome-guess videos** (four or caught, six or out, rope or catch). Michael, 9 Dec, on "Four or caught?": the answer was obvious before the reveal, and it shouldn't have passed QA. The game's shot panel and the ball's path give it away, and it can't be made reliably open with automated timing. Get questions from other angles (a debate, a "which would you rather", "can you do better"), not by guessing a ball's result.
- Every video looking the same (Michael, 8 Dec test 2): the same pixel wipes, the same structure, the same end card every time. Vary the format, transitions and ending (`style.pick`); not every video needs an end card.
- Smash cuts (Michael): hitting the ball, then cutting straight to what happened. Keep a play continuous to its result and speed it up instead (`style.ramp`).
- Text boxes that aren't centred, words left hanging on their own line, uneven stacked boxes, plain black end cards (Michael rejected both 8 Dec test videos for this).
- TikTok ads optimised for likes: high like rate, very low watch-through. Judge by visits and plays, not likes.

- Topical posts must state the news on screen in the first 2 s (what happened, where), not just allude to it (Michael, 10 Dec: the Clayton-debut videos didn't actually say he was doing well).

- Real-name exceptions (Michael, 10 Dec: Jack Clayton) cover only the person he names; every other real person stays out.
- `style.pick` never chooses `cut`; forcing it right after another `cut` breaks variety.

- 10 Dec, Michael on the Clayton videos ("POV: you're Jack Clayton", "Me on 89", "The green cap"): rejected: "slow, not attention grabbing, no narrative, not a cohesive video". Captions stacked over long overhead ball flights and a cutscene, with labels doing the storytelling, don't work. A video needs one story told fast, and the reviewer should have rejected these. Now: second-by-second scripts reviewed before recording, a stricter reviewer, and QA again on the finished video.

- Moments (11 Dec, Michael: video making took too long; jump straight to the moment): `rig/pcc_rig/scene.py` sets the match situation directly and finds the ball in 15-70 s (tailender bowled 44 s, was 6 min; split-screen six/bowled 67 s). Write each match beat as a scene spec; don't sim innings to get there.
- Seed search (10 Dec): the fifty-then-out-next-ball moment took 25 minutes of filmed innings without success, then 6 minutes by seed search. Record to the script with seeds; judge scripts on story, not on how lucky the take needs to be.

## Rules
- Country spread (Michael, 11 Dec): posts had leaned too far to Australia (all AUS v NZ). A slight Australian lean is fine, but spread the rest over England, India, South Africa and the other nations, and use universal moments. Rules in WORKFLOW step 3-4 and `calendar.md`.
- Real, unaltered gameplay from the dev build. Only the tap timing may be automated.
- Spoof cricketer names. Never show Michael's real name: replace it, don't blur it.
- Never call fielders "riders".
- Game music or new chiptune only, different every time (also avoids TikTok sound-library limits on auto-publish).
- Say plainly in the log what was staged.

## Benchmarks (site, all time to 8 Dec 2026, new players)
| Channel | Played 1+ min | 10+ min | 60+ min | Came back |
|---|---|---|---|---|
| Instagram ads | 59% | 29% | 12% | 18% |
| Google search | 94% | 70% | 41% | 52% |
| Direct | 68% | 50% | 32% | 39% |

Bio link: `https://pixelcricketclub.com/?utm_source=tiktok&utm_medium=social` (Instagram: `utm_source=instagram`).
