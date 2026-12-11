# The rig: recording and editing tools

Everything needed to turn **real gameplay from the dev build** into a 1080x1920, 30 fps TikTok/Reels video.

```
bash rig/setup.sh                       # once per session: Python packages, Chromium, ffmpeg, checks the game clone
cd rig && python3 examples/demo.py record && python3 examples/demo.py edit /tmp/rig/demo.mp4   # smoke test
python3 -m pcc_rig.qa videos/<file>.mp4 # QA report + contact sheet (<file>-qa.png) for the reviewer
```

## Pieces (`rig/pcc_rig/`)

- **`record.py`**: opens the game from `/home/claude/pcc-dev/public/` (set `PCC_PUBLIC` to change) in a phone-shaped browser with no network, freezes its clock and steps it 1/30 s per frame, saving JPEG frames to `/tmp/rig/clips/<name>/` with a `meta.json` of game state per frame.
  - `boot()`, `adv()`, `Rec`, `record_ball()` (one delivery, guard to result).
  - `HOOK` swings automatically when the ball is `lead` seconds away (0.17 is on time). Only the timing is automated: where the ball goes is the game's own physics. `TAP` answers the phone "tap to face" card. Set `window.__kind` ('loft', 'drive') before it. 8 Dec: lofts at 0.17 kept missing or edging; 0.11 gave a lofted four and a catch. Early swings (0.30) give plays-and-misses and bowleds.
  - `boot_batting(p, fmt, my, opp)` starts an exhibition where we bat first. Tests ignore SETUP_EX's first-bat option and use the game's random toss, so it reloads until "You bat first".
  - `SETUP_EX` starts an exhibition match (format, teams, who bats first). `RENAME` renames an exhibition player in the Editor (always spoofed names).
  - Other modes, from earlier videos (see `legacy/`): career `startCreate()` / `draft` / `draftView()`; story `MACT.stgo("1")`, `STU.first`/`STU.last` (set both), `window.__stPlayLevel(n)`; bowling `bowlClick`, `lockBar1`, `lockBar2`; kit bag `MACT.lkopen`. Exhibition sims: `MACT.exsim`.
- **`edit.py`**: `fr`, `seq`, `meta`, `result_frame`; text: `caption` (white TikTok boxes), `pill` (big pixel-font callout, `minw` to make a stack one width), `ptxt`, `paste`, `pop`; `wipe` (pixel-block transition), `zoom`, `ease`; audio `Mix`, `music_bed`, `load_wav`; `render(path, n, draw, mix)` (loudness -14 LUFS); `sheet()` preview. `SAFE` is the area TikTok doesn't cover.
  - **Smash cuts:** while `render()` runs, `fr()` notes any jump forward of more than `MAX_SPEED` (6) frames inside one clip; they go in `<video>-layout.json` as `cuts` and fail QA.
  - **Text layout:** paste all text centred at `E.W / 2`. `caption()` and `pill()` wrap to `TEXT_W` (700 px), the widest centred box that clears TikTok's right-hand buttons, and balance the lines so no word hangs on its own; use `"\n"` to choose the break. `paste()` logs any text that is off-centre, too wide or outside `SAFE` (pass `decor=True` only for pictures like stickers), and `render()` writes it to `<video>-layout.json`, which `qa.py` fails on.
- **`endcard.py`**: `EndCard(cta=None).frame(k)`, the designed end card for every video: game icon, PLAY FREE NOW, BAT. BOWL. BE THE HERO. / START YOUR CAREER / PLAY THE STORY, the web address, the story cast (Greg, Lachy, Kim) cheering as stickers drawn by the game's own `drawChar()`, pixel fireworks and confetti over a sunset. About 90 frames, pixel wipe in. Stickers are rendered from the dev build once per session into `/tmp/rig/stickers/`.
- **`style.py`**: variety and continuity. `pick(video, fmt)` chooses a transition and an ending that differ from the last two videos (logged to `stats/style-used.csv`). `TRANSITIONS`: `pixel`, `push`, `rise`, `iris`, `blinds`, `cut` (between deliveries only). `ENDINGS`: `card` (the full end card), `stamp` (about 2 s over the dimmed last frame), `ribbon` (web address over the last gameplay; call `overlay`), `none`. `ramp(clip, a, b, n)` keeps a play continuous, sped up in the middle (max 6x) instead of cutting. `FORMATS` lists formats to pitch from. Worked example: `days/2026-12-08-test2/edit_v2.py`.
- **`music.py`**: the game's 13 music tracks rendered from the dev build (`game_tracks()`, cached), its sound effects (`sfx("bat")`, six, cheer, ooh, groan, stumps, applause, swing), and `chiptune(seed)`, which writes a new pixel/chiptune track per seed (key, mode, tempo, chords, melody and drums all vary). **Always choose music with `pick(video, mood)`**: it never reuses a track from the last 14 videos, mixes game tracks with new chiptune, and logs to `stats/music-used.csv`.
- **`seeds.py`** (10 Dec): seeded, replayable gameplay, no change to the game. Before the game loads, the rig swaps the game's random numbers for a seeded generator that restarts at every ball (`nextBall`, `startDelivery`, sim balls, bowled balls) from (match seed, ball number, branch). Drawing uses a separate generator, and the game runs fixed 1/60 s steps with the swing triggered inside the step, so a fast undrawn search (`__fast(true)`: no drawing, 8 steps a frame, about 3 s a live ball, sims near instant) and a drawn recording of the same programme play out identically (checked: same scores and results, ball for ball). A programme is a code like `m65.b168-3.b169-3` (match seed 0x65, ball 168 branch 3, ...). To get a moment: replay fast, try branches for the ball you need until the game produces it, then record that programme drawn. Every result is still the game's own physics; the seed only picks which of the game's possible balls is bowled. Found programmes go in `stats/seed-library.json` with what they produce, the build they were found on and the clips. A new game build can change what a programme does: re-check before reuse. Worked example: `days/seedtest/fifty_search.py`.
- **`moments.py`** (11 Dec, Michael: "jump straight to moments"): set up a situation directly and record it. `kit_pull(rarity, clip)` records a kit bag reveal of the wanted rarity (the result is decided at the click, so it opens bags off-camera until one lands, keeping a normal coin balance on screen; `first=True` = a new player's first bag, always epic). `career(pg)` + `equip(pg, KIT["space"])` start a career wearing chosen kit (cosmetics only show in career). `career_ball`, `ex_ball` and `find_ex` replay or search seeded first balls in career or exhibition. `story(clip, level)` jumps into a Road to Glory level. Set `PCC_PUBLIC` to `/home/claude/pcc-main/public/` to film only what's live. Worked example: `days/2026-12-11-trailer/` (the live trailer).
  - Kit bag results use the page's unseeded random numbers, so they can't be replayed from a seed: use `kit_pull`. Bowling must be searched and recorded in drawn mode (not `__fast`), because the auto-locked bars are timed per frame.
- **`qa.py`**: hard checks (size, 30 fps, 10 to 25 s, audio present, no silence over 0.3 s, no black frames, text layout from `-layout.json`), stills listed for the reviewer, and a contact sheet with TikTok's covered areas shaded red and a blue centre line.

## Rules for every video

- Real gameplay from the **dev** build, recorded here. No faked results; the batter really tries to hit the ball; the scoreboard must add up.
- Music from the game or new chiptune from `music.py`, through `pick()`. Never copyrighted audio. Music from the first frame to the last.
- Spoofed cricketer names; never Michael's real name (replace, don't blur).
- Payoff or question in the first 2 seconds. Pixel wipes, no flashes, zoom-blur or zoom pulses, no slow-mo unless it's the point.
- Big, readable text inside `SAFE`, centred, no hanging words. Never call fielders "riders".
- No smash cuts inside a play: keep it continuous and speed it up (`style.ramp`). `render()` logs jumps inside a clip; QA fails them.
- Vary transitions, endings and structure (`style.pick`). Not every video needs the full end card; never a plain screen.

## `legacy/`

Scripts from the first videos (Dec 2026), kept as worked examples of other modes and edits: `cap_*.py` record matches, career, kit bag, story and bowling; `ed_*.py` are full edits (trailer, sim, century, "we listened"). They use older import paths (`/tmp/w3`, `/tmp/work`); copy the ideas, not the paths.
