# Daily workflow

Organic posting for Pixel Cricket Club. **Since 1 Jan 2027 (Michael): three videos a day, see "Three videos a day" just below.** Still fun first, no promo, no end card (learnings.md, The 18 Dec pivot). Times are Melbourne/Sydney.

**Nothing is ever posted until Michael says yes.** The reviewer decides which two ideas get made and whether a video passes QA; only Michael's "yes" schedules anything.

```
       (05:43 stats sync is OFF since 29 Dec: the morning run refreshes stats/ itself, step 2)
06:53  Morning run (scheduled)     unanswered pair from yesterday? -> send the same 2 again
                                   otherwise: review -> research -> 8 ideas -> reviewer picks 3
                                   -> make 3 videos -> reviewer QA -> captions -> commit
08:00  Ask Michael (1st)           "3 posts ready for review", all videos attached, push notification
                                   (a run that's ready early waits with send_later until 08:00)
13:00  Ask again (2nd) only if no reply (cancelled as soon as he replies)
       Michael's "yes" -> first video at the next free slot (12:00, 16:00 or 20:00, random minute),
                          second video at a free slot at least 4 h later (often 20:00, or tomorrow 12:00)
       "Free" = no other post on that app within 4 h, and at most 2 that day (see "Posting rhythm")
No reply all day                   -> nothing posts; tomorrow's run brings the same ones back
+1 h   after each post             -> stats check, noted in the day's log
```
```

## Three videos a day (Michael, 1 Jan 2027; overrides anything below that disagrees)
Michael turned the morning run back on and asked for three videos, built on what has been performing (numbers: `learnings.md`, "1 Jan review"). Wherever a step below says "one video", "two videos" or "the pair", read "the three".

**The three slots.** Pitch 8, the reviewer picks 3, one per slot:
| Slot | For | What |
|---|---|---|
| **A. Today's match, felt by a fan** | Instagram | The biggest live or just finished match, told through how fans feel about it (hope meter, doing the sums, sim it 100 times), not a list of highlights. Made to be sent to a mate |
| **B. Everyone's cricket** | TikTok first, Instagram too | Relatable or backyard, no match knowledge needed, 8 to 12 s |
| **C. Pick or debate, or another country** | Instagram; TikTok too if it's a "choose your" | A "Choose your ..." select screen, or a moment from a series Australia isn't in (India first). Not the same match as A |

- **Three is the target, not a reason to send a weak one.** If fewer than three pass, pitch again once for the empty slot. If it still fails, send what passed and say plainly which slot is missing and why. A library video can fill slot B.
- **Shape that works:** open on characters in a place (lounge room, whiteboard, select screen), with one big thing to read on it (a meter, a board, two cards) complete or moving on frame 0. One or two real balls in the middle. Back to the characters for the payoff. Reuse `rig/days/2026-12-29-six/` (whiteboard and `sim.js`), `2026-12-30-day5/` (couch and hope meter), `2026-12-30-smiths/` (`select()`, `stats()`).
- **Don't repeat a device within 7 days** (hope meter, 100 sims, select screen and so on), so the good ones stay fresh.
- **Country spread for three:** at most 2 of the 3 on one country. A live Australian Test may take slot A even if the last posts were Australian.
- **Posting:** Instagram up to 3 a day (was 2), still at least 4 h apart, counting Let's Play and hand posts. TikTok still 1 a day, YouTube still 1. Slot A goes first, because it dates. What doesn't fit goes tomorrow, or Michael says otherwise.
- **Instagram captions:** a first line that works alone, one or two short lines of real facts or the joke, one question or "tag the mate who ...", then 5 hashtags. TikTok captions stay to one or two lines.
- **Freshness:** check the live score again just before sending, and before scheduling. If a match video has gone stale, say so.
- **Time:** make the three side by side. At 08:00 send whatever has passed; send the rest as soon as it's done, by 09:00.

## Font rule (Michael, 21 Dec)
**Always Jersey 15, the game's font, for every video, image, thumbnail and cover.** File: `rig/fonts/jersey15.woff2`. All the text helpers in `rig/pcc_rig/edit.py` use it; never load another font.

## The per-app plan and two-week test (Michael, 28 Dec; overrides anything below that disagrees)
From the 28 Dec review (project doc `claude/tiktok-youtube-review-28-dec.md`). Rules apply from now; the test counts posts from 29 Dec to 11 Jan (Sydney).

**(Now three a day, see above.)** Decide the app before the idea; a video no longer goes to all three by default.

| App | Who | What goes there | What doesn't |
|---|---|---|---|
| **TikTok** | Australia and NZ | Relatable cricket truths and backyard videos, 8 to 12 s. **At most 1 a day**, counting hand posts. Since 1 Jan a "Choose your ..." video is allowed too | Match highlights, recaps, predictions, launch or feature posts, full Let's Play episodes |
| **Instagram** | Mainly India, then Australia | As before: recaps, highlights, recreated moments, the best relatable ones, Let's Play | |
| **YouTube Shorts** | India, and people searching | Gully and India videos, posted **the same day** they're made. Let's Play episodes are worth trying (vertical, under 3 minutes) | Leftovers from days ago |

- **Filling TikTok.** If today's new video isn't a TikTok one, offer a `ready` library video for TikTok beside it, backyard ones first. During the test the "3 days between library posts" gap doesn't apply on TikTok; two voiced ones in a row still isn't allowed. Michael hasn't reviewed the library, so send the file and wait for his yes each time. No good candidate means no TikTok post that day.
- **A different first frame.** Don't open on the batting view with the DRIVE and LOFT buttons. Open on a character, the backyard, the crowd or the payoff, with the headline complete on frame 0 and something moving at once. Tools: `rig/days/2026-12-26/comp.py` and `crowd_chars.py` (the game's own characters; `build_r2.py` is an example). The "ball released inside 2 s" check is only for videos that do open on a ball. Library videos made before this can go out as they are.
- **YouTube titles are for search**, not the caption: say what it is in words a fan would type, e.g. `Gully cricket rules in a pixel cricket game 🏏`. True to the video, under 100 characters, no hashtags. Still one Short per rolling 24 hours (24 h 15 apart); if the slot is taken, tell Michael what's in it and don't move it without his yes.
- **AI voice on TikTok:** switch on TikTok's own AI label for every voiced video (Buffer `metadata.tiktok.isAiGenerated: true`). TikTok requires it for realistic AI audio.
- **Country spread:** a TikTok relatable or backyard video with no team or match in it counts as `universal`.
- **Don't chase web "rules"** such as 70% completion or "followers see it first": TikTok hasn't confirmed either.
- **Check the test** in the first morning run on or after 13 Jan (stats lag up to 48 h), from posts dated 29 Dec to 11 Jan. TikTok passes at a median of 600+ views and 7 s+ watched; YouTube at a median of 300+ views. Give Michael the numbers and ask what next. If one misses, suggest going back to copies only on that app.

## The 18 Dec pivot (overrides anything below that disagrees)
- Make **one** video, not two. Pitch 5, the reviewer picks the single best, or none: if nothing is clearly good, message Michael "nothing worth posting today" with the pitches, offer one `ready` video from `library/` (the best fit for the day's app, see 23 Dec below), and stop.
- Default format for Instagram (not TikTok, see 28 Dec): **"Missed last night's game?"**, a recap of a real match from the last 24 h told through 3 to 5 key moments recreated in the game (real scores, overs and figures on the scoreboard; one scene per moment). Otherwise something funny or relatable a cricket fan would share. The game is the medium, never the message.
- **No end card and no on-screen call to action.** End on the story's last beat, at most a plain closing line (e.g. "STUMPS: 342/9 / NORTJE 6 FOR 75") over the dimmed last frame. Example: `rig/days/2026-12-18/edit_c.py`.
- Captions: no "play now", no web address on screen; the bio has the link.

## 23 Dec: per-app aims, the short builder and the backup library (adds to the 18 Dec pivot)
From the review of all 117 posts (`learnings.md`, "23 Dec review"; `python3 scripts/review.py` prints the tables).
- **Aim each video at the app it suits.** TikTok (Australia and NZ): relatable cricket truths and backyard videos; match recaps get no comments or shares there, so a recap can skip TikTok. Instagram (mainly India): recaps and recreated moments, plus any relatable video. YouTube Shorts: see 28 Dec above.
- **Step 2 uses `python3 scripts/review.py 14`** (last 14 days by format and app: views, seconds watched, share of the video watched, shares per 1,000 views). New posts need a `format` in `stats/posts.csv` (relatable, recreated, recap, launch, prediction, banter, challenge); the sync guesses it, correct it by hand if wrong.
- **Build with `pcc_rig.short`** (one small spec per video, see `rig/README.md`): the bowler is already running in on frame 0, the headline is complete on frame 0, the ball is released inside 2 s. `qa.py` fails a video that breaks this. Tell each story in two or three balls; split a story into one scene per ball with `thisOver` and `bowlerFig` pinned so the scoreboard runs on (a two-ball scene can take 8 minutes to find, two one-ball scenes about 2 minutes each).
- **Write for a send.** Shares run at about 1 per 1,000 views. The caption should name who to send it to ("Send this to your number 11"), and the video should be one a fan would forward to one particular mate.
- **The backup library (`library/`, see its README).** Evergreen videos (Michael hasn't reviewed them yet), not deleted by the 7-day clean-up. Use one when the reviewer says "nothing worth posting today", when a pair goes unanswered for two days, or when Michael asks for one. Ask him first as usual (send the file and caption); after it posts, set its row in `library/index.csv` to `posted` with the date and Buffer ids. Top the library back up to at least 8 `ready` videos in a quiet week, on new ideas (never remake a posted one within 60 days).
- **AI voice.** `pcc_rig.voice` is the Let's Play narrator. A voiced short carries the fixed "VOICED BY AI" tag, keeps music soft and constant under the voice, and its box text is the subtitle. Voice is a test until the library's three voiced videos have results: compare their seconds watched and shares per 1,000 views with the text-only ones before making more.

## The morning run, step by step

Everything the run needs is in this repo; it starts with no memory of earlier days.

0. **Yesterday's pair first.** (Logs written from Project chats outside the morning run also have a Status line; only `waiting for Michael` on a morning-run log means an unanswered pair.) Read the newest earlier log. If its `Status:` line says `waiting for Michael` (he never replied), don't make new videos today: run QA again on the same two (they're still in `videos/`), refresh their captions only if something in them is now out of date, write today's log with `Status: waiting for Michael` and a note that these are yesterday's pair, and go straight to step 9. Michael doesn't ignore posts he dislikes; he says so.
1. **Set up.** Attach and clone this repo (push access) and the game `jmhay46/pcc-dev` (read; `git clone --depth 1` to `/home/claude/pcc-dev`). Run `bash rig/setup.sh`. Read `learnings.md`, `reviewer-criteria.md`, `rig/README.md` and the last 7 days of `logs/`.
2. **Review what's working.** First refresh the stats (the sync is off): Buffer `list_posts` with status sent, `includeMetrics` true, newest first, the last 100; save the answer to a file and run `python3 scripts/buffer_stats.py <file>`; commit. If Buffer fails, carry on with the old stats and say so. Then from `stats/posts.csv` and `stats/history.csv`: views, average seconds watched, comments and shares for the last 7 days, by kind of post and by platform. From Supabase (project `kyuasbeyijozgzgcllvi`, read only): new players per day from Direct and Google (`player_source`), the 24-hour change after each post (as on the dashboard's Social tab), and answers to "Where did you hear about us?" (`heard_from`). Write 3 to 5 bullet findings.
3. **Research today's cricket, worldwide (Michael, 11 Dec: too much Australia).** Start from a full fixtures list (every international series and the big franchise leagues on now), not from Australian news. Write one line for **every** series live in the last 48 hours or starting in the next 3 days, whichever country: results and moments, what fans in that country are talking about, and any meme or TikTok/Reels format going round that could be done with gameplay. Search each series separately (local outlets help: BBC/Sky for England, Cricbuzz/Indian Express for India, SuperSport/News24 for South Africa, Stuff for NZ). See `calendar.md` for what's coming up. The audience is Australia, India, England, South Africa, Pakistan, Sri Lanka, NZ and the Caribbean. A slight Australian lean is fine (it's home, and summer), but Australia shouldn't crowd everything else out.
4. **Pitch 5 ideas.** Spread them over different formats (`style.FORMATS`: question, challenge, relatable fail, explainer, single take, split screen, POV text, countdown, story moment, feature reveal...), and none in the same format as either of the last two videos (`stats/style-used.csv`).
   - **Spread the countries.** At most 2 of the 5 pitches about any one series or country, and at least 2 that aren't about Australia (another series, or no country at all: a universal cricket moment any fan gets). Look at the last 4 posts' focus (each log's `Focus:` line): if 3 or more were about Australia, today's picks shouldn't be. Roughly: Australia up to about a third of posts, the rest spread around.
   - **Use legends and famous moments.** When today's news is mostly one country, at least one pitch recreates a famous moment from another nation (list in `calendar.md`), not the same few Australian ones.
   - **Match the footage to the story.** Use the game's teams for the series the pitch is about where the game has them (England v South Africa, India v Sri Lanka...), not Australia v New Zealand by default. For a universal moment, vary the teams. Hashtags follow the series (`#savseng`, `#indvsl`...), not `#ausvnz` by habit.
   - Each: a one-line hook, what happens second by second, **what the viewer will think at each beat** (and, for a question post, why the answer is genuinely open when it's asked), which part of the game it shows, why the audience would care, the call to action, the caption, and the music mood (fast or calm).
5. **Reviewer, stage 1 (ideas).** A separate agent (the Agent tool, given only the five pitches, `reviewer-criteria.md` and `learnings.md`, not steps 2 to 4) scores the five on all nine criteria, writes "a viewer would read this as ..." for each, and picks two. It rejects by default: see the reject rules in `reviewer-criteria.md`. If fewer than two pass, pitch again rather than lowering the bar.
5b. **Second-by-second scripts, then script review (Michael, 10 Dec).** Before recording anything, write a full script for each pick in `rig/days/YYYY-MM-DD/scripts.md`: one line per second (0-1 s, 1-2 s, ...) giving what's on screen, the exact on-screen text, what the viewer thinks, and which clip or take it needs; plus the one-sentence story (setup, turn, payoff), the ending and the caption. A **fresh** reviewer agent (given only the scripts, `reviewer-criteria.md` and `learnings.md`) passes or rejects each script on the script checks in `reviewer-criteria.md` (narrative, pace, hook, cohesion). Fix and re-review at most twice; a script that still fails is dropped and the next-best pitch is scripted instead. Only then record, and record to the script.
   - **Record each gameplay beat as a moment (Michael, 11 Dec: jump straight to the moment, don't sim or play until it happens).** For every beat in the script, write a spec in `rig/scenes/` (copy a ready-made one: situation, sides for the series in the pitch, who's batting on what, and what each ball must do) and run `cd rig && python3 -m pcc_rig.scene scenes/<id>.json`. It sets the match up directly, finds the ball in under a minute or so, records it drawn and checks the take. `python3 -m pcc_rig.scene --list` first: a stored moment is recorded straight away. See `rig/README.md`. Only for things a moment can't set up (story cutscenes, career screens, bowling as the player) fall back to `seeds.py` and the older searches.
   - Only swing/tap timing is automated; the seed picks which of the game's own possible balls is bowled, and the game's physics decide the result. Say in the log which programme each clip came from.
   - If the search can't find a ball the script needs (scene.py gives up after 80 tries, about 3 minutes), the game probably can't produce it from that situation: change the script and have it re-reviewed rather than forcing it, and say so in the log.
6. **Make the two videos** with the rig: record real gameplay from the **dev** build, edit, and choose music with `music.pick()` so no track repeats within 14 videos (game tracks and new chiptune). Save to `videos/YYYY-MM-DD-a-<name>.mp4` and `videos/YYYY-MM-DD-b-<name>.mp4`.
   - **The look (Michael, 13 Dec, after rejecting v3 to v8 the same day): copy `rig/examples/template_v9.py`.** Full-size footage, no border. One pixel dialog box (`edit.dialog`) that opens once, steps to each new size and types its text on, placed only in measured empty space (batting view grass y 1400; nothing on field view, Tour screens or the store, where the game's own text reads). For a recreated moment, a fixed HIGHLIGHTS tag (`edit.panel`, ink with gold text) with the real match and date (Michael, 27 Dec: call them highlights, never "flashback"). 8-frame soft blend between clips. One accent colour per side. Ending: `edit.cta_card` (headline, call to action, the web address big, FREE. NO DOWNLOAD. PHONE OR LAPTOP.). Upbeat chiptune 150+ bpm, never chill. **Never** stacked pills, pop-ins, wipes, pixel dissolves, a frame, or the old `endcard.py` card. Overlays use real player names; in-game names stay spoofed.
   - All text centred on the frame (`E.W / 2`). Choose line breaks with `"\n"` where a balanced wrap would split a phrase. Log format, accent and music to `stats/style-used.csv` (transition `blend`, ending `cta` or `none`).
   - **For Instagram, prefer recreated real moments; for TikTok, relatable and backyard** (28 Dec). At most one launch/feature/update video a week.
   - **No smash cuts:** each delivery runs on continuously from the shot to its result; if it's too long, speed up the middle with `style.ramp(clip, a, b, frames)` instead of cutting. `render()` flags any jump inside a clip and QA fails it.
   - Before rendering, look at an `E.sheet()` preview yourself: centring, hanging words, overlaps. `render()` prints `layout OK` or the problems.
   - Record both videos side by side (two processes) to save time. Save the day's record/edit scripts in `rig/days/YYYY-MM-DD/`.
7. **Reviewer, stage 2 (finished video QA).** Run `python3 -m pcc_rig.qa` on each (it fails any text that is off-centre, too wide or outside the safe area, from the render's `-layout.json`). Then a **fresh** agent does the cold read: given only the contact sheet and caption (not the pitch, script or notes) it says what a first-time viewer would understand beat by beat; it must match the script. Then it checks the rest of the QA list, including the script-match, narrative and pace checks. It rejects by default. Fix and re-check at most twice. A video that still fails is not sent as a candidate: it goes to Michael only as "did not pass QA" with the reasons, or is dropped.
8. **Write it up** in `logs/YYYY-MM-DD.md`, starting with a `Status:` line (`waiting for Michael`, then `scheduled 12:00` / `16:00` / `20:00`, or `changes asked` once he replies) and a `Focus:` line (the country or series each of the two picks is about, or `universal`): findings, the five pitches, the scores, the two picks, captions, music used, QA results, and anything staged or not verified. Commit and push (videos too).
9. **Message Michael at 08:00** (not before: if the pair is ready early, `send_later` back into the conversation at 08:00), then push-notify him: both videos attached with `SendUserFile`, their captions, one line each on why they were picked, and the QA result. Ask him to reply "yes", "yes A", "yes B" or what to change. Then schedule the 13:00 follow-up in this same conversation with `send_later`: "If Michael hasn't replied yet, ask him again." Write its trigger id in the log (`13:00 ask: trig_...`). That's the second and last ask of the day, and it's only for when he hasn't replied.

**How long it takes:** the timed test run on 8 Dec took about 20 minutes end to end (12 of them making the two videos side by side). Scripts and script review add about 5 minutes and save re-recording. Aim to message Michael within 40 minutes of starting.

## When Michael replies

- **First, whatever he says, cancel the 13:00 ask** (`delete_trigger` with the id in the day's log; Michael, 9 Dec: once he has replied there is no second ask). If the 13:00 reminder ever fires after he has replied, it does nothing: no message, no notification.

- **Audience by app (Michael, 15 Dec):** TikTok is mainly Australia/NZ, Instagram mainly India (some Australia, England, others). When proposing times, say which app each video suits; the same video can go to the two apps at different times (15 Dec: swings video on TikTok straight away, Instagram 16:00).
- **Posting rhythm (13 Dec, from the 12 Dec results: 7 TikTok posts in 5 hours, all but one got under 230 views).** Before picking a time, `list_posts` in Buffer for everything sent or scheduled from yesterday to tomorrow, including posts made by hand or from Michael's other chats. Per app: **at most 3 posts a day on Instagram (since 1 Jan), 1 on TikTok (since 28 Dec), and at least 4 hours between any two.** YouTube: **at most 1 Short a day** counted by the channel's Chicago day (Sydney 17:00 to 17:00 next day); if that day already has one, put the YouTube copy on the next free day (Buffer allows 10 scheduled posts, so check the count) or skip it and say so. Buffer `error` posts from YouTube's daily limit: tell Michael, don't retry them the same day.
- **"yes" / "yes A" / "yes B" / "yes both":** create the Buffer posts for the chosen videos, on the apps each was picked for (TikTok, with `isAiGenerated` true if voiced; Instagram as a reel with share to feed; and YouTube as a Short only, never a regular video: `metadata.youtube` type `short` (never `regularVideo`; if a video isn't vertical or is over 3 minutes, skip YouTube for it), `title` = a search title (28 Dec), `categoryId` `20` (Gaming), `madeForKids` false, the full caption with hashtags as the text. Automatic publishing on all three, video link `https://raw.githubusercontent.com/jmhay46/pcc-social/main/videos/<file>`) at the next slot after his reply: **12:00** if before noon, **16:00** if between 12 and 4, **20:00** if between 4 and 8, otherwise **tomorrow 12:00**. **Not on the dot (Michael, 10 Dec):** each day, pick a random minute in the slot's window, 9 minutes before to 7 minutes after (12:00 slot = any time 11:51 to 12:07; 16:00 = 15:51 to 16:07; 20:00 = 19:51 to 20:07), e.g. `python3 -c "import random;print(random.randint(-9,7))"`, and use a different minute from the last few days' posts (check the logs). If the picked time is under 5 minutes from now, pick again later in the window. Each video goes only to the apps it was picked for (28 Dec), at that time (YouTube per the rhythm rule above). **A second video goes at the next free slot at least 4 hours after the first, never 10 minutes later.** Record the exact times in the log. Buffer org "My Organization", channels: TikTok `6b17cc315ead0a865d564f4c`, Instagram `6b17cb955ead0a865d564868`, YouTube `6b1a82965ead0a865d7f7b2a` (the free plan allows 10 scheduled posts, so a pair uses 6); times with the +11:00 offset (+10:00 from April to October). Update the log's `Status:` line and record the Buffer post ids, commit, and confirm to Michael with the times.
- **"No" / he doesn't like one or both:** ask what he'd change or whether to make something new, then do that and show him again. Turn anything he says about style into a line in `learnings.md` and, if it's checkable, a QA item in `reviewer-criteria.md`.
- **Changes asked for:** make them, re-run QA, show him again.
- **No reply all day:** nothing posts, and the log stays `Status: waiting for Michael`. Tomorrow's run brings the same two back instead of making new ones (step 0).
- After a post goes out, `send_later` one hour after it to check its stats in Buffer and add them to the log.

## Weekly (Sundays, in the morning run)

- Update `learnings.md`: what worked, what didn't, with numbers. Replace old lines rather than adding.
- **Best time to post:** compare views and 24-hour player change by hour of day and day of week. Suggest new slots once there are 2+ weeks of data; Michael decides.

## Not doing

- No ads while this runs (Michael, 8 Dec), so post effects are easier to read.
- **No real player names in anything paid (Michael, 27 Dec):** an ad, a boosted post or a paid creator post never shows, says or tags a real cricketer's name, or uses it in the caption or hashtags. Ordinary posts can still use real names in overlays. So before Michael boosts a post, check it has none; if it does, make a version without them.
- No `/tt`-style addresses. No copyrighted audio. No live-site recordings (dev build only).
