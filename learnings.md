# Learnings

Read before pitching. Update after each 7-day result. Keep it short: replace old lines rather than piling up.

## The 18 Dec pivot (Michael, read this first)
- After rejecting both 18 Dec videos: "Quality over quantity. Intentionality. Not in-your-face promotion with end cards. Make fun stuff... not just promo promo promo."
- Videos are entertainment first: a recap of last night's real match told through the game ("Miss last night's game?" then a few highlights from our engine), or something funny or relatable a cricket fan would share. The game is the medium, not the message.
- No end card by default. No call to action on screen. The web address lives in the bio and, at most, the caption.
- Fewer, better posts: one strong video beats two average ones. Don't pad the day to hit a count.

## 23 Dec review: every post so far (read with `python3 scripts/review.py`)
Numbers from Buffer on 23 Dec, 117 posts since 29 Nov. Small samples, so a guide. Full write-up: project doc `claude/video-research-23-dec.md`.
- **TikTok rewards the relatable cricket truth, not the match.** Fails and near misses any fan knows (out on 99, run out by a mate, rain, the backyard): median 646 views, 5.4 s watched, 40% of the video watched, and 35 of TikTok's 49 shares. Recreated real moments: median 347, 3.9 s, 2 shares. Match recaps: 0 comments and 0 shares from 4 posts. TikTok's median has sat near 350 since 9 Dec whatever we post about matches.
- **Instagram rewards the match, and it is growing.** Recaps median 1,497 (7.0 s), recreated moments 977. Median views by period: 378 (to 8 Dec), 505, 545, then 1,277 (19 to 23 Dec). Its single best post is still a relatable one: "Sorry about the fence, Nan" (2,129 views, 8.1 s, 22 Dec).
- **Launch and feature posts are skipped.** TikTok viewers watch 19% of them (relatable: 40%).
- **Shares are the weak number everywhere:** about 1 per 1,000 views on both apps. The platforms rank on watch time first and shares (Instagram: sends) second, so a video should give someone a reason to send it to one particular mate.
- **YouTube Shorts:** median about 100 views. Keep cross-posting, never make a video for it.
- **Time of day (confounded with format, so weak):** Instagram posts sent 06:00 to 10:00 Sydney have the highest median (1,269, n=4, all recaps), then 10:00 to 14:00 (720). Evening posts are lowest on Instagram (334). TikTok mornings 650 (n=10, mostly the first week).
- **So:** TikTok gets relatable and backyard videos; Instagram gets recaps and recreated moments plus the best relatable ones; a timely video is not needed every day. On a day with nothing worth making, post from `library/` (evergreen, already approved) instead of forcing one.
- **How a video opens (from the 22 Dec frame check and the platforms' own guidance):** start with the bowler already running in, headline complete on frame 0, ball released inside 2 s. `pcc_rig.short` does this and `qa.py` checks it.
- **AI voice:** no result of ours yet (Let's Play episode 1 is the first). Outside evidence that voice lifts watch time comes from tool sellers, so treat it as untested. Three library videos carry the voice to find out. TikTok's rules ask for its AI label on realistic AI audio: ask Michael per post.

## What works
- Best organic posts so far: "rain on 99*" and "Shane Warne 99*". Both are a tense moment with a payoff people want to see.
- Hook: show the payoff in the first 2 seconds, then make people watch to the end.
- Questions that invite a comment ("six or out?", "can you do better?").
- Showing the actual features being talked about: kit bag spin, story cutscenes, bowling, exhibition setup.
- Recreated real moments with a pay-off (12-13 Dec): "POV: a hundred on Test debut" (IG 1,500, TikTok 757, 7 s watch on both), "First ball of the Test. Gone" (IG 1,411), "POV: you get the job done" (IG 1,080, TikTok 7.3 s). This is the best format on both apps.
- Banter aimed at one country's fans gets comments: "Who's the little brother now?" 4 comments and 8 s watch on TikTok.
- "The cricket game you play between overs" got the most TikTok views (4,800) but people left after 3 s: a good hook with nothing to hold them. Pair a hook like that with a real moment.
- 8 Dec test 2 ("Survive one over", "Three timings"): Michael said "much better" overall. Premises that are genuinely open and labels that match the game's own meter work.
- Moment clips (a fail, a near miss, a close call) hold viewers 7 to 9 s on TikTok. Launch, trailer and announcement posts hold about 2 to 3 s: people scroll past anything that looks like an ad.
- Comments come from a direct question or a relatable fail (six or out: 8, "hate when this happens": 10).
- Instagram now reaches more than TikTok on most posts. Week to 20 Dec: the two match recaps were Instagram's best (Wanderers day 1 1,542 views, 7.0 s watch; Adelaide day 2 1,531, 6.1 s); TikTok recap 176 (TikTok stats stale since 18 Dec).

## Audience by app (Michael, 15 Dec)
- TikTok's audience is mainly Australia and NZ; Instagram's is mainly India, with some Australia, England and others. Be strategic: pick and time each video per app for its audience (AU/NZ stories and Melbourne times on TikTok; India-first stories on Instagram), and a video doesn't have to go to both apps at the same time.
- Wider-audience videos (no cricket knowledge needed, e.g. "Three swings at the same ball", 15 Dec) are wanted alongside the cricket-news ones to grow beyond cricket fans.

## Posting rhythm (12-13 Dec)
- 12 Dec put 7 posts on TikTok in about 5 hours (morning run picks plus hand-made ones). One got 3,500+ views; every other TikTok post that day got 25 to 230, and 13 Dec's got 38. Posts that close together compete with each other, and TikTok seems to hold back accounts that post in bursts.
- So: at most 2 posts a day per app, counting everything (morning run, Project chat, hand uploads), at least 4 hours apart. YouTube at most 1 a day (its daily limit refused posts on 11, 12 and 14 Dec).
- Launch, update and feature posts (Beta 2.2, Tour mode) do fine on Instagram (Beta 2.2: 1,374 views, 10 saves) but poorly on TikTok (49 views). At most one a week, and lead with a real moment, not the announcement.

## What doesn't
- Photos and stills.
- Gameplay that looks fake: batter dodging the ball, scoreboards that don't add up, shots going the wrong way off the bat.
- Flashes, abrupt zoom-blur, the zoom "beat" pulse. Slow-mo unless it's the point.
- Premises that don't hold up on screen. 8 Dec "Rope or catch?": the flight made it obvious it wasn't a catch, so the question had no tension (Michael). The question has to be genuinely open when it's asked, or it looks made up.
- **No "X or out?" outcome-guess videos** (four or caught, six or out, rope or catch). Michael, 9 Dec, on "Four or caught?": the answer was obvious before the reveal, and it shouldn't have passed QA. The game's shot panel and the ball's path give it away, and it can't be made reliably open with automated timing. Get questions from other angles (a debate, a "which would you rather", "can you do better"), not by guessing a ball's result.
- Every video looking the same (Michael, 8 Dec test 2): the same pixel wipes, the same structure, the same end card every time. The look is now fixed (13 Dec rules below), so vary the story, format, teams, accent colour and music instead.
- Smash cuts (Michael): hitting the ball, then cutting straight to what happened. Keep a play continuous to its result and speed it up instead (`style.ramp`).
- Text boxes that aren't centred, words left hanging on their own line, uneven stacked boxes, plain black end cards (Michael rejected both 8 Dec test videos for this).
- Tour mode posts: show the mode itself (pick a side, the 15 days, a mission, the store), not the current side standings (Michael, 13 Dec).
- TikTok ads optimised for likes: high like rate, very low watch-through. Judge by visits and plays, not likes.

- Topical posts must state the news on screen in the first 2 s (what happened, where), not just allude to it (Michael, 10 Dec: the Clayton-debut videos didn't actually say he was doing well).

- Real-name exceptions (Michael, 10 Dec: Jack Clayton) cover only the person he names; every other real person stays out.
- `style.pick` never chooses `cut`; forcing it right after another `cut` breaks variety.

- 10 Dec, Michael on the Clayton videos ("POV: you're Jack Clayton", "Me on 89", "The green cap"): rejected: "slow, not attention grabbing, no narrative, not a cohesive video". Captions stacked over long overhead ball flights and a cutscene, with labels doing the storytelling, don't work. A video needs one story told fast, and the reviewer should have rejected these. Now: second-by-second scripts reviewed before recording, a stricter reviewer, and QA again on the finished video.

- Moments (11 Dec, Michael: video making took too long; jump straight to the moment): `rig/pcc_rig/scene.py` sets the match situation directly and finds the ball in 15-70 s (tailender bowled 44 s, was 6 min; split-screen six/bowled 67 s). Write each match beat as a scene spec; don't sim innings to get there.
- Seed search (10 Dec): the fifty-then-out-next-ball moment took 25 minutes of filmed innings without success, then 6 minutes by seed search. Record to the script with seeds; judge scripts on story, not on how lucky the take needs to be.

## Rules
- Font (Michael, 21 Dec): always Jersey 15, the game's font, on everything we make. No TikTok Sans, Inter or other pixel fonts.
- Look (Michael, 13 Dec): separate stacked pills, pop-ins, wipes, hard pixel dissolves, a border/frame around the game and the full end card all rejected. Default now (copy `rig/examples/template_v9.py`): full-size game footage; one pixel panel per message (`edit.panel`: pixel font, cream, notched corners, ink border, hard shadow) placed only in measured empty space (batting view: grass between pitch end y 1305 and shot buttons y 1635, centre y 1400, under 180 px; title screen: y 1330 between Settings and the coffee sign); no panel on screens with no empty space (field view, Tour, store), the game's own text reads there; one dialog box per video that stays up: it opens once, steps to each new size over 4 frames and the text types on at 3 characters a frame (`edit.dialog`, from v7, Michael didn't like the snap-in); for a recreated moment, a fixed ink tag with gold text pinned on top of the dialog box saying what it is ("FLASHBACK: 1ST ODI, COLOMBO, 2 AUG 2024"), never animated (v8, Michael 13 Dec); 8-frame soft blend between clips; one accent colour per video; end card (`edit.cta_card`, v9, Michael 13 Dec: website bigger, more CTA): the game dims and the box grows into a centred card, rows revealed one by one: headline, short call to action, the web address big on its own ink button with a pixel arrow, a small footer (FREE. NO DOWNLOAD. PHONE OR LAPTOP.). Music upbeat (chiptune 150+ bpm), never chill.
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
- Launch videos (Michael, 18 Dec, on the v1.0 video): a launch or new-version video ends on the full end card (`edit.cta_card`) with the web address; the no-end-card rule is for everyday posts.
- YouTube's limit (18 Dec): a Short 23 h 52 after the last one failed, one 24 h 10 after went through. Treat it as one Short per rolling 24 hours, at least 24 h 15 apart.

- Recaps (Michael, 19 Dec, on a 3-ball Duffy video: "Highlights aren't clear... better, different moments, at least 5-7, okay if the video a bit longer"): a recap is 5 to 7 real moments from the day, each a different kind (bowled, catch, six, milestone), shots near real speed so the ball can be followed; up to about 25 s.

- Game bug seen 20 Dec: the game's own milestone call ("THREE FIGURES!", "FIFTY") is drawn under the shot-info panel in the field view, so milestone payoffs look ghosted. Until it's fixed in pcc-dev, a hundred/fifty moment will fail QA on that frame.
- Story-mode footage (Michael, 25 Dec): hide the story's mission tag (backyard "MISSION Score 50 runs", the Gully lane's mission bar) in clips; it's clutter that fights the video's own story. Seasonal videos get seasonal music: a rig-made chiptune of a public-domain tune (Jingle Bells, 1857) was his pick for Christmas.
