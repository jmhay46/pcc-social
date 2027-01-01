# QA review, 26 Dec 2026: B "couch" (AI voice) and C "crowd" (cover + end card)

Fresh reviewer. Cold read done first from each contact sheet and caption only, then frames at full size (`/tmp/claude-0/qa3/`), audio and the criteria/learnings.

## B: 2026-12-26-b-couch.mp4 (12.6 s, chip-261213, voiced)

**Cold read.** 0 s: Test batting view, AUS v NZ, Day 1 15:08, box "BOXING DAY. 3PM / FORTY BALLS, NO RUNS" with a VOICED BY AI tag: a slow Boxing Day session. 1.5 to 3 s: the field view, square cut, NO RUN: still nothing happening. 4 to 5 s: "YOU'VE WATCHED / EVERY SINGLE ONE", DOT BALL. 6 to 7.6 s: "YOU NIP INSIDE / FOR MORE PAV" while the bowler runs in. 8 s: BOWLED! and "AND YOU / MISSED IT". 10 to 12.6 s: it dims on the bowled frame with "BACK TO THE COUCH / FOR THE REPLAY". I'd read it as "you sit through hours of nothing, step away for a minute, and that's when the wicket falls". That's the intent, and it's the relatable cricket truth that does best on TikTok (learnings, 23 Dec). I'd smile and want to send it to the mate who always does this.

**Checks that pass:** hook (headline complete on frame 0, ball out at 1.0 s); music the whole way (no silence over 0.3 s at -45 dB; it fades at the end, last 0.5 s about -35 dB, no cut-off); music fresh, 150 bpm, bright 0.1%; layout report clean, no cuts; three real consecutive balls (55.2 to 55.5, this-over "• • • • W" adds up); names spoofed (Smyth, Grean, Fishor, Ingliss); 15:08 on the scoreboard matches "3PM"; Jersey 15 throughout; boxes centred, no hanging words; length OK; no promo (correct for B).

**Fails:**
1. **Text and voice say different things at the punchline.** The box says "AND YOU / MISSED IT"; the voice says "And that's when it happens." The punchline should be one line, said and shown. Fix in `build_b.py`: `say_after="And you missed it."` (keep the box as is). If you want to keep "that's when it happens", it has to come before the ball, not after the wicket is already on screen.
2. **Dead ending, and the promised replay never comes.** 10.6 to 12.6 s is a dimming still (2.0 s: over the 1.5 s pace rule and the 2 s slop rule). Best fix: actually show the replay: after "Back to the couch. For the replay." rerun the bowled ball (clip `bd26-pav2-b3`, from release to the stumps going, about 1 s, at normal speed) under the same box, then end. That's repeated footage with a reason and it gives the video a last laugh. Minimum fix: `outro_hold=50 -> 28`, `outro_dim=30 -> 10`, so it ends about 0.4 s after the voice line finishes.
3. **The VOICED BY AI tag drops off the last box** (12.4 s frame), though that line is voiced too. Keep the tag pinned for the whole video.
4. **Caption emoji is wrong:** 🥧 is a pie, the video is about pav. Use 🛋️ (the couch is the joke). Hashtags have no video-games tag: swap `#cricketmemes` for `#videogames`.
   New caption: `Every Boxing Day, without fail 🛋️ #cricket #boxingdaytest #ausvnz #videogames #pixelart`. YouTube title: `Every Boxing Day, without fail 🛋️`.

**Verdict: FAIL (small fixes; strongest of the two once fixed).** Gut check after fixes: yes.

## C: 2026-12-26-c-crowd.mp4 (14.9 s, chip-261222, cards)

**Cold read.** Cover: "EVERY BOXING DAY CROWD / WHICH ONE ARE YOU?" over the batting view: clear, cricket-fan in-joke. 0 s: "EVERY BOXING DAY CROWD: / THE DAD YELLING / "JUST HIT IT!"", then the batter swings early and misses (DOT BALL): funny, he tried. 3 s: "THE AUNTIE / ONLY HERE FOR LUNCH" over a forward defence, NO RUN (the boring cricket is the joke, but it's thin). 7 s: "AND THE KID / ONLY HERE FOR A SIX", then 10 s: SIX! over point, 74 m: the kid gets his wish, a real payoff. 12 s: a small "HE GOT ONE" label, then the end card "TAG YOUR CROWD / WHICH ONE ARE YOU? / pixelcricketclub.com / FREE. NO DOWNLOAD. PHONE OR LAPTOP." I'd read it as "the three people at every Boxing Day Test, and the kid's six comes off". Matches the intent. "Tag your crowd" gives a real reason to send it to someone.

**Checks that pass:** hook text on frame 0, ball out at 1.0 s; music the whole way, no silence, ends at full level on the card (no fade, but no cut-off mid-note visible in the level; fine); music fresh, 150 bpm; layout report clean, no cuts; real consecutive balls (68.3 to 69.0, "• 1 •" then dot, no run, six: 214 to 220 adds up); spoofed names (Carree, Neeser, Raye); end card allowed (Michael asked for cards); cover in Jersey 15, centred, inside the 3:4 grid crop; caption 6 words, one emoji.

**Fails:**
1. **"HE GOT ONE" is a separate floating pill** (12.0 to 13.0 s): a second box outside the dialog, on the field view (no-panel screen), small (about 60 px), and it is still on screen while the end card grows over it (12.6 s frame: "HE GOT ONE" pill and the half-faded card at once). Separate pills are fail-on-sight (13 Dec look). Fix: delete the `outro` pill; let the game's own SIX! hold about 0.8 s, then go straight to the card. If you want the line, make it the card's headline: `cta_card("HE GOT HIS SIX", "TAG YOUR CROWD. WHICH ONE ARE YOU?", ...)`, but keep "TAG YOUR CROWD" visible somewhere, it's the share hook.
2. **Two stills over 1.5 s:** 2.7 to 4.2 s (the dot ball result held under the dad box) and 6.4 to 8.1 s (the NO RUN field view held, 1.7 s, no text there). Fix: beat 1 `hold=26 -> 14`; beat 2 `hold=22 -> 10` (cut to the kid's ball as soon as NO RUN shows). That also brings the length to about 13 s, which suits a list.
3. **The auntie line is only up about 2 s** (typed on from 3.0 s, gone at the 5 s cut to the field view): borderline to read twice. Trimming beat 1 (fix 2) and starting the auntie box during ball 2's run-up rather than at the ball gives it about 2.5 s.
4. **Hashtags:** same as B, swap `#cricketmemes` for `#videogames`: `Every Boxing Day crowd has these 👀 #cricket #boxingdaytest #ausvnz #videogames #pixelart`.

**Verdict: FAIL (fixable; one structural fix, two trims).** Gut check after fixes: probably yes on the dad and the kid; the auntie stays the weak beat. Optional: "THE AUNTIE / HERE FOR THE PAV" ties it to B and to Boxing Day food, but don't use "pav" if B and C go out together (same joke twice).

## Notes for the main session / Michael (not fails)
- **Posting rhythm:** learnings (12 to 13 Dec) cap each app at 2 posts a day, 4 hours apart, because bursts got throttled. A, B and C plus today's other videos on Instagram the same day breaks that. Michael's A/B/C plan is his call, but say it: spread them (for example today, tomorrow morning, tomorrow evening) or the test mostly measures the throttle.
- **For a fair A/B/C:** both captions start "Every Boxing Day". That keeps the caption roughly constant, which is good for the test, but post them at similar times of day (06:00 to 10:00 Sydney did best on Instagram) so time doesn't decide the winner. Instagram's audience is mostly India (learnings, 15 Dec); if promoting, target AU/NZ in the ad settings.
- **Scoreboards show today's real fixture** (AUS v NZ, Day 1, made-up scores 171/4 and 214/5). Spoofed names, POV framing, no claim in the text, so it passes; but if the real Day 1 score is very different someone may comment "that's not the score". Low risk; posting after stumps makes it obviously a joke rather than a live score.
- **AI voice:** TikTok asks for its AI label on realistic AI audio; learnings say ask Michael per post. The on-screen VOICED BY AI tag is there; switch on the platform label too.
- B's build comment says the third ball was "caught at gully"; the footage (scene `bd26-pav2`) is bowled. The video's text fits what's shown; just fix the comment/log.
