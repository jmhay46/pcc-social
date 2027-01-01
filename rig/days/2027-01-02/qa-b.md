# QA: B "His bat" (2027-01-02-b-his-bat.mp4, 10.57 s, TikTok)

## Step 1: cold read (contact sheet + TikTok caption only)

- **0-1.5 s:** A drawn backyard in daylight: house, paling fence, wheelie bins. A kid in red stands at the stumps with the bat; a blond kid in green stands next to him with his hand out. Box: LACHY: "MY BAT YET?" / KID: "ONE MORE BALL." I get it at once: it's the kid with the bat who never gives it up. Relatable, and it's there from frame 0.
- **1.5-3.5 s:** Soft blend into the game's batting view (the same backyard idea, with the DRIVE / LOFT buttons). The batter hits it; "FOUR! Cracked into the fence". The "one more ball" box stays on until the hit. Read: that's his "one more ball", and it went for four.
- **3.5-6.5 s:** Box changes to LACHY: "NOW?" / KID: "ONE MORE." Another ball, another FOUR ("Nearly took out the BBQ"). Read: he keeps going and keeps hitting fours. Fine, it builds.
- **6.5-8 s:** Back to the drawn yard, washed in yellow-olive with a pale pink-grey sky. Same pose, same box. I read it as "later in the day", but only just: it looks more like a colour filter than sunset.
- **8-10.5 s:** Night, stars, a lit window. The kid is still at the stumps. Lachy is now a green-and-blond sprite turned on its side, **floating in mid-air at the kid's head height**, cut off by the right edge of the frame, with "z z z" coming out next to his face. Box: KID: "LAST ONE."
- **What the text claims:** he's been told it's Lachy's turn all day and keeps saying one more; by night his mate has fallen asleep and he's still saying "last one". The caption says the same thing: "It's his bat, so he's batting till dark".
- **How I'd feel at the end:** the joke lands up to the dusk beat. The last beat, which is the punchline, looks broken. A sideways kid hanging in the air beside the batter's head reads as a glitch or as "what am I looking at?", not as a mate asleep on the grass. It's also right under TikTok's like and comment buttons, so on a phone you'd hardly see him. I'd feel "huh?" rather than laugh.

## Step 2: compare with the script's intent

The script wants: one more ball, two real fours, dusk, then night with **Lachy asleep on the grass**, Zs drifting up, and the kid tapping the bat: "LAST ONE." The cold read matches everything up to dusk. It doesn't match the payoff: nobody would read Lachy as "asleep on the grass". He reads as a floating, rotated sprite. So **Makes sense fails** on the last beat.

## Stage 2 checklist

| Item | Result | Notes |
|---|---|---|
| Hook (first 2 s) | PASS | The tension is on screen from frame 0. |
| First frame not the batting view | PASS | Opens on the drawn backyard with both kids. |
| Music the whole time | PASS | No silence over 0.3 s (silencedetect -45 dB); it runs to the end. |
| Music fresh / fits | PASS | chip-552050, 155 bpm, major, first use in music-used.csv; bright 0.1%. |
| Not broken | **FAIL** | (a) The night Lachy sprite floats, rotated, at head height, and its legs are cut off by the right frame edge. (b) A stray thin black bar sits top right of the game footage from about 1.5 s to 6.7 s (about x 940-1060, y 125-140 on the 1080 frame), probably left over from hiding the mission tag. |
| Text readable, inside the safe area | PASS, with a note | The box is always clear of the bottom caption zone and the right rail, and stays up at least 2.5 s each time. The text is on the small side but readable. |
| Text centred and tidy | PASS | The box is centred on the blue line in every frame; one box; no words left hanging; layout report is clean. |
| Nothing covers the action / key picture in a covered area | **FAIL** | Sleeping Lachy, the payoff's key picture, sits almost entirely inside TikTok's right-rail area (x about 870-1080, y about 44-52% of the height). In the day scene, Lachy's outstretched arm is also under the rail. The Zs start over his face. |
| Ball matches the story | PASS | Two real fours; no claim about the ball's length. |
| Same batting hand (drawn kid vs game batter) | **FAIL (reject by default)** | The game batter is right-handed (seen from behind, facing the off side on screen right). The drawn kid holds the bat in his LEFT hand, on the leg side of the stumps, which reads as a left-hander's pose. Not certain, so it's failed by default. |
| No smash cuts | PASS | Both balls run on to the FOUR call; `cuts` is empty. |
| 13 Dec look | PASS | Full-size footage, one dialog box that steps to new text and types it on, 8-frame soft blends, no wipes or pop-ins. |
| Ending | PASS as a structure | Ends on "LAST ONE.", no end card or call to action. The content of that beat fails (see above). |
| Night ending keeps moving (script reviewer's condition) | PASS, with a note | The Zs rise the whole time from 8 to 10.5 s (checked at 10 fps), and the kid lifts his arm and the bat around 9.2-9.4 s. But that arm lift runs into Lachy's floating head, which makes the glitch look worse. |
| "NOW?" / "ONE MORE." on screen at least 1.5 s | PASS | Typed on at about 3.75 s; stays until about 7.9 s (about 4 s). |
| Mission tag hidden | PASS, with a note | No mission text shows, but see the stray black bar top right (Not broken). |
| Gameplay honest | PASS | Real balls, real result calls. |
| No real names | PASS | |
| Length 8-12 s | PASS | 10.57 s. |
| Caption | PASS | Short, one emoji, 5 hashtags with cricket first. It matches the video. |
| Makes sense (cold read) | **FAIL** | The payoff reads as a glitch, not a mate asleep on the grass. |
| Intentional, not slop | PASS except the payoff | Every beat has a reason. |
| Matches the script | **FAIL** | Lachy isn't "asleep on the grass". The dusk beat has no orange sky and Lachy doesn't have his hands on his hips; it reads as a tint. Ball 2's call is "Nearly took out the BBQ", not "Clattered the wheelie bins": that's the game's own real call, so it's fine. |
| Narrative and pace | PASS | Something new at least every 1.5 s; the QA tool has no still-picture notes. |
| Gut check | **FAIL** | The ending is the joke, and it currently reads as broken, partly hidden by TikTok's buttons. |
| Slop check | PASS | No stock hooks or hype words; the lines sound like real kids. |

## Verdict: **FAIL** (round 1)

Fixes, in order:

1. **Sleeping Lachy (the payoff).** Put him ON the grass: lying flat along the ground to the LEFT of the kid or in front of the stumps, at about foot level (y about 1150-1250 on the 1080x1920 frame). Keep him fully inside the frame and clear of the right rail (x under about 860) and of the dialog box. Start the Zs just above his head, not over his face, and let them drift up into open grass or the fence. Make sure the kid's bat tap at 9.2 s doesn't touch him.
2. **Same batting hand.** Redraw or mirror the drawn kid so he holds the bat in his RIGHT hand, on screen left, like a right-hander at guard facing the camera. Do this in all three drawn scenes so he matches the right-handed game batter. (Or, if the game batter is actually set up left-handed, say so and record a left-handed batter instead.)
3. **Day scene, Lachy's arm.** Bring Lachy in a little (or shorten the arm) so his hand stays clear of the right rail (x under about 860).
4. **Stray black bar top right** of the game footage (about x 940-1060, y 125-140, from about 1.5 to 6.7 s): cover it with sky when hiding the mission tag, or crop it out.
5. **Dusk beat.** Make it read as sunset: an orange or pink sky and a warmer drawn scene rather than an olive wash over everything, and Lachy with his hands on his hips as the script says. This helps the "time's passing" read.

Re-render, re-run the automated QA and rebuild the contact sheet. Then check the night frames at 10 fps (Lachy on the grass, the Zs clear of his face, nothing in the right rail) and compare the drawn kid's bat hand with the game batter.

---

## Round 2 (re-render, 10.57 s, music chip-728435)

What I checked: the new contact sheet, the layout report (clean, no cuts), the automated QA (passed, bright 0.14%, no notes), silencedetect (no gaps), the night section at 10 fps (8-10.57 s), and full frames at 0.3, 7.2, 9.0 and 9.3 s plus the top strip at 4.5 s.

| Round 1 fail | Round 2 | Notes |
|---|---|---|
| 1. Sleeping Lachy floating in the right rail | **Still FAIL (new problem)** | He now lies on the grass, fully in frame and out of the rail. But he's drawn on top of the stumps, the kid's feet and the bat: the stumps poke through his head, and the bat is hidden. The Zs rise straight up over the kid's red shirt and shorts instead of open space, so they're hard to see. The payoff reads as a pile of overlapping sprites, and a cold viewer could fairly think "what am I looking at?" |
| Script condition: a bat tap in the night ending | **FAIL** | The Zs do rise the whole time. But the bat is hidden under Lachy, so there's no visible bat tap; the only movement is the kid lifting his other arm (screen right) around 9.3 s. |
| 2. Same batting hand | PASS | The kid is mirrored in all drawn scenes: bat in his right hand, on screen left, which matches the right-handed game batter. |
| 3. Lachy's arm in the right rail (day) | PASS | Lachy is moved in and clear of the rail, or at most at its very edge. "MY BAT YET?" still reads through the text. |
| 4. Stray black bar top right | PASS | Gone (top strip at 4.5 s is clean sky). |
| 5. Dusk | PASS | Orange sunset sky, a light warm wash; it reads as "later". |
| Music | PASS | chip-728435 is a first use; 150 bpm; no gaps. It's in a minor key, which is a little less bright than ideal for a light joke, but it's still upbeat. |
| Everything else from round 1 | PASS | Hook, first frame, one centred box, soft blends, no cuts, real fours, "NOW?"/"ONE MORE." about 4 s, 10.57 s, caption. |

### Round 2 verdict: **FAIL**

This was the last round, so under the criteria it goes to Michael marked **"did not pass QA"**. The one reason is the night payoff (Lachy drawn over the stumps, the bat and the kid's feet; Zs over the kid; no visible bat tap).

The exact fix (a small one): move sleeping Lachy left so he lies entirely left of the stumps at foot level, about x 60-330 with his head at the right end, y at the kid's feet line (about 1230-1290), above the box. Let the Zs rise from his head into the open grass and fence on the left (x about 300-360), not over the kid. Keep the bat (screen left, next to the stumps) uncovered so the tap at 9.2 s is visible. If he doesn't fit, scale Lachy to about 85%. Everything else can stay as it is.

---

## Extra check (past the two-round limit; to be reported to Michael as such)

**PASS.** The night ending is fixed. Sleeping Lachy is scaled down and lies on the grass entirely left of the stumps at the kid's foot line, fully in frame and clear of the right rail and the box. The Zs rise continuously from his head into open grass (checked at 10 fps, 8-10.57 s). The bat is uncovered and visibly lifts and taps around 9.2 s. The ending now reads plainly as "mate asleep, kid still batting: LAST ONE."

Nothing else changed in the picture (day, both balls, dusk frames match round 2). Length 10.57 s; layout report clean with no cuts; automated QA passed (bright 0.2%); no silence over 0.3 s.

One change not mentioned: the music is a new track, chip-784227 (150 bpm, dorian). It's a first use and upbeat, so it passes.
