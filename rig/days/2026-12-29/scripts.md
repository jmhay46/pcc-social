# 29 Dec: "Tuesday nets v Saturday" (split screen; TikTok first, then Instagram; universal)

One sentence: at Tuesday training he hits the ball for six; on Saturday the very same ball, swung at too early, knocks his stumps over (setup: two days side by side; turn: the same ball arrives in both; payoff: six up top, bowled below, and his walk-off excuse "felt great in the nets").

Footage: one real delivery from the dev build (scene `nets-v-saturday`, a club one-dayer, first ball of the innings), played two ways by the rig's own `also`: top half swung on time (loft), bottom half swung early (drive). Same seed, so the same ball from the same bowler. Each half is a tight crop of the TV batting view (batter, stumps, bowler running in), above the DRIVE/LOFT buttons and below the scoreboard, so no buttons and no score are ever shown. Only the swing timing is automated. Staged: the "Tuesday nets" label (it's a match delivery).

Layout: frame split at y 960 by a thin ink line. One cream dialog box sits on the seam (centred, about 150 px tall), complete on frame 0: line 1 "TUESDAY NETS" with a small pixel arrow pointing up, line 2 "SATURDAY, BALL ONE" with an arrow pointing down. The box stays up the whole video and steps once to the closing line.

| Sec | Top half (Tuesday nets) | Bottom half (Saturday) | Box | Viewer thinks |
|---|---|---|---|---|
| 0-1 | Bowler already in his last strides, about 0.8 s from release (run-up before that cut off) | The same bowler, same moment | TUESDAY NETS ▲ / SATURDAY, BALL ONE ▼ (complete on frame 0) | "Training v the weekend. I know where this is going." |
| 1-2 | Ball released; batter waits, then lofts it on time | Same ball; batter is already through his shot as it arrives | same | "He's way early down there." |
| 2-3 | Clean hit, ball climbs | Ball beats the bat and hits the stumps, bails fly | same | "Ha. Bowled." |
| 3-6 | The six carries (flight sped up with style.ramp so it lands inside about 2 s), game's own SIX call | Game's own BOWLED call and the result line; held | same | "Six up top, bowled down here. Classic." |
| 5.5-8.5 | Both halves dim right after the SIX call (no extra hold) | | box steps once to the closing line: FELT GREAT / IN THE NETS. | The walk-off excuse every club batter has said. Laughs; tags the mate who's a net legend. |

Total about 8.5 s (round 2: hold cut, closing line changed per review-script.md). Something new at least every 1.5 s (release, swing, contact/bowled, six call, closing line).
Ending: the closing line over the dimmed last frame; no end card, no call to action.
Music: `music.pick()` fast chiptune, 150+ bpm, from frame 0 to the last. SFX: bat crack (top), stumps (bottom), from the game's own results.
Caption: Middled it all week at training 😭 #cricket #clubcricket #cricketlover #videogames #pixelart
Apps: TikTok (Australia and NZ club cricketers; universal) and Instagram. No YouTube (slot full until 31 Dec). No voice.

## Changes after the first cold read (qa-review.md): "Backyard v Saturday"
The first cut failed the cold read: the "Tuesday nets" half was a full match (fielders, crowd, a six into the field view), the duck landed before the six, and the top half switched to the overhead camera. So:
- Top half is now Road to Glory's own **Backyard** level (the game's backyard: house, fence, wheelie bins, Lachy bowling): a real lofted six, the game's own call "SIX! Onto the shed roof!". The backyard stays on the batting view, so both halves keep the same camera. Box line 1: IN THE BACKYARD (arrow up).
- Different deliveries now (no "same ball" claim anywhere).
- Order: the top plays first (release 0.7 s, SIX! at 2.3 s), then the bottom (release 3.4 s, BOWLED! at 4.0 s): setup, then payoff. Until its run-up starts, the bottom half holds on its bowler at the top of his run (1.7 s).
- Ending: GOLDEN DUCK. at 5.0 s (true: bowled first ball he faced), then the box adds FELT GREAT IN / THE BACKYARD. at 6.2 s, over both halves dimmed. 8.0 s.
- Caption: Unbeatable in the backyard, though 🏡 #cricket #clubcricket #backyardcricket #videogames #pixelart
| Sec | Top (backyard) | Bottom (Saturday) | Box |
|---|---|---|---|
| 0-0.7 | Lachy running in | Club bowler at the top of his run | IN THE BACKYARD ▲ / SATURDAY, BALL ONE ▼ |
| 0.7-2.3 | Lofted straight, SIX! Onto the shed roof! | (holds) | same |
| 2.3-3.4 | SIX! held | Bowler runs in, releases | same |
| 3.4-4.5 | | Very late swing, BOWLED!, stumps everywhere | same |
| 5.0-6.2 | both dim | | GOLDEN DUCK. |
| 6.2-8.0 | | | GOLDEN DUCK. / FELT GREAT IN / THE BACKYARD. |
