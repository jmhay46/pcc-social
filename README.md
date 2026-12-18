# pcc-social

Organic TikTok and Instagram posting for Pixel Cricket Club (pixelcricketclub.com).

This repo is public so Buffer can fetch the videos. Keep it free of secrets, keys, emails and player data.

## Daily loop

Full detail in `WORKFLOW.md`; the recording and editing tools are in `rig/` (see `rig/README.md`); the reviewer's checklist and caption format are in `reviewer-criteria.md`.

1. **Research**: cricket news, fixtures and current TikTok/Reels trends. Read `learnings.md` and the last few logs.
2. **Pitch**: five ideas, each with a hook (payoff in the first 2 seconds), the gameplay needed and the call to action.
3. **Review**: a separate reviewer scores the five against `reviewer-criteria.md` and ranks them.
4. **Pick**: Michael chooses one.
5. **Make**: real gameplay from the current build, our own chiptune music only.
6. **Schedule**: video committed to `videos/` here, then posted through Buffer to TikTok and Instagram (automatic publishing) using its raw link, at a Sydney/Melbourne time.
7. **Track**: stats at about 1 hour, 24 hours and 7 days, written into that day's log.
8. **Learn**: lessons go into `learnings.md`, which the next day's research reads.

## Layout

- `learnings.md`: what works and what doesn't, kept short and current.
- `stats/posts.csv`: every post with its latest Buffer numbers and our kind tag (edit the tag by hand if it's wrong). `stats/history.csv`: one row per post per daily sync, to see growth. Made by `scripts/buffer_stats.py`.
- `reviewer-criteria.md`: how ideas are scored.
- `logs/YYYY-MM-DD.md`: one file per day: research, pitches, scores, pick, post details, results.
- `videos/YYYY-MM-DD-name.mp4`: the date prefix drives cleanup. Link for Buffer: `https://raw.githubusercontent.com/jmhay46/pcc-social/main/videos/<file>`.
- `.github/workflows/cleanup.yml`: daily about 3am Sydney, deletes videos older than 7 days, then squashes history to one commit (force-push) so deleted videos don't linger. Logs and learnings stay as files; their edit history does not. After a squash, re-clone or `git fetch && git reset --hard origin/main` before committing.
- Don't delete a video while its Buffer post is still waiting to publish: schedule no more than 6 days ahead.

## Buffer

- Organisation: My Organization (free plan: 3 channels, 10 queued posts per channel).
- Channels: TikTok `pixelcricketclub`, Instagram `pixelcricketclub` (business).
- Times are Australia/Sydney (same as Melbourne).
