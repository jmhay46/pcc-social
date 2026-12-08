# Daily workflow

Organic posting for Pixel Cricket Club: **two posts a day**, each going to TikTok and Instagram. Times are Melbourne/Sydney.

**Nothing is ever posted until Michael says yes.** The reviewer decides which two ideas get made and whether a video passes QA; only Michael's "yes" schedules anything.

```
05:43  Stats sync (scheduled)      Buffer stats -> stats/*.csv here + Supabase social_posts
06:00  Morning run (scheduled)     review -> research -> 5 ideas -> reviewer picks 2
                                   -> make 2 videos -> reviewer QA -> captions -> commit
~08:00 Message to Michael          "2 posts ready for review", both videos attached
       Michael: "yes" (or "yes A") -> scheduled for 12:00
13:00  No reply yet?               -> ask again in the same conversation
       Michael: "yes" now          -> scheduled for 16:00
Later  "yes" after 16:00           -> next free slot: tomorrow 12:00 (or 16:00 if 12:00 is taken)
+1 h   after each post             -> stats check, noted in the day's log
```

## The morning run, step by step

Everything the run needs is in this repo; it starts with no memory of earlier days.

1. **Set up.** Attach and clone this repo (push access) and the game `jmhay46/pcc-dev` (read; `git clone --depth 1` to `/home/claude/pcc-dev`). Run `bash rig/setup.sh`. Read `learnings.md`, `reviewer-criteria.md`, `rig/README.md` and the last 7 days of `logs/`.
2. **Review what's working.** From `stats/posts.csv` and `stats/history.csv`: views, average seconds watched, comments and shares for the last 7 days, by kind of post and by platform. From Supabase (project `kyuasbeyijozgzgcllvi`, read only): new players per day from Direct and Google (`player_source`), the 24-hour change after each post (as on the dashboard's Social tab), and answers to "Where did you hear about us?" (`heard_from`). Write 3 to 5 bullet findings.
3. **Research today's cricket.** Matches today, results and moments from the last 24 to 48 hours, upcoming fixtures, what cricket fans are talking about, and any meme or TikTok/Reels format going round that could be done with gameplay. Australia, India and the UK first.
4. **Pitch 5 ideas.** Each: a one-line hook, what happens second by second, which part of the game it shows, why the audience would care, the call to action, the caption, and the music mood (fast or calm).
5. **Reviewer, stage 1.** A separate agent (the Agent tool, given only the five pitches, `reviewer-criteria.md` and `learnings.md`, not steps 2 to 4) scores the five and picks two.
6. **Make the two videos** with the rig: record real gameplay from the **dev** build, edit, and choose music with `music.pick()` so no track repeats within 14 videos (game tracks and new chiptune). Save to `videos/YYYY-MM-DD-a-<name>.mp4` and `videos/YYYY-MM-DD-b-<name>.mp4`.
7. **Reviewer, stage 2 (QA).** Run `python3 -m pcc_rig.qa` on each; the same reviewer looks at the report and the contact sheet against the QA list. Fix and re-check at most twice. A video that still fails goes to Michael marked "did not pass QA".
8. **Write it up** in `logs/YYYY-MM-DD.md`: findings, the five pitches, the scores, the two picks, captions, music used, QA results, and anything staged or not verified. Commit and push (videos too).
9. **Message Michael** (aim for 08:00): both videos attached with `SendUserFile`, their captions, one line each on why they were picked, and the QA result. Ask him to reply "yes", "yes A", "yes B" or what to change. Then schedule the 13:00 follow-up in this same conversation with `send_later`: "If Michael hasn't replied yes yet, ask him again."

## When Michael replies

- **"yes" / "yes A" / "yes B" / "yes both":** create the Buffer posts for the chosen videos (TikTok, and Instagram as a reel with share to feed, automatic publishing, video link `https://raw.githubusercontent.com/jmhay46/pcc-social/main/videos/<file>`) at the next slot: **12:00** if it's before 12, **16:00** if it's between 12 and 4, otherwise **tomorrow 12:00**. Two posts at the same slot go 10 minutes apart. Buffer org "My Organization", channels: TikTok `6b17cc315ead0a865d564f4c`, Instagram `6b17cb955ead0a865d564868`; times with the +11:00 offset (+10:00 from April to October). Record the Buffer post ids in the log, commit, and confirm to Michael with the times.
- **Changes asked for:** make them, re-run QA, show him again.
- **No reply:** nothing posts. Tomorrow's run may reuse an unposted video if it's still timely (note it in tomorrow's log).
- After a post goes out, `send_later` one hour after it to check its stats in Buffer and add them to the log.

## Weekly (Sundays, in the morning run)

- Update `learnings.md`: what worked, what didn't, with numbers. Replace old lines rather than adding.
- **Best time to post:** compare views and 24-hour player change by hour of day and day of week. Suggest new slots once there are 2+ weeks of data; Michael decides.

## Not doing

- No ads while this runs (Michael, 8 Dec), so post effects are easier to read.
- No `/tt`-style addresses. No copyrighted audio. No live-site recordings (dev build only).
