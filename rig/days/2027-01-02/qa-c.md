# QA: C "264 at Eden" (2027-01-02-c-eden-264.mp4, 12.37 s)

## Step 1: cold read (contact sheet and Instagram caption only)

- **0-2.5 s:** An Indian fan in a blue shirt stands in a packed stand with his hands on his head. The box says "ROHIT'S 300TH ODI: EDEN GARDENS, TOMORROW." I read it as news: Rohit's 300th ODI is tomorrow at Eden. At about 1.4 s the fan jumps, so something changes. The news is clear from frame 0.
- **2.6-3.6 s:** It cuts to a close-up from behind a batter in light blue, with a tiny tag at the top: "HIGHLIGHTS: 4TH ODI, EDEN GARDENS, 13 NOV 2014". A pale grey box with a dashed outline sits over the stumps and the batter's legs, and I can't tell what it is. The tag is too small to read at phone size. If I manage to read it, I get "a game replaying a 2014 match at Eden".
- **3.6-5.5 s:** The view switches to overhead. A ball goes high toward the top-left boundary, and the game shows "SIX! Lofted on-drive, 98 m". That part is clear and fun.
- **6.1-8.2 s:** The picture dims and freezes. A box types on "264 OFF 173 BALLS. 33 FOURS, 9 SIXES." An Indian fan knows 264 is Rohit's record. The screen never says that, and the batter is never named, so a casual viewer has to work out that these numbers are Rohit's innings.
- **8.2-9.9 s:** On the same frozen frame, the text changes to "DROPPED ON 4." in red. I read that fast, then wait on a still picture.
- **10.2-12.37 s:** Back to the fan, who has his arms up and then points to the side. The box says "FAN: 'THANKS, THISARA.'" I get the joke: thanking whoever dropped him. The screen doesn't name Thisara as the fielder, but "Dropped on 4" just before makes it clear enough. I'd smile, especially as an Indian fan who remembers it.
- **What the text claims:** his 300th ODI is at Eden tomorrow; a 2014 innings at Eden was 264 off 173 with 33 fours and 9 sixes; he was dropped on 4 and the fan thanks Thisara. The caption adds that it was his ODI best, against Sri Lanka.
- **How I'd feel at the end:** a small "ha" and a bit of nostalgia. The middle drags a little: the frozen card runs 3.8 s, and the grey box and tiny tag confuse the footage beat.

**Compared with the intent:** the story matches the script (tomorrow, then the six and the numbers, then the drop and the thanks). Three spots break the cold read: the footage tag can't be read, the grey box over the batter is a "what am I looking at?" moment, and the card never says this was *his ODI best*. That is the link between tomorrow and 2014, and it only appears in the caption.

## Step 2: full QA

| Item | Result | Notes |
|---|---|---|
| Hook | pass | The news is on screen from frame 0 and held to 2.5 s. The fan jumps at about 1.4 s, as round 2 asked. |
| First frame | pass | Opens on the fan in the stand, not the batting view. DRIVE and LOFT are out of shot. |
| Music the whole time | pass | silencedetect (-45 dB, 0.3 s) found no gap. Ends cleanly. |
| Music is fresh | pass | chip-713082, 150 bpm. It appears once in `music-used.csv` (this video). Bright 0.15%, LUFS -14.4. It's in a minor key but upbeat enough. |
| Not broken | **FAIL** | At 2.6-3.6 s the game's hit-box guide (`store.settings.guide`, the dashed translucent box drawn in core.js, about line 18008) covers the stumps and the batter's legs. At 2x crop it takes up about a quarter of the frame and looks like a glitch. It is real game UI, not debug text, but a cold viewer can't tell. |
| Text readable on a phone | **FAIL** | The HIGHLIGHTS tag has caps about 22 px high on a 1920 px frame (about 1.1% of the height, roughly 10 pt on a phone). It sits at y 205-260, on the edge of the top covered zone, and over the umpire and fielders. It's unreadable on a phone. Every other box is large and clear. |
| Centred and tidy | pass | The headline, stat card, "DROPPED ON 4." and the fan box are all centred on the blue line, and so is the tag. The stat card's lines are similar lengths. Layout report: no problems. |
| Ball matches story | pass | A right-handed batter lofts over the leg side toward long-on, matching the real six over wide long-on. The game calls it "Lofted on-drive, 98 m". |
| No smash cuts | pass | From release to SIX! is continuous. The camera switch at about 3.6 s is the game's own. `cuts: []`. |
| 13 Dec look | pass | Full-size footage, no frame. One dialog box that steps and types. It stays clear of the batter and of the game's SIX! call. The box was left off the close-up footage because there's no empty space there, which is correct. Soft blends. |
| Ending | pass | Ends on the fan line, about 2.2 s, with a second fan action (arms up, then pointing). No end card or call to action. |
| Varied | pass | The last two formats were "choose your" and relatable (club). This is a recreated moment on India, and today's A and B are different countries and formats. |
| Gameplay honest | pass | A real shot and result from the dev build. The scoreboard is out of shot, so no numbers can clash. Figures and situation aren't shown, as the script says. |
| Real names | pass (organic only) | Rohit and Thisara appear in the overlays and caption. This post must **never be boosted**. |
| Length | pass | 12.4 s, for Instagram and YouTube. |
| Caption | pass | A first line that works alone, checked facts, a tag-a-mate line, one emoji, 5 hashtags with cricket first and #indvzim as the topical tag. The facts match the checked list. |
| Makes sense (cold read) | **FAIL** | See step 1: the card never says "his ODI best", so the reason Eden matters rests on the caption. The unreadable tag and the grey box add confusion. |
| Intentional, not slop | pass | Every beat has a reason. No hype words or stock hooks. The text is specific. |
| Matches the script | pass | The round 2 changes were applied: headline held to 2.5 s, fan action at about 1.3 s, no box on the close-up, ending about 2.3 s with a second action. The ending now has the fan pointing instead of "laughing, clapping". That's acceptable, though he points at nothing. |
| Narrative and pace | **FAIL** | The still-picture notes: **6.1-8.2 s is fine**, because line 2 types on until about 7.0 s, leaving about 1.2 s of still. **8.2-9.9 s fails**: 1.7 s of one short static line ("DROPPED ON 4.", readable twice in about 1 s) on a frozen, dimmed frame. The picture isn't the point. Together that's 3.8 s on one frozen frame. |
| Gut check | pass after fixes | Indian Instagram fans would watch to the end and get the Thisara line. The drag at 8-10 s and the confusing footage beat are what put that at risk. |
| Slop check | pass | The words, claims, footage and caption are fine. The pace is covered above. |

## Verdict: FAIL (4 items; all are edit fixes except the guide, which needs one re-record)

1. **Narrative and pace, 8.2-9.9 s still.** Hold "DROPPED ON 4." for 1.2 s (8.2-9.4 s) and start the 8-frame blend to the fan at 9.4 s. The video becomes about 11.9 s. Leave 6.1-8.2 s as it is.
2. **Makes sense: the card doesn't say it was his best.** Make the card's first line "HIS ODI BEST: 264 OFF 173." and the second line "33 FOURS, 9 SIXES." (the lines stay similar lengths, same box, line 2 still typing on). The cold viewer then knows whose numbers they are and why Eden matters.
3. **Readability: the HIGHLIGHTS tag.** Make it about 2.5 times bigger (caps at least 50 px). Shorten it so it still fits narrow: "HIGHLIGHTS: EDEN GARDENS, 13 NOV 2014" (drop "4TH ODI"; the caption has it), on two lines if needed: "HIGHLIGHTS:" / "EDEN GARDENS, 13 NOV 2014". Move it down below the top covered zone (top edge at y 300 px or lower) and keep it centred. It stays up for the whole footage beat, 2.6-6.1 s.
4. **Not broken / makes sense: the hit-box guide over the batter.** Re-record the same seed and ball with the guide off (`store.settings.guide = false`). It's drawing only, so the ball and result don't change. Then re-cut the same 2x crop. If a re-record isn't possible today, start the footage at the swing, once the box has gone solid and disappears on contact (build 344). Keep the release in only if the box is gone.

After these fixes, re-run the automated QA and make a new contact sheet. This counts as round 1 of 2.

---

## Round 2 (re-render, 11.73 s): PASS

I checked the new contact sheet, the layout report (`ok`, no problems, `cuts: []`), the automated QA (passed; one still-picture note at 6.1-8.2 s) and 12 extra frames (2.4-11.2 s). The audio has no silence over 0.3 s at -45 dB.

**The round 1 fixes:**
1. **Still at 8.2-9.9 s:** fixed. "DROPPED ON 4." is held about 1.2 s, and the blend to the fan runs at about 9.3-9.6 s. The 6.1-8.2 s note is fine: line 2 types on until about 7.0 s, so the picture is still for only about 1.2 s.
2. **The card didn't say it was his best:** fixed. It now reads "HIS ODI BEST: 264 OFF 173." / "33 FOURS, 9 SIXES." Coming after "ROHIT'S 300TH ODI", "HIS" tells a cold viewer whose innings it is and why Eden matters.
3. **HIGHLIGHTS tag:** fixed. It's two lines, about 52 px, with the top edge at y 300. That's below TikTok's covered area at the top, and it's centred (off by no more than about 6 px, within the shadow). It shows from the hit to the card, about 2.2 s, long enough to read twice. Leaving it off the close-in batting view is the right call: that view lasts under a second and has no empty space.
4. **Hit-box guide:** fixed. The box is gone at 2.8-3.5 s. Chatter is off too. Both are real Settings switches, so the ball and result are unchanged and it's still honest gameplay.

**Other Stage 2 checks, done again:**
- **Music:** now chip-831799 (155 bpm, major). It's logged once (this video), so it's fresh. Bright is 0.13% and LUFS -14.3. It fits the mood better than round 1's track.
- **Hook and first frame:** unchanged, so pass.
- **No smash cuts:** pass. The view changes at about 3.6-4.0 s are the game's own.
- **Look:** pass.
- **Ending:** pass. The fan beat runs about 9.6-11.7 s, with arms up and then the point.
- **Length, caption, names, slop and variety:** pass, as in round 1. Organic only: never boost.
- **Cold read:** pass. It reads as tomorrow's news, the real 2014 six, his best, the drop and the fan's thanks, one beat following the next.
- **Gut check:** pass. Indian Instagram fans would watch to the end and get the Thisara line.

**Nits (not fails; only if there's time, no re-review needed):**
- At 3.8-5.9 s the tag covers the head and body of the straight boundary fielder (only his legs show). He isn't the action, because the ball goes to the left. Moving the tag about 40 px up into the dark band would clear him, if it stays below y 250.
- The card's lines are 26 and 18 characters. That's acceptable, but "33 FOURS AND 9 SIXES." would even them up.
