# Daily workflow

Organic posting for Pixel Cricket Club: **two posts a day**, each going to TikTok and Instagram. Times are Melbourne/Sydney.

```
05:43  Stats sync (scheduled)      Buffer stats -> stats/*.csv here + Supabase social_posts
07:00  Morning run (scheduled)     review -> research -> 5 ideas -> reviewer picks 2
                                   -> make 2 videos -> reviewer QA -> captions -> commit
~08:00 Notification to Michael     "2 posts ready for review"
       Michael replies             -> schedule both for 12:00
13:00  No reply yet?               -> reminder; a reply now schedules for 16:00
16:00  Still no reply              -> nothing posts; the two are held over to tomorrow
+1 h   after each post             -> stats check, noted in the day's log
```

## The morning run, step by step

Everything the run needs is in this repo; it starts with no memory of earlier days.

1. **Set up.** Clone this repo (and the game: `jmhay46/pcc-main` for the live build). Read `learnings.md`, `reviewer-criteria.md` and the last 7 days of `logs/`.
2. **Review what's working.** From `stats/posts.csv` and `stats/history.csv`: views, average seconds watched, comments and shares for the last 7 days, by kind of post and by platform. From Supabase (project `kyuasbeyijozgzgcllvi`): new players per day from Direct and Google (`player_source`), and the 24-hour change after each post (as on the dashboard's Social tab), and answers to "Where did you hear about us?" (`heard_from`). Write 3 to 5 bullet findings.
3. **Research today's cricket.** Matches today, results and moments from the last 24 to 48 hours, upcoming fixtures, what cricket fans are talking about, and any meme or TikTok/Reels format going round that could be done with gameplay. Australia, India and the UK first.
4. **Pitch 5 ideas.** Each: a one-line hook, what happens second by second, which part of the game it shows, why the audience would care, the call to action, and the caption.
5. **Reviewer, stage 1.** A separate agent that hasn't seen steps 2 to 4 scores the five against `reviewer-criteria.md` and picks two.
6. **Make the two videos** with the rig (`rig/`): record real gameplay from the live build, edit, add our chiptune. Save to `videos/YYYY-MM-DD-a-name.mp4` and `...-b-name.mp4`.
7. **Reviewer, stage 2 (QA).** The same reviewer checks each finished video against the QA list. Fix and re-check at most twice.
8. **Write it up** in `logs/YYYY-MM-DD.md`: findings, the five pitches, the scores, the two picks, captions, QA results, and anything staged or not verified. Commit and push.
9. **Notify Michael** with both videos attached, their captions and one line each on why they were picked. Ask: post both, post one, or change something.

## After Michael replies

- **"Yes" / "post both" / "post A":** create the Buffer posts (TikTok and Instagram reel, automatic publishing, video link `https://raw.githubusercontent.com/jmhay46/pcc-social/main/videos/<file>`) at the next slot: **12:00** if it's before 12, **16:00** if it's between 12 and 4. Two posts at the same slot go 10 minutes apart. Record the Buffer post ids in the log.
- **Changes asked for:** make them, re-run QA, show him again.
- **No reply by 16:00:** nothing posts. Tomorrow's run may reuse them if they're still timely.
- One hour after each post goes out: check its stats in Buffer and add them to the log.

## Weekly (Sundays, in the morning run)

- Update `learnings.md`: what worked, what didn't, with numbers. Replace old lines rather than adding.
- **Best time to post:** compare views and 24-hour player change by hour of day and day of week. Suggest new slots once there are 2+ weeks of data; Michael decides.

## Not doing

- No ads while this runs (Michael, 8 Dec), so post effects are easier to read.
- No `/tt`-style addresses. No copyrighted audio.
