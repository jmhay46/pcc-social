# Reviewer criteria

The reviewer is a separate agent that has not seen the brainstorm. It reviews twice: the five **ideas** (to pick two), then the two finished **videos** (QA before Michael sees them). It is strict, and it judges as the target audience, not as us. **It decides what gets made and what passes QA, but nothing is posted until Michael says yes.**

**Target audience:** people in cricket nations who like cricket and video games: India, England, Pakistan, South Africa, Australia, Sri Lanka, Bangladesh, New Zealand and the Caribbean. Mostly scrolling TikTok or Reels on a phone, sound on or off. **A slight Australian lean is fine, but not too much** (Michael, 11 Dec): judge appeal by whether fans of the series in the pitch would care, and whether a fan from anywhere else would still get it.

**Country spread (check before picking):** the main agent gives you the last 4 posts' focus. Don't pick two pitches about the same series or country. If 3 or more of the last 4 posts were about Australia, don't pick an Australia pitch today. If all five pitches are about one country, send them back.

## Stage 1: ideas (pick 2 of 5)

Score each 1 to 5, with one line of reasoning per score. **Reject by default** (Michael, 10 Dec: the reviewer let through slow, unfocused videos): a pitch has to earn a pick.

| # | Criterion | What a 5 looks like |
|---|---|---|
| 1 | **Stops the scroll** | The first 2 seconds work on their own, sound off: the payoff or a reason to keep watching is on screen straight away. |
| 2 | **Audience appeal** | A cricket fan who games would get it instantly and care: a real moment, player, match or in-joke they know. |
| 3 | **Makes them want to play** | Someone would tap through to try it, or be curious enough to look it up ("what game is this?"). Memes count if the game is clearly the star. |
| 4 | **Engagement** | Gives a reason to comment, tag a mate or share (a question, a debate, a relatable fail). |
| 5 | **Timely** | Tied to today's cricket: a match today or just played, a moment going round, a fixture coming up. |
| 6 | **Shows the game honestly** | Real gameplay from the current build, features a new player would care about, nothing faked. |
| 7 | **Makeable today** | Can be recorded and edited this morning with the rig, without anything the game can't do. |
| 9 | **One story, told fast** | It has a narrative a viewer could retell in one sentence (setup, turn, payoff), every beat moves it forward, and something new happens at least every 1.5 s. Not a list of clips with labels on them. |
| 8 | **Makes sense to a cold viewer** | Someone who has never seen the game understands, beat by beat, what they are looking at and why. The premise is honest: a question post asks something that is genuinely open at the moment it's asked; a "fail" really looks like a fail; the text matches what's on screen. Nothing reads as filler, a stretch or made up. |

Total out of 45. **Reject rules:** anything under 4 on criterion 1 (stops the scroll), 8 (makes sense) or 9 (one story, told fast) is a reject, whatever the total; so is a total under 33. Do not pick a pitch just because it's the best of a weak five: if fewer than two pass, say so and ask for new pitches. a post that confuses people or feels contrived comes across as slop. For every pitch, write one sentence: "A viewer would read this as ..."; if that isn't what the pitch intends, score 8 low.

Pick the top two, but **not two of the same kind**, and not the same format as either of the last two videos (`stats/style-used.csv`, `format` column) (for example not two "question" posts) unless the gap is big. Flag anything that breaks a rule below as **reject**, whatever its score.

## Stage 1b: second-by-second scripts (before anything is recorded)

A fresh reviewer gets only the scripts, this file and `learnings.md`. Pass or reject each script; **any** of these is a reject:

- **No narrative:** you can't say the story in one sentence with a setup, a turn and a payoff, or the payoff isn't the last beat.
- **Slow:** any second where nothing new happens (no new action, text or result) for more than 1.5 s; any wait for a bowler's run-up or a ball in flight that isn't sped up or cut to; a total over 18 s without a reason.
- **Weak hook:** the first second (not two) doesn't show the payoff, a clear tension, or the news in plain words.
- **Not cohesive:** beats that don't follow from each other, mixed premises (two jokes in one video), on-screen text that explains what the picture should show, or text a viewer can't read in the time it's up.
- **Can't be made honestly:** a beat needs something the game can't do at all (a shot or result that doesn't exist in it, a real player's name on screen without Michael's OK, a faked scoreboard). Results that are merely unlikely are fine: the seed search finds them. Every sequence must be real consecutive balls if the text says "next ball".

Write a one-line reason for every reject and what would fix it.

## Stage 2: finished videos (QA, pass or fail)

**First, the cold read (before anything else).** The reviewer is given only the contact sheet and the caption, not the pitch or the maker's notes, and writes down what a first-time viewer would understand at each beat: what's happening, what the text is asking or claiming, and how they'd feel at the end. Then it compares that with the intent. If the two don't match, the video fails on **Makes sense**.

Then the reviewer looks at a contact sheet of frames (every second, plus the first 2 seconds frame by frame, with TikTok's covered areas shaded red and a blue centre line), the audio levels, the layout report, and the caption. Judge every frame that has text on it, including the end card. **Any fail sends the video back** for a fix (at most two rounds; after that it goes to Michael marked "did not pass QA").

- **Hook:** the first 2 seconds show the payoff or a clear question.
- **Music plays the whole time:** no silent gap anywhere, no cut-off at the end (audio checked for silence over 0.3 s).
- **Music is fresh:** from the game or new chiptune, chosen by `music.pick()`, and not used in the last 14 videos (`stats/music-used.csv`). Fits the mood of the video.
- **Not broken:** no frozen frames, black frames, glitches, loading screens or stray debug text; ends cleanly.
- **On-screen text is readable on a phone:** large, high contrast, fully inside the safe area (not under the TikTok buttons on the right or the caption area at the bottom), on screen long enough to read twice.
- **Text is centred and tidy:** every caption, callout and box is centred left to right on the frame (symmetrical about the blue centre line on the contact sheet). Moving text off-centre to dodge the TikTok buttons is a fail: make it narrower instead. No word left hanging alone on a line; lines in a box are similar lengths and break in sensible places. Boxes stacked together are the same width. Nothing overlaps or covers the icon, another box or the action. Any entry in the QA layout report (`<video>-layout.json`) is a fail.
- **No smash cuts:** once the bat hits the ball (or the ball is bowled), the footage runs on continuously to the result. A long play is sped up (`style.ramp`), never cut from the shot to "what happened". Cuts between two separate deliveries are fine. Any `cuts` entry in the layout report is a fail.
- **Varied, not samey:** the transition and ending come from `style.pick` (logged in `stats/style-used.csv`) and differ from the last two videos; the structure isn't a copy of the last video's (same hook-counter-payoff-card shape with new footage is a fail).
- **Ending fits:** one of the `style.ENDINGS`: the full designed end card (`card`), the short `stamp` (icon, PLAY FREE, web address over the dimmed last frame), a web-address `ribbon` over the last gameplay, or `none` (ends on the payoff). Whichever it is, it's designed, centred and readable; a plain black or flat screen with text is a fail.
- **Gameplay is honest:** the batter really tries to hit the ball, the scoreboard adds up, shots go where the bat sends them.
- **No real names:** Michael's name never appears (replaced, not blurred); cricketers' names are spoofed.
- **Length:** 10 to 25 seconds.
- **Caption:** follows the format below.
- **Makes sense (cold read):** the viewer's read matches the intent. Each beat follows from the last; the text agrees with what's on screen; a reason to keep watching is clear. For a question or prediction post, the answer is **genuinely uncertain at the moment the question is asked** (both answers plausible from what's on screen); if the picture already gives it away, it fails. A "fail" or "near miss" must look like one without the caption. Any moment a viewer could fairly think "that's obviously staged", "what am I looking at?" or "so what?" is a fail.
- **Intentional, not slop:** every shot and line earns its place; no padding, no repeated footage without a reason, no generic text that could go on any video. If you can't say in one sentence why each beat is there, fail it.
- **Matches the script:** the finished video tells the reviewed script's story, beat for beat; anything that changed in the edit is a fail unless the change is explained and better.
- **Narrative and pace:** the same checks as the script review, judged on the real frames: one cohesive story, the payoff at the end, nothing static for over 1.5 s (the QA tool's "still picture" notes over 1.5 s are fails unless the picture is the point), and the first second grabs.
- **Gut check:** would the target audience watch to the end **and** feel something (laugh, tension, wow)? If the honest answer is "probably not" or "maybe", it fails.
- **Reject by default:** if you're unsure, fail it. A pass needs every item to pass, not most.

## Rules (reject if broken)

- Real, unaltered gameplay from the **dev** build; only the tap timing may be automated.
- No "X or out?" outcome-guess posts: four or caught, six or out, rope or catch, or any post asking the viewer to guess how a ball ends (Michael, 9 Dec: the answer is obvious too early and it can't be made reliably open). Reject at stage 1 and fail at QA.
- Spoof cricketer names; never show Michael's real name.
- Music from the game, or new pixel/chiptune made by the rig. No copyrighted audio, and no track reused within 14 videos.
- No flashes, zoom-blur or zoom "beat" pulses; no slow-mo unless the idea needs it. Pixel-block wipes are fine.
- Never call fielders "riders".
- Nothing offensive, nothing that mocks a real player's personal life, no betting.

## Caption format

- **5 to 7 words**, then **one emoji**, then **5 hashtags**.
- Hashtags: cricket first, then a mix of video games and pixel, plus one topical tag when there is one (for example the match or player). Example: `Rain on 99 again 😭 #cricket #videogames #pixelart #cricketlover #ashes`
- Same caption on TikTok, Instagram and YouTube Shorts (Instagram allows 5 hashtags at most). YouTube also needs a title: the caption's words and emoji without the hashtags (100 characters at most).
