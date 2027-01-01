# The backup library

Evergreen videos to post on a day when nothing new is worth making. Started 23 Dec 2026 (Michael: "a library of 10 to 15 videos to save for backups... they shouldn't be time bound").

- **Nothing here has a date, a fixture or a real match in it.** Each one is a cricket truth any fan knows, told in two or three balls of real gameplay from the dev build.
- **Nothing here has been posted or scheduled.** As always, a video only goes out after Michael says yes to it.
- Files here are not touched by the 7-day clean-up (that only deletes `videos/*.mp4`).

## What is in it
`index.csv` is the list: file, caption, YouTube title, format, whether it is voiced, which app it suits first, status (`ready`, `posted`, `retired`), and where it was posted. Each video has its `-layout.json` (QA input) and `-qa.png` (contact sheet) beside it.

## The 11 videos (23 Dec 2026)
| # | File | What happens | Secs | Voice | First app | Caption |
|---|---|---|---|---|---|---|
| 1 | `lib-out-on-99.mp4` | On 95, hits four to 99, bowled next ball. | 10.3 | no | tiktok | Send this to someone stuck on 99 😭 |
| 2 | `lib-six-on-99.mp4` | On 93, coach says play safe. Six to 99, six to the hundred. | 10.6 | no | instagram | Coach has gone very quiet now 🤫 |
| 3 | `lib-waited-all-day.mp4` | Waits 61 overs to bat, lasts two balls. | 11.8 | yes | tiktok | Padded up all day for this 😭 |
| 4 | `lib-one-job.mp4` | Nightwatchman survives two balls of the last over, bowled by the third. | 10.2 | no | tiktok | He had one job tonight 😬 |
| 5 | `lib-glory-shot.mp4` | Five off three, a four, then caught going for glory with one to win. | 11.2 | no | both | One to win. He went big 🤦 |
| 6 | `lib-last-ball-six.mp4` | Ten off two: four, then six to win. | 13.5 | yes | instagram | Six to win off the last ball 🏏 |
| 7 | `lib-run-out.mp4` | Blocks one, then is called for a run that was never there. | 11.6 | no | tiktok | Tag the mate who ran you out 👀 |
| 8 | `lib-backyard-rules.mp4` | Backyard rules: along the ground is four, over the fence is six and out. | 11.0 | no | tiktok | Over the fence is six and out 🏡 |
| 9 | `lib-backyard-final.mp4` | The backyard World Cup final, commentated: 16 to win in three balls. | 17.3 | yes | tiktok | Every backyard has hosted this final 🏆 |
| 10 | `lib-gully-rules.mp4` | Gully rules in the Mumbai lane: second floor on the full is six, you hit it, you fetch it. | 10.3 | no | instagram | Gully cricket rules are the law 🏏 |
| 11 | `lib-six-and-out.mp4` | A new batter hits his first ball for six and is bowled by the next. Worth it. | 10.5 | no | both | Six first ball. Out second ball 😅 |

Every one passed `pcc_rig.qa` (size, length, sound, text layout, no smash cuts, the new hook check). The independent reviewer steps in `WORKFLOW.md` (script review, cold read) were not run on these: Michael is reviewing them himself.

Voice scripts, for Michael to reword (he rewrites voice lines in his own words before a final voice pass; change the `say` lines in `lib.py` and run `python3 lib.py <id>`):
- **Waited all day:** "Sixty one overs he's waited." / "Survives the first." / "Seeing it like a beach ball." / "Ah." / "Sixty one overs of waiting. Two balls of batting."
- **Last ball six:** "Ten to win off two." / "Four. So, six off the last ball." / "Every backyard has called this one." / "And he's done it!" / "He will never, ever stop talking about this."
- **Backyard final:** "Sixteen to win the World Cup." / "Four, under the Hills hoist." / "Twelve to win. The crowd is the dog." / "Six! Onto the shed roof." / "Six to win it." / "Into the pool next door. He's done it!" / "World Cup won. Mum, can you get the ball?"

## How to hit a six (24 Dec 2026, draft, waiting for Michael)
`howto-hit-a-six.mp4`, 18.3 s, voiced. Michael asked for "a how to hit a six video, with AI voice". Status `draft` in `index.csv` (added by hand: `lib.py index` rewrites that file from its own list, so add the row again after running it). Don't offer it for posting until he has approved it.
- Three balls of one over, AUS v IND T20, scoreboard running on: an early loft is bowled (the game's own line, "Very early swing, missed the blade"), then the next batter hits two sixes: a lofted cover drive, then a short ball hooked over the leg side (Michael's note on the first cut: "show a different six for the 2nd one, hitting maybe a short ball over leg side"). The shot panel is left on, because it shows "Near the middle" / "Sweet spot" and "Timing: Perfect".
- **No "VOICED BY AI" box** (Michael, 24 Dec: "remove the voiced by ai black box"): `tag=False` in the spec. This video has no AI note on screen, so on TikTok it needs TikTok's own AI label (28 Dec).
- The hook uses the rig's new `aim` (scene.py, seeds.py): the bat is slid to the ball through the game's own drag input, so a short ball can be met and sent to a chosen side. `want` also takes `len>=N` / `len<=N` (where the ball pitched, metres from the batter's stumps; 7 or more is short). Finding a short ball hooked for six took 8 minutes (63 tries).
- Two marks are drawn on the footage through the `fx` beat key in `pcc_rig/short.py`: the LOFT button shown pressed on the frame the rig swings, and a gold frame on the shot panel while the ball is in the air. The closing box uses `outro_cy=1400` so it doesn't cover the panel.
- Spec and marks: `rig/days/2026-12-24-howto-six/howto.py` (`python3 howto.py`, add `s` for a contact sheet). Scenes: `rig/scenes/howto-six-{a,b,d}.json` (`c` is the straight six of the first cut).
- Voice script, for Michael to reword: "How to hit a six. Not like this." / "Way too early. Off you go, mate." / "Middle of the bat. Tap loft." / "Right on time. Six." / "Short one? Slide the bat up to it." / "Hooked for six." / "Middle. Loft. On time. That's the whole trick."
- A line spoken after a six has to be under about 1.6 s: the game goes back to the batting view 60 frames after the result.

What is staged: the match situation of each ball (score, over, who is batting). Every ball is the game's own physics with the rig's timed swing; the run out is a real late call for a run. The backyard and lane are the two story modes' own grounds. In-game names are the game's spoofed names and no overlay uses a real name.

Tried and left out: an edged four to bring up fifty (no such ball found in 400 s), and a bowling and a fielding video. The 1.1 bowling view has no empty space for the text box, so those need a layout Michael has agreed first (clips for a bowled yorker and a direct-hit run out were recorded with `bowl-v11-bowled` and `field-runout4`).

## Posting one
1. Pick a `ready` row. TikTok (Australia and NZ) first for the backyard, 99, run out and bowling ones; Instagram (mainly India) first for the six on 99, the gully one and the last-ball six. Leave at least 3 days between two library posts on one app (not on TikTok during the 29 Dec to 11 Jan test, where it's one a day at most), and don't post two voiced ones in a row.
2. Send Michael the file and caption and wait for his yes. A voiced one goes to TikTok with TikTok's own AI label on (28 Dec; Buffer `metadata.tiktok.isAiGenerated: true`).
3. Schedule it as in `WORKFLOW.md` (posting rhythm, YouTube one a day). The video link is `https://raw.githubusercontent.com/jmhay46/pcc-social/main/library/<file>`.
4. Set the row to `posted` with the Sydney date and the Buffer post ids, and add the video to `stats/style-used.csv` (format `relatable (library)`, transition `blend`, ending `none`) so the morning run's variety check sees it. `scripts/buffer_stats.py` then tags the post with the row's format by its caption.

## What the library is testing
The 23 Dec review found relatable videos are TikTok's best format and that Instagram's single best post was one too. The library is built to answer three open questions, so log each post and compare with `python3 scripts/review.py`:
1. **Does the new opening hold viewers?** Every video starts with the bowler running in and the headline complete on frame 0. Compare seconds watched with the 4 to 5 s TikTok average.
2. **Does the AI voice help?** Three videos are voiced. Compare their seconds watched and shares per 1,000 views with the text-only ones.
3. **Do named series work?** "Backyard rules" and "Gully rules" can each carry on as numbered rules if the first does well.

## Remaking or adding one
Specs are in `rig/days/2026-12-23-library/lib.py` (`python3 lib.py <id>`; add `s` for a contact sheet only). Scenes are `rig/scenes/lib-*.json`, the backyard and lane balls come from `rig/days/2026-12-23-library/rec.py`. A new game build can change what a stored ball does: `scene.py` re-checks and searches again by itself.
Keep at least 8 `ready`. New ideas only: don't remake a posted one within 60 days.

## Backyard v Saturday (29 Dec 2026, posted 29 Dec 10:00 on TikTok and Instagram)
`lib-backyard-v-saturday.mp4`, 8.0 s, no voice, made in the 29 Dec morning run (`rig/days/2026-12-29/build.py`). Split screen: top, Road to Glory's own Backyard level, a real lofted six ("SIX! Over the fence and into the pool next door", right-handed like the club batter: Michael, 29 Dec); bottom, first ball of a club T20 (scene `nets-v-saturday2`), a very late swing, BOWLED. One box on the seam: IN THE BACKYARD / SATURDAY, BALL ONE, then GOLDEN DUCK. / FELT GREAT IN / THE BACKYARD.
- Status `held`: it passed everything in the 29 Dec QA except sameness with the 28 Dec Mum video (same backyard level, then the same shed-roof six; re-cut with a pool six). Michael liked it (29 Dec) and asked for the same batting hand in both halves: done, sent back to him. Offer it for TikTok once at least two non-backyard posts have gone out after 28 Dec, with the caption in `index.csv` (not "Unbeatable in the backyard, though": the reviewer found that told the joke a third time). Then set it to `ready`.
- Staged: the two halves are different deliveries in different modes; the labels are the joke. Every ball is the game's own physics with the rig's timed swing.
