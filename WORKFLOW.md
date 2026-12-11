# Daily workflow

Organic posting for Pixel Cricket Club: **two posts a day**, each going to TikTok, Instagram and YouTube Shorts (YouTube added 10 Dec). Times are Melbourne/Sydney.

**Nothing is ever posted until Michael says yes.** The reviewer decides which two ideas get made and whether a video passes QA; only Michael's "yes" schedules anything.

```
05:43  Stats sync (scheduled)      Buffer stats -> stats/*.csv here + Supabase social_posts
06:53  Morning run (scheduled)     unanswered pair from yesterday? -> send the same 2 again
                                   otherwise: review -> research -> 5 ideas -> reviewer picks 2
                                   -> make 2 videos -> reviewer QA -> captions -> commit
08:00  Ask Michael (1st)           "2 posts ready for review", both videos attached, push notification
                                   (a run that's ready early waits with send_later until 08:00)
13:00  Ask again (2nd) only if no reply (cancelled as soon as he replies)
       Michael's "yes" before 12:00 -> posts at a random time 11:51-12:07
                       12:00-16:00 -> posts at 15:51-16:07
                       after 16:00 -> posts at 19:51-20:07
                       after 20:00 -> posts tomorrow 12:00 (tomorrow's run then makes new ones)
No reply all day                   -> nothing posts; tomorrow's run brings the same 2 back
+1 h   after each post             -> stats check, noted in the day's log
```
```

## The morning run, step by step

Everything the run needs is in this repo; it starts with no memory of earlier days.

0. **Yesterday's pair first.** Read the newest earlier log. If its `Status:` line says `waiting for Michael` (he never replied), don't make new videos today: run QA again on the same two (they're still in `videos/`), refresh their captions only if something in them is now out of date, write today's log with `Status: waiting for Michael` and a note that these are yesterday's pair, and go straight to step 9. Michael doesn't ignore posts he dislikes; he says so.
1. **Set up.** Attach and clone this repo (push access) and the game `jmhay46/pcc-dev` (read; `git clone --depth 1` to `/home/claude/pcc-dev`). Run `bash rig/setup.sh`. Read `learnings.md`, `reviewer-criteria.md`, `rig/README.md` and the last 7 days of `logs/`.
2. **Review what's working.** From `stats/posts.csv` and `stats/history.csv`: views, average seconds watched, comments and shares for the last 7 days, by kind of post and by platform. From Supabase (project `kyuasbeyijozgzgcllvi`, read only): new players per day from Direct and Google (`player_source`), the 24-hour change after each post (as on the dashboard's Social tab), and answers to "Where did you hear about us?" (`heard_from`). Write 3 to 5 bullet findings.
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
   - All text centred on the frame (`E.W / 2`); `caption()` and `pill()` already wrap to the width that clears the TikTok buttons. Choose line breaks with `"\n"` where a balanced wrap would split a phrase.
   - **Vary the look:** `style.pick(video, fmt)` chooses the transition (pixel, push, rise, iris, blinds, or a cut between deliveries) and the ending (full end card, short stamp, web-address ribbon, or none) so neither repeats the last two videos, and logs them to `stats/style-used.csv`. Don't reuse the last video's structure with new footage.
   - **No smash cuts:** each delivery runs on continuously from the shot to its result; if it's too long, speed up the middle with `style.ramp(clip, a, b, frames)` instead of cutting. `render()` flags any jump inside a clip and QA fails it.
   - Before rendering, look at an `E.sheet()` preview yourself: centring, hanging words, overlaps. `render()` prints `layout OK` or the problems.
   - Record both videos side by side (two processes) to save time. Save the day's record/edit scripts in `rig/days/YYYY-MM-DD/`.
7. **Reviewer, stage 2 (finished video QA).** Run `python3 -m pcc_rig.qa` on each (it fails any text that is off-centre, too wide or outside the safe area, from the render's `-layout.json`). Then a **fresh** agent does the cold read: given only the contact sheet and caption (not the pitch, script or notes) it says what a first-time viewer would understand beat by beat; it must match the script. Then it checks the rest of the QA list, including the script-match, narrative and pace checks. It rejects by default. Fix and re-check at most twice. A video that still fails is not sent as a candidate: it goes to Michael only as "did not pass QA" with the reasons, or is dropped.
8. **Write it up** in `logs/YYYY-MM-DD.md`, starting with a `Status:` line (`waiting for Michael`, then `scheduled 12:00` / `16:00` / `20:00`, or `changes asked` once he replies) and a `Focus:` line (the country or series each of the two picks is about, or `universal`): findings, the five pitches, the scores, the two picks, captions, music used, QA results, and anything staged or not verified. Commit and push (videos too).
9. **Message Michael at 08:00** (not before: if the pair is ready early, `send_later` back into the conversation at 08:00), then push-notify him: both videos attached with `SendUserFile`, their captions, one line each on why they were picked, and the QA result. Ask him to reply "yes", "yes A", "yes B" or what to change. Then schedule the 13:00 follow-up in this same conversation with `send_later`: "If Michael hasn't replied yet, ask him again." Write its trigger id in the log (`13:00 ask: trig_...`). That's the second and last ask of the day, and it's only for when he hasn't replied.

**How long it takes:** the timed test run on 8 Dec took about 20 minutes end to end (12 of them making the two videos side by side). Scripts and script review add about 5 minutes and save re-recording. Aim to message Michael within 40 minutes of starting.

## When Michael replies

- **First, whatever he says, cancel the 13:00 ask** (`delete_trigger` with the id in the day's log; Michael, 9 Dec: once he has replied there is no second ask). If the 13:00 reminder ever fires after he has replied, it does nothing: no message, no notification.

- **"yes" / "yes A" / "yes B" / "yes both":** create the Buffer posts for the chosen videos (TikTok; Instagram as a reel with share to feed; and YouTube as a Short only, never a regular video: `metadata.youtube` type `short` (never `regularVideo`; if a video isn't vertical or is over 3 minutes, skip YouTube for it), `title` = the caption's words and emoji with no hashtags, `categoryId` `20` (Gaming), `madeForKids` false, the full caption with hashtags as the text. Automatic publishing on all three, video link `https://raw.githubusercontent.com/jmhay46/pcc-social/main/videos/<file>`) at the next slot after his reply: **12:00** if before noon, **16:00** if between 12 and 4, **20:00** if between 4 and 8, otherwise **tomorrow 12:00**. **Not on the dot (Michael, 10 Dec):** each day, pick a random minute in the slot's window, 9 minutes before to 7 minutes after (12:00 slot = any time 11:51 to 12:07; 16:00 = 15:51 to 16:07; 20:00 = 19:51 to 20:07), e.g. `python3 -c "import random;print(random.randint(-9,7))"`, and use a different minute from the last few days' posts (check the logs). If the picked time is under 5 minutes from now, pick again later in the window. Each video goes to all three channels at that same time; a second video at the same slot goes 10 minutes after the first. Record the exact times in the log. Buffer org "My Organization", channels: TikTok `6b17cc315ead0a865d564f4c`, Instagram `6b17cb955ead0a865d564868`, YouTube `6b1a82965ead0a865d7f7b2a` (the free plan allows 10 scheduled posts, so a pair uses 6); times with the +11:00 offset (+10:00 from April to October). Update the log's `Status:` line and record the Buffer post ids, commit, and confirm to Michael with the times.
- **"No" / he doesn't like one or both:** ask what he'd change or whether to make something new, then do that and show him again. Turn anything he says about style into a line in `learnings.md` and, if it's checkable, a QA item in `reviewer-criteria.md`.
- **Changes asked for:** make them, re-run QA, show him again.
- **No reply all day:** nothing posts, and the log stays `Status: waiting for Michael`. Tomorrow's run brings the same two back instead of making new ones (step 0).
- After a post goes out, `send_later` one hour after it to check its stats in Buffer and add them to the log.

## Weekly (Sundays, in the morning run)

- Update `learnings.md`: what worked, what didn't, with numbers. Replace old lines rather than adding.
- **Best time to post:** compare views and 24-hour player change by hour of day and day of week. Suggest new slots once there are 2+ weeks of data; Michael decides.

## Not doing

- No ads while this runs (Michael, 8 Dec), so post effects are easier to read.
- No `/tt`-style addresses. No copyrighted audio. No live-site recordings (dev build only).
