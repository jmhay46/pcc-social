# Reviewer criteria

The reviewer is a separate agent that has not seen the brainstorm. It reviews twice: the five **ideas** (to pick two), then the two finished **videos** (QA before Michael sees them). It is strict, and it judges as the target audience, not as us. **It decides what gets made and what passes QA, but nothing is posted until Michael says yes.**

**Target audience:** people in cricket nations (Australia, India, UK, Pakistan, South Africa, New Zealand and the rest) who like cricket and video games. Mostly scrolling TikTok or Reels on a phone, sound on or off.

## Stage 1: ideas (pick 2 of 5)

Score each 1 to 5, with one line of reasoning per score.

| # | Criterion | What a 5 looks like |
|---|---|---|
| 1 | **Stops the scroll** | The first 2 seconds work on their own, sound off: the payoff or a reason to keep watching is on screen straight away. |
| 2 | **Audience appeal** | A cricket fan who games would get it instantly and care: a real moment, player, match or in-joke they know. |
| 3 | **Makes them want to play** | Someone would tap through to try it, or be curious enough to look it up ("what game is this?"). Memes count if the game is clearly the star. |
| 4 | **Engagement** | Gives a reason to comment, tag a mate or share (a question, a debate, a relatable fail). |
| 5 | **Timely** | Tied to today's cricket: a match today or just played, a moment going round, a fixture coming up. |
| 6 | **Shows the game honestly** | Real gameplay from the current build, features a new player would care about, nothing faked. |
| 7 | **Makeable today** | Can be recorded and edited this morning with the rig, without anything the game can't do. |

Total out of 35. Pick the top two, but **not two of the same kind** (for example not two "question" posts) unless the gap is big. Flag anything that breaks a rule below as **reject**, whatever its score.

## Stage 2: finished videos (QA, pass or fail)

The reviewer looks at a contact sheet of frames (every second, plus the first 2 seconds frame by frame, with TikTok's covered areas shaded red and a blue centre line), the audio levels, the layout report, and the caption. Judge every frame that has text on it, including the end card. **Any fail sends the video back** for a fix (at most two rounds; after that it goes to Michael marked "did not pass QA").

- **Hook:** the first 2 seconds show the payoff or a clear question.
- **Music plays the whole time:** no silent gap anywhere, no cut-off at the end (audio checked for silence over 0.3 s).
- **Music is fresh:** from the game or new chiptune, chosen by `music.pick()`, and not used in the last 14 videos (`stats/music-used.csv`). Fits the mood of the video.
- **Not broken:** no frozen frames, black frames, glitches, loading screens or stray debug text; ends cleanly.
- **On-screen text is readable on a phone:** large, high contrast, fully inside the safe area (not under the TikTok buttons on the right or the caption area at the bottom), on screen long enough to read twice.
- **Text is centred and tidy:** every caption, callout and box is centred left to right on the frame (symmetrical about the blue centre line on the contact sheet). Moving text off-centre to dodge the TikTok buttons is a fail: make it narrower instead. No word left hanging alone on a line; lines in a box are similar lengths and break in sensible places. Boxes stacked together are the same width. Nothing overlaps or covers the icon, another box or the action. Any entry in the QA layout report (`<video>-layout.json`) is a fail.
- **Designed end card:** the last 2.5 to 3.5 s is the designed end card from `pcc_rig.endcard` (icon, PLAY FREE NOW, bat/bowl, career and story, the web address, cheering characters, fireworks and confetti), entered with a pixel wipe. A plain black or flat screen with text is a fail.
- **Gameplay is honest:** the batter really tries to hit the ball, the scoreboard adds up, shots go where the bat sends them.
- **No real names:** Michael's name never appears (replaced, not blurred); cricketers' names are spoofed.
- **Length:** 10 to 25 seconds.
- **Caption:** follows the format below.
- **Gut check:** would the target audience watch to the end? One sentence on why or why not.

## Rules (reject if broken)

- Real, unaltered gameplay from the **dev** build; only the tap timing may be automated.
- Spoof cricketer names; never show Michael's real name.
- Music from the game, or new pixel/chiptune made by the rig. No copyrighted audio, and no track reused within 14 videos.
- No flashes, zoom-blur or zoom "beat" pulses; no slow-mo unless the idea needs it. Pixel-block wipes are fine.
- Never call fielders "riders".
- Nothing offensive, nothing that mocks a real player's personal life, no betting.

## Caption format

- **5 to 7 words**, then **one emoji**, then **5 hashtags**.
- Hashtags: cricket first, then a mix of video games and pixel, plus one topical tag when there is one (for example the match or player). Example: `Rain on 99 again 😭 #cricket #videogames #pixelart #cricketlover #ashes`
- Same caption on TikTok and Instagram (Instagram allows 5 hashtags at most).
