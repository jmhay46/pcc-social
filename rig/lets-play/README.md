# Let's Play series: how an episode is made

Series: "Becoming the Best in the Bash". One match per episode, vertical 1080x1920 at 30 fps, about 90 seconds, AI voice over soft music. Episode 1 was made on 23 Dec 2026 (`videos/2026-12-23-lets-play-ep1.mp4`).

## What Michael supplies
- Phone screen recordings of the match, trimmed into clips of 7 to 25 seconds (long files upload too slowly). Clips recorded in Safari full screen include the status bar and address bar: crop `1180:2098:0:157` before scaling.
- A rough story of the match in his own words. He rewords the script before it is voiced.

## Episode shape (15 scenes in episode 1)
1. Cold open on the key moment, with every score hidden (team score and overs, both batters, the balls-left label). A small cream box for the first 3 seconds: "GAMEPLAY AND SCRIPT BY THE DEVELOPER / VOICED BY AI FOR PRIVACY AND NERVES" with a pixel sweat-smile face.
2. Cover card (3 s), in and out on the colour pop slide.
3. Setup, sped up about 3x (menus, toss).
4. The innings in score order. Show the actual shot for each moment. Do not mention anything there is no clip of.
5. The dismissal with lead-up, the result, one line on how it went.
6. The series goal over the league leaderboards (top of the runs and average lists, and the trophy).
7. End card (8 s): YOUR TURN, CAN YOU DO BETTER?, start your own league, free on web and App Store, pixelcricketclub.com. Then the dithered fade to black.

## Rules Michael set
- Jersey 15 only. No dot or dash separators in on-screen text.
- Scores must run in order through the video.
- Transitions: colour pop slide (into and out of the title card, and into the end card), sky roll (chapter break), ball swipe (after a big hit), dither fade, fade to black at the end, and plain cuts for most joins. Not used: pixel melt, board flip, iris, block shuffle.
- Voice: casual, a bit snarky and fun, lightly Australian in wording, commentary-like, not overdone.
- Music: soft and constant under the voice. No dipping in and out.
- No "how you did" charts. No real player or developer names on screen.
- Cover: pink dithered sky, ball-only logo with the game name bottom left, blue episode badge, wood stumps. Change only the episode number in `cover.html`.

## Steps
1. Look at every clip (contact sheets at 0.5 fps) and note the score at the start and end of each. `build.py` holds the scene list `S`: clip id, in and out times, speed.
2. Write the script as one line per scene in `epN/script.json`, send it to Michael in chat, and use his wording.
3. `python3 say.py epN/script.json vo` voices each line with the shared narrator (`rig/pcc_rig/voice.py`: Kokoro `bm_george`, speed 1.1, British English; the model files fetch themselves). It prints each line's length.
4. Set each scene's length to its voice line plus about 0.7 s by changing clip times or speed. Gameplay runs at 1.2x to 1.4x; long running between wickets can go to 2x.
5. Render `cover.html` and `end.html` to PNG at 1080x1920 with Playwright, then `python3 build.py voice` (scenes, transitions, concat, `timeline.json`). `python3 build.py text` makes a caption version instead.
6. `python3 mix.py out.mp4` lays the voice at each scene start and the music underneath, and prints the spare time after each line (keep it above zero).
7. Pull stills at each scene and transition and look at them before sending.

## Episode 1 facts
In at 6/1, 56 off 27 (5 fours, 4 sixes), caught at deep mid-wicket at 99/2, Sydney Maximums all out 143, Adelaide Sparks won by 3 wickets. Sixth on the runs list and third on the average list after game one. Length 1:35.

## Episode 2 notes (23 Dec 2026)
- Source was one 9:52 recording at 592x1280 with Safari bars: crop `592:1052:0:79`, then scale to 1080x1920. Softer than episode 1; ask for full-size clips when possible.
- Two matches in one episode (6 off 5 in a 9 wicket loss, then 98 off 41 in a DLS win). Length 1:52. `ep2/build.py` is the scene list.
- Cold open: the full ball in the batting view, light slow motion (0.6x) once the ball is in the air, a short freeze before the catch, all scores hidden, voice line "I can't believe that just happened." The catch is played through near the end.
- The voice engine garbles "mistimed": write it as "miss timed" in the script file.
- Music seed 4113 (150 bpm, major). Voice line offsets: 0.35 s into each scene, 0.2 s on the cover, 2.9 s on the cold open.
- Map a long recording first: classify frames at 5 fps into batting view, field view, menu and result banners, then pick in and out times from that map.

## Teaser for TikTok (23 Dec)
TikTok viewers watch about 4 to 5 seconds of our posts, and an episode is 90. `teaser.py` cuts a 20 to 25 second teaser out of a finished episode from whole scenes, so every voice line stays intact and the scores stay in order. It ends on the fade to black.

    python3 teaser.py ../../videos/2026-12-23-lets-play-ep1.mp4 ep1/timeline.json out.mp4 01_cold 07_six 09_six2 13_defeat

Pick the cold open (it carries the AI voice note), two good shots and the result. Leave the dismissal scene out if the cold open already shows it: the same clip twice in 20 seconds reads as padding. Episode 1's teaser is `videos/2026-12-23-lets-play-ep1-teaser.mp4` (20 s). Caption it as a taste of the episode and say the full one is on the page. The full episode still goes to Instagram and YouTube, where longer videos hold better (Instagram's 16 s and longer posts have the highest median views).

## Episode 3 notes (24 Dec 2026)
- One 11:35 recording, same crop as episode 2. Match: v Hobart Cyclones, chasing 190, 111 not out off 54, won by 7 wickets. Length 1:29. `ep3/build.py` is the scene list, `ep3/mix.py` the mix (music seed 5127).
- Cold open is a hook line, not a cliffhanger (Michael: "something interesting, with the AI voice as a bit of a hook, not too clickbaity"): the first six in slow motion with scores hidden until the SIX banner covers them, voice starting 0.6 s in, about Jake Fraser-McGurk's 32 ball hundred.
- Voice for this episode: speed 1.05 (not 1.1) and full sentences instead of one or two word fragments, after Michael asked to "fix the AI tone a bit". Voiced with `voice.say(text, path, speed=1.05)`. Use his full surname, Fraser-McGurk.
- "Phillipe" is now in `voice.SAY_AS` (said like the cricketer, FILL-ih-pee).
- No league table in the video (a DLS win was wrongly recorded as a loss; fixed in the game on dev build 751). Scores still run in order, so the placement shots come after the fifty.

## Episode 4 notes (26 Dec 2026)
- One 8:42 recording made in the iPhone app, full screen (592x1280, no Safari bars), so the usual crop cuts off the buttons. `ep4/build.py` uses `crop=592:1140:0:92`, scales to 998x1920, pads to 1080 and smears the edge columns (`fillborders`). The score blur boxes are different for this framing: `(160,62,155,178)`, `(312,98,560,50)`, `(160,18,330,42)`.
- Match: v Brisbane Blaze at home, batted first, rain cut it to 18 overs, 78 not out off 42, 169/5, lost by 4 wickets (DLS) in the last over. Length 1:34, music seed 6204, voice speed 1.05.
- Cold open is the last ball (block, three runs, then the misclick) with the scores hidden, cut before the run out; the full ball plays later. Michael: "Love it".
- No league table in the video.

## Episode 5 notes (26 Dec 2026)
- A sim commentary episode (Michael's idea: "slow down my sim watching and commentate it to show off the sim"). One 2:51 recording, 1180x2066 at 60 fps, crop `crop=1162:2066:9:0`. He made 13 off 6 and watched the rest at 8x; Sydney Maximums chased 187 with a six off the last ball. Length 1:28, music seed 7310, voice speed 1.05.
- The sim was watched at 8x, so the last over is 3.6 s of footage. It is slowed to 0.33 to 0.2 (60 fps source helps) and looks a little steppy. For another sim episode, ask him to watch the finish at 1x or 2x.
- Cold open shows the scores on purpose ("NEED 6 OFF 1" is the hook), slowed and frozen before the last ball.
- Running thread: Jack Edwardes, run out by Michael's misclick in episode 4, made 42 off 17 here. Michael: "Love it".

## Episode 6 notes (27 Dec 2026)
- The last game of the season, but the badge and voice only say "Episode 6": "finale" gives away that they miss the playoffs (Michael).
- One 3:56 recording, 1180x2556, Safari bars: crop `1180:2098:0:157`. It ends with the swipe down to stop recording: check the last second of every recording and trim it.
- Match: v Melbourne Comets, 33 off 10, won by 63 runs, fifth on the table. Top of the runs (395) and averages (79.0). Length 1:47, music seed 8426, voice speed 1.05.
- `frame=` in `ep6/build.py` crops the top of a page into a bordered panel on the cover's sky (`bg.png`), used for the win screen.
- End card for the last episode of a season: `ep6/end.html` (THANKS FOR WATCHING, NOW IT'S YOUR TURN, TRY IT NOW). `ep6/cards.py` renders the cards.
