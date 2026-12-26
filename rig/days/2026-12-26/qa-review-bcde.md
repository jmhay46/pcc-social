# QA review, 26 Dec 2026: B couch (v2), C crowd (v2), D rain, E no ball

Fresh reviewer. I did the cold read first from each contact sheet and caption only. Then I looked at full-size frames (`/tmp/claude-0/qa4/`), checked the audio (silencedetect -45 dB/0.3 s, loudness), the layout reports, `stats/music-used.csv`, `reviewer-criteria.md` and `learnings.md`. Michael's asks today override older rules: no AI tag on B, end card and cover on C, cutaway characters.

All four: no silence anywhere, about -14 LUFS, layout reports clean, no cuts, Jersey 15 throughout, boxes centred on the blue line, no hanging words, 10 to 19 s. Captions are 5 to 7 words, one emoji, 5 hashtags (cricket first, #videogames and #pixelart, topical #boxingdaytest #ausvnz). No track reused within the last 14.

| Video | Verdict | Must fix |
|---|---|---|
| B couch | **PASS** | none |
| C crowd | **FAIL** (2 small fixes) | dad's line doesn't match the ball; "the kid" reads as a grown man with a moustache |
| D rain | **PASS** after a one-word fix | "THE KIWI FANS" over one fan |
| E no ball | **FAIL** | Matt Henry's real name isn't cleared; weak hook; box over the field view; 124 bpm track |

---

## B: 2026-12-26-b-couch.mp4 (10.6 s, chip-261213, AI voice)

**Cold read.** 0 s: a Test batting view, AUS v NZ, 15:08, with "BOXING DAY. 3PM / 40 BALLS, NO RUNS" and a dot ball, so it's a dead session. 3 s: a pixel bloke in green and gold on a couch watching it on TV ("YOU'VE WATCHED EVERY SINGLE ONE"). 4 s: he gets up ("YOU NIP INSIDE FOR MORE PAV") and the couch is empty. 6 s: "MEANWHILE..." over the next ball, then BOWLED! and "AND YOU MISSED IT". 9 s: he's back with a slice of pav, the replay of the bowled ball on the TV, "BACK TO THE COUCH FOR THE REPLAY", and "WHAT'D I MISS?!". I'd read it as "you watch hours of nothing, step away once, and that's when the wicket falls". That matches the intent and fixes Michael's "not clear what this is about": the couch and TV make it obvious. I'd smile and send it to the mate who always does this.

**Checks:** The voice and the box now say the same punchline ("And you missed it."). The ending is no longer a dead still: the replay plays on the TV and the bubble lands at the end. Three real balls with a scoreboard that adds up (55.3 to 55.5, 171/3 to 171/4, "• • • • W"). Names are spoofed. 15:08 matches 3PM. No promo (correct for B). Music 150 bpm, bright 0.1%.

**Nits (optional):**
- The "WHAT'D I MISS?!" bubble's tail points at the TV's corner, so for a beat it can look like the TV is talking. Point the tail down at his head, or put the bubble above him.
- The replay on the TV is small on a phone. That's fine, the box says it's the replay.

**For Michael, not a fail:** no on-screen AI tag (his call). TikTok's rules still ask for its AI-content label on realistic AI voices, so switch on the platform toggle when posting.

**Gut check:** yes. The strongest of the four for TikTok AU/NZ (relatable cricket truth).

## C: 2026-12-26-c-crowd.mp4 (18.5 s, chip-261222, cover and end card)

**Cold read.** The cover says "EVERY BOXING DAY CROWD / WHICH ONE ARE YOU?": clear. 0 s: Bay 13 regular in yellow and green, sunburnt, "AUSSIE AUSSIE AUSSIE!". 2 s: the dad in a white hat yelling "JUST HIT IT!". 3 to 4 s: the batter swings early and misses (DOT BALL, "Early swing, bat outside the line"). 5 s: the dad, "WHY'D HE LEAVE THAT?!". 6 s: the Kiwi in full beige, "LOVELY BOWLING, BOYS". 8 to 10 s: forward defence, no run. 10 s: "THE KID / ONLY HERE FOR A SIX" with a "6!" sign. 12 to 14 s: SIX, slash over point, 74 m. 15 s: "HE HEARD ME!!". 17 s: card "TAG YOUR CROWD / WHICH ONE ARE YOU? / pixelcricketclub.com". I'd read it as a cast of Boxing Day crowd types, and the kid gets his six. That's the intent. The beige Kiwi and Bay 13 are good AU/NZ in-jokes, and "tag your crowd" is a real reason to share. Michael's request for comical characters is met.

**Fails:**
1. **The dad's line contradicts the ball.** He says "WHY'D HE LEAVE THAT?!", but the batter just swung and missed (the game's own call says "Early swing, bat outside the line"). Any cricket fan will spot that he didn't leave it. Fix in `build_c2.py`: change the bubble to "I'D HAVE HIT THAT!". That fits "WHO KNOWS BETTER" too.
2. **"The kid" doesn't read as a kid.** He's drawn at the same scale as the adults, and his red mouth line looks like a moustache (frame 10.3 s), so the box says KID over a grown man. Fix: draw him about 75% of the adults' scale (`sc` about 1.65 instead of 2.2, feet still on the same line), and drop the mouth to a short line or an open "O" so it isn't a moustache.

**Checks that pass:** Hook text on frame 0. Real consecutive balls, and the scoreboard adds up (214/5 to 220/5, the over ends on the six). Names are spoofed. The "HE GOT ONE" pill from v1 is gone. The end card and cover are allowed (Michael asked). The cover's box is centred and inside the 3:4 crop. Caption is OK.

**Gut check after fixes:** yes for AU/NZ. It's the longest of the four (18.5 s), but every beat has a new character or a ball in it.

## D: 2026-12-26-d-rain.mp4 (10.1 s, chip-261208)

**Cold read.** 0 s: the batting view, visibly wet and grey with rain falling, 11:24, "BOXING DAY AT THE MCG / AND HERE COMES THE RAIN". 2 to 4 s: square cut for FOUR in the drizzle. 5 s: "RAIN STOPS PLAY": the dad, "I SAID BRING A BROLLY". 6 s: Bay 13, "WE'RE NOT LEAVING!". 7.6 s: a Kiwi in beige, "FEELS LIKE HOME, THIS". I'd read it as "rain at the MCG; the Aussies sulk or defy it, the Kiwi doesn't notice because it always rains at home". The joke lands on the last beat and the caption sets it up ("Kiwis unbothered"). It's light, and both sides of the Tasman will get it. The game's rain is clearly shown, as Michael asked.

**Fix (one word):** the box says "THE KIWI FANS" but there's one fan on screen. Change it to "THE KIWI FAN" in `build_d.py`.

**Notes:**
- The final beat holds about 2.4 s after the bubble lands, with rain moving. That's acceptable as the punchline. Optional: trim the Kiwi from 76 to 62 frames.
- **Honesty, main session to confirm:** "BOXING DAY AT THE MCG" claims today's rain at the MCG. Make sure there really was a rain interruption today and log the source. The FOUR in the game is fiction, and nothing on screen says it was real.
- Same cast as C (dad, Bay 13, Kiwi). Fine for an A/B test of separate posts, and it builds a recurring cast. Don't post C and D back to back.

**Gut check:** yes, a modest laugh. It's short and quick to share.

## E: 2026-12-26-e-noball.mp4 (10.2 s, chip-261228, 124 bpm)

**Cold read.** 0 s: the batting view, "JACK CLAYTON / OFF MATT HENRY", and a ball is bowled. 2 to 3 s: field view, CAUGHT! diving catch at gully, "GONE. / OR IS HE?". 4 s: a pixel third umpire in a booth, "HMMMMM...", "UPSTAIRS / CHECKING THE FRONT FOOT". 6 s: a close-up of a front boot landing right on the crease, flashing yellow box, "NO BALL / OR LEGIT?". 8 s: the Aussie fan says "NO BALL!!", the Kiwi says "ON THE LINE, MATE", "YOU MAKE THE CALL / COMMENTS BELOW". I'd read it as "today's Clayton wicket had a front-foot argument; you decide". It's clear by 4 s, and the foot drawing is genuinely tight (the heel sits on the back edge of the line), so the question is honestly open. AU v NZ banter is a good comment driver. But for the first 2 s I'd only know "some wicket", not that there's a debate.

**Fails:**
1. **Real name not cleared.** Michael OK'd Jack Clayton only. Learnings (10 Dec): real-name exceptions cover only the person he names. "MATT HENRY" is on screen. Either get Michael's OK for Matt Henry, or drop the name (see fix 2, which removes it).
2. **The hook doesn't state the news.** The rule for topical posts is that the first 2 s say what happened. "JACK CLAYTON OFF MATT HENRY" doesn't mention the no-ball row. Fix the first box to `("JACK CLAYTON'S WICKET", 56, "ink"), ("WAS IT A NO BALL?", 56, "blue")`. That fixes the hook and removes Henry's name. Keep "GONE. OR IS HE?" and "NO BALL OR LEGIT?" as they are.
3. **Box on the field view.** At 2.6 to 3.6 s, "GONE. OR IS HE?" sits at y 1400 over the bottom rim of the field oval, and the field view is a no-panel screen. Fix: place it at y about 1530, clear below the oval (the oval ends around y 1410). Alternatively, show it only on the first booth frames.
4. **Music 124 bpm.** The rule is upbeat chiptune at 150 bpm or more. Re-pick with `music.pick()` for 150+ (not one of the last 14).

**To confirm (main session):**
- Was Clayton really caught at gully off Henry today? The game shows "Diving catch at Gully" under a real name. If the real dismissal was different, tell Michael and log the mismatch, as was done for the 2010 Hilfenhaus video. I couldn't find today's scorecard online.
- Log the 7Cricket post as the source of the debate.
- The foot close-up is our own cartoon (no brand marks), which is fine. Never present it as the broadcast frame.

**Checks that pass:** a real game ball, scoreboard adds up (58/1 to 58/2, Henree 1/19 to 2/19, "W"). The in-game names are spoofed (Claytun, Henree). The question is a debate, not an "X or out?" guess. "COMMENTS BELOW" is a comment prompt, not promo. The caption is OK.

**Gut check after fixes:** yes. It's the most timely of the four and the most likely to get comments. Post it today while the argument is live.

## Notes for the main session / Michael
- **Posting rhythm:** learnings cap each app at 2 posts a day, at least 4 hours apart. Today already has boxing-day-98 plus up to four of these. Spread them over today and tomorrow, or the test mostly measures throttling. E is the one that can't wait (the debate is today). B, C and D are evergreen for the Test week.
- B and C both use pav, the dad and Bay 13-style humour, and C and D share the cast. If both go out, keep a few hours between them.
