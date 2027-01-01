# QA: 2027-01-01 C, England resolution (fresh reviewer)

## Cold read (contact sheet + caption only, written before reading anything else)
- 0–1.75 s: night skyline, fireworks, two pixel cricketers (one in England-ish navy, one in whites). Sign: "ENGLAND'S 2027 RESOLUTION: LEAVE THE SHORT BALL". Instant New Year + England-batting-against-short-stuff joke. Clear in under 2 s.
- 1.75–2 s: cut to batting view, scoreboard 38/3, 11.2 ov, "Day 4 11:43, Need 371 to win", tag "HIGHLIGHTS: 2ND TEST, CENTURION, 29 DEC 2026" / "BROOK v RABADA". I read: a real Test moment recreated. Scoreboard is tiny on a phone; the tag does the work.
- 3–4 s: "Hook, in the air", ball goes over the ropes: "SIX!" on the field map. Score to 44/3. So he broke the resolution straight away and got away with it.
- 5–6 s: "NEXT BALL" tag. I expect the punchline.
- 7–8 s: "Late cut" ... "CAUGHT! Diving catch at Slip". Scoreboard 44/4, new batter in. He's out next ball.
- 9–11 s: back to the skyline: "AMENDED: HIT THE FIRST ONE. LEAVE THE SECOND ONE." Laugh/wince; the joke lands.
- Caption: adds that it's Brook, edged behind, SA won by 191, 1-1, Newlands decider Sunday. Matches the video except "edged behind" vs the slip catch I saw (I'd read "behind" loosely as behind the wicket, so slip passes for a casual viewer; a cricket fan who saw the real dismissal would know it was the keeper).
- Feeling at the end: amused, rueful if English; a quick, complete joke. Minor confusion: none about the story; nitpick level about slip vs keeper, and the in-game names (H. Brooke, K. Rabadah) read as the game's names next to the real names on the tag.

## Cold read v intent
The story lands the way the script means it to: a resolution to leave the short ball, a six off Rabada, out the very next ball, then the amended sign. The beats follow in order and the caption agrees with the picture. Where the cold read and the script part ways:
- **The fan's mood.** The script has him glum as he flips the sign, with his mate laughing. On screen he holds the same arms-up grin from frame 0 to the end, and his mate looks shocked or shouting. So only the sign's text tells you he's had to back down; nothing in the faces does.
- **Slip, not keeper.** The real catch was by Rickelton, the keeper. The game's call says "Diving catch at Slip". A cold viewer reads it as "edged behind, caught", which is what the caption says. **I judge this acceptable** for a HIGHLIGHTS recreation. The dismissal is the same kind (caught off an edge behind the wicket, from a short, wide ball). No overlay or caption line claims the keeper, and the caption was reworded to "edged ... behind", which is true of both. The team score is staged anyway. Log it under "staged" as a slip catch in place of the keeper's. If Michael wants the keeper exactly, it needs a keeper catch from the rig; with no keeper catch, keep the current wording. Don't go back to "caught behind" in the caption.

Measured at full size: the sign's cream box runs from x 30 to x 909, so its centre is at x 469.5, 70 px left of the centre line (540). Its right edge reaches the shaded right-hand button zone. Both the opening and closing signs are like this.

## Stage 2
- Hook: PASS. A character and the sign's joke are readable on frame 0, and the question (will he keep the resolution?) is clear inside 2 s.
- First frame: PASS. It opens on the characters, not the batting view.
- Music the whole time: PASS. silencedetect finds no gap over 0.3 s, and there's no cut-off at the end.
- Music fresh: PASS. chip-438128 has been used once only (this video), 150 bpm, major key, cheeky fit.
- Not broken: PASS. No frozen, black or glitched frames and no debug text; it ends cleanly at 11.03 s.
- Readable on a phone: PASS on size and contrast (sign lines, BROOK v RABADA, NEXT BALL; the tag is the small house-format one). Its safe-area problem is covered in the next line.
- **Centred and tidy: FAIL.** The New Year sign is off-centre in both shots (centre x 469.5 against 540), and its right edge goes into the right-hand button zone. This is "moved off-centre to dodge the buttons", which the rules name as a fail. The layout report is clean, but it doesn't check the drawn scene. Fix: make the sign narrower and centre it on x 540 (for example x 165 to 915 or narrower, keeping both lines on one line each; the type can shrink a little). Put the pole and the fan under the sign's centre and move the mate right, or let the sign pole sit between the two of them.
- Split screens: N/A.
- No smash cuts: PASS. The layout report has no cuts; both balls run on from release to result.
- 13 Dec look: PASS. Full-size footage, one dialog box (BROOK v RABADA, then NEXT BALL) in the grass and pitch space below the stumps, fixed HIGHLIGHTS tag in house format, soft blends. Box and tag go when the field map comes in and don't cover the game's SIX or CAUGHT calls.
- Ending: PASS. It ends on the amended sign with no end card and no CTA.
- Varied: PASS, with a condition. Like A and B it opens on drawn characters, but this one is a different format and country. Don't post it straight after A on Instagram (also in the script review).
- Music upbeat, not piercing: PASS. 150 bpm, bright 0.16% (limit 3%).
- **Gameplay honest: FAIL (small).** At 1.75 to 3.0 s the scoreboard says 11.2 ov while the bowler line says "K. Rabadah new over". Two balls of the over are gone, so "new over" doesn't add up. Everything else adds up: 38/3 then 44/3 then 44/4, need 371 then 365 (target 409, matching England 217 and a 191 loss), Brook 16(16) then 22(17), out on his 18th ball, Rabada 2/37 then 3/37. Fix: start the scene at 11.0 ov so the six is 11.1 and the wicket 11.2 (the team score is invented, so the overs can move), or fill the over's first two balls. Also add Root as partner and Lawrence as next man in to the "staged" log if they weren't the real ones.
- No real names: PASS under rig/README.md (Michael, 12 Dec: overlays use the real name, in-game names spoofed: H. Brooke, K. Rabadah, J. Roote, D. Lawrense). **Never boost or pay for this post.** That rule still isn't in learnings.md, as the script reviewer also noted; add it there.
- Length: PASS. 11.0 s, Instagram.
- Caption: PASS. A first line that works alone, checked facts (six then edged next ball: Sky 29/30 Dec; 191, 1-1, Newlands from Sun 3 Jan), a tag line, 5 hashtags with cricket first, one emoji.
- Makes sense: PASS. The cold read matches the intent (see above; the slip catch is accepted).
- Not slop: PASS. Every beat has a job: setup sign, the real six, the real next ball, the amended sign. The lines are specific, with no stock hooks or hype words.
- **Matches the script: FAIL.** The script's last beat has the fan glum and the mate laughing. The video reuses the opening's grinning, arms-up fan and a shocked mate, with only the sign text changed. That is unexplained and not better: the payoff loses its wince, and the last 2 s are the same pose as the first 1.75 s. The other changes are explained and fine: the box reads BROOK v RABADA then NEXT BALL per the script review, the tag is in full format, the full scoreboard shows instead of a zoom (it adds up once the over fix is in), and slip replaces keeper. Fix: on the closing shot give the fan a glum or sheepish face and a slumped or one-handed pose with the amended sign, and have the mate laugh (pointing or holding his belly). The new pose also gives the last beat some movement.
- Narrative and pace: PASS. One story with the payoff last; QA has no still-picture notes; the first second grabs.
- Gut check: PASS. England and SA fans get it at once and it's a quick laugh or wince. A glum fan would make it land harder.
- Rules (font Jersey 15, no promo, real dev gameplay, chiptune, no flashes or wipes, nothing offensive): PASS.

## Verdict: FAIL (round 1)
Three cheap fixes, no re-recording of the balls needed apart from the scoreboard over count:
1. Centre the sign: narrower, centre on x 540, clear of the right-hand zone, in both shots.
2. Closing shot: fan glum, mate laughing, as scripted.
3. Scoreboard: make "new over" true (start at 11.0 ov or fill the over), and log the staged partner and next batter.
Accepted as is: the slip catch in place of the keeper, with the caption's "edged the very next ball behind". Never boost.

---
## Round 2 (re-render, 11.13 s)
Checked: the new contact sheet; full-size frames at 0.5, 2.2, 7.5, 9.5 and 10.4 s; 15 fps strips of 0 to 0.5 s and 8.2 to 8.7 s; a 6 fps strip of ball 2 (4.8 to 7.5 s); a 5 fps strip of the closing shot; silencedetect; `pcc_rig.qa`, which passed with no notes (bright 0.22%); the layout report (ok, no problems, no cuts).

**Round 1 fails:**
1. Sign centred: FIXED. The cream box runs from x 180 to 899, centre 539.5, in both shots, clear of the right-hand zone, on a planted pole at x 540. Each line fits on one line.
2. Closing shot: FIXED. From the sign flip on, the fan is clearly upset, alternating hands on head and slumped with a down-turned mouth. That is a new pose from the arms-up cheering of the opening, so the payoff now has its wince and some movement. The mate's laugh reads more as a jeering, open-mouthed grin with folded arms than as clapping, but "his mate enjoying it" comes across, and the joke doesn't depend on it. The opening fan is cheerful and the mate points off to the right (at nothing in particular, which is minor). The flip is a squash-flip of the prop the script asked for, an action in the scene, not an overlay pop-in or wipe.
3. Scoreboard: FIXED. It goes 38/3, 11.0 ov, "K. Rabadah new over", Brook 16(16), need 371, 11:41. After the six: 44/3, 11.1 ov, Rabadah 2/37 "6", Brook 22(17), need 365. After the wicket: 44/4, 11.2 ov, 3/37 "6 W", D. Lawrense 0(0) in, need 365, 11:44. Every number adds up, and he is out on his 18th ball as in real life. Ball 2 reaches the batter at chest height, so it is visibly short; the late cut is edged and taken diving at slip (accepted in round 1). Partner and next batter are now in the staged log.

**Stage 2, round 2:**
- Hook: PASS
- First frame (characters): PASS
- Music the whole time (no silence over 0.3 s): PASS
- Music fresh: PASS. chip-604428, 155 bpm, minor; its only entry in music-used.csv is this video. chip-438128 is also logged there for this video from round 1, so tidy that row if it was never posted.
- Not broken: PASS
- Readable: PASS
- Centred and tidy: PASS
- Split screens: N/A
- No smash cuts: PASS
- 13 Dec look: PASS
- Ending: PASS
- Varied: PASS, on condition it isn't posted straight after A on Instagram
- Music upbeat, not piercing: PASS
- Gameplay honest: PASS
- Real names: PASS. README rule (Michael, 12 Dec); never boost; the line still has to be added to learnings.md.
- Length: PASS
- Caption: PASS
- Makes sense: PASS
- Not slop: PASS
- Matches the script: PASS
- Narrative and pace: PASS
- Gut check: PASS
- Rules: PASS

## Verdict: PASS (round 2)
Conditions: never boost or pay for it; don't post it straight after A on Instagram; add the real-name line to learnings.md; log the slip catch, partner and next batter as staged.

---
## Michael's change (round 3: "the bowler needs to bowl a short ball then. They were good/full")
Re-recorded as scene ny-brook11, programme m1.L0-7.L1-2. Same situation; both balls had to pitch short (len>=8 m); hit-box guide off. Render is 11.2 s.
Checked: the new contact sheet; 10 fps strips of 1.6 to 3.2 s and 4.6 to 7.0 s; 30 fps crops of the pitch for each delivery (2.0 to 2.8 s and 5.5 to 6.3 s); silencedetect; `pcc_rig.qa` (passed, no notes, bright 0.16%); layout report (ok, no problems, no cuts).
- **Ball 1: short, PASS.** The ball comes down from the bowler and rises into the batter. It reaches him at shoulder to helmet height, where it's hooked in the air for SIX. Field map: "Hook in the air".
- **Ball 2: short, PASS.** It reaches him at chest height outside off, he goes back and cuts, edges it, and it's caught diving at slip ("Late cut", "CAUGHT! Diving catch at Slip"). Short and wide, like the real dismissal; the slip-for-keeper swap was accepted in round 1.
- Caveat: from the behind-the-batter camera, the spot where the ball pitches is hard to see at phone size. You judge the length by the height it arrives at, and both now plainly arrive at chest height or above, not at the pads or thigh. If Michael still reads them as full, the only remaining lever is a bouncer (len>=10).
- **Scoreboard: PASS.** Same sequence as round 2: 38/3 (11.0 ov, new over, need 371, Brook 16(16)), then 44/3 (11.1, Rabada 2/37 "6", Brook 22(17), need 365), then 44/4 (11.2, 3/37 "6 W", D. Lawrense 0(0) in, 11:44). Brook is out on his 18th ball.
- What the change touched:
  - Music: PASS. chip-93317, 150 bpm, major, its only entry; no silence over 0.3 s.
  - Smash cuts: PASS. None in the layout report; both balls run from release to the field map.
  - 13 Dec look: PASS. BROOK v RABADA over ball 1, NEXT BALL over ball 2 from about 5.6 s, tag fixed, both gone on the field views, soft blends.
  - Gameplay honest: PASS. The batter really plays each ball, and the result matches the shot.
  - Makes sense: PASS. "Leave the short ball" now matches two visibly short balls.
  - Matches the script: PASS
  - Gut check: PASS
- Unchanged and still PASS: the opening and closing scenes (sign centred x 180 to 899, upset fan and grinning mate at the end), hook, first frame, caption, length, real names.

## Verdict: PASS (round 3, Michael's change)
Conditions as before: never boost; don't post straight after A on Instagram; real-name line into learnings.md; log the slip catch, partner and next batter as staged; remove unused music rows from music-used.csv (chip-438128, chip-604428) if those renders never went out.
