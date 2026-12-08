# pcc-social

Organic TikTok and Instagram posting for Pixel Cricket Club (pixelcricketclub.com).

This repo is public so Buffer can fetch the videos. Keep it free of secrets, keys, emails and player data.

## Daily loop

1. **Research**: cricket news, fixtures and current TikTok/Reels trends. Read `learnings.md` and the last few logs.
2. **Pitch**: five ideas, each with a hook (payoff in the first 2 seconds), the gameplay needed and the call to action.
3. **Review**: a separate reviewer scores the five against `reviewer-criteria.md` and ranks them.
4. **Pick**: Michael chooses one.
5. **Make**: real gameplay from the current build, our own chiptune music only.
6. **Schedule**: video uploaded as a release asset here, then posted through Buffer to TikTok and Instagram (automatic publishing), at a Sydney/Melbourne time.
7. **Track**: stats at about 1 hour, 24 hours and 7 days, written into that day's log.
8. **Learn**: lessons go into `learnings.md`, which the next day's research reads.

## Layout

- `learnings.md`: what works and what doesn't, kept short and current.
- `reviewer-criteria.md`: how ideas are scored.
- `logs/YYYY-MM-DD.md`: one file per day: research, pitches, scores, pick, post details, results.
- Videos are **release assets** (one release per post, tag `post-YYYY-MM-DD`), not committed files, so deleting them leaves no history behind.
- `.github/workflows/cleanup.yml`: daily, deletes releases older than 7 days. Logs are kept.

## Buffer

- Organisation: My Organization (free plan: 3 channels, 10 queued posts per channel).
- Channels: TikTok `pixelcricketclub`, Instagram `pixelcricketclub` (business).
- Times are Australia/Sydney (same as Melbourne).
