# Scripts v2 (10 Dec evening test), after script review round 1

Crease view = the game's batting camera; overhead = the game's own field view after contact. All text centred; gold pill = main line, cream = second line.

## Script 1: "Fifty. Then out next ball." (topical parallel: news vs me). Story: in Perth today a batter made fifty and was out the very next ball; in the game, the same thing happens to me.
Fact check: theScore/AFP, 10 Dec: Cummins reached 50 with a drive to a standing ovation and was out next ball, thick edge to gully off Jamieson (https://www.thescore.com/news/3680270/clayton-out-for-144-cummins-gets-ovation-as-australia-make-379). No name on screen.
Recording: exhibition Test AUS v NZ; the game's Sim over until a batter is 44-49; then live whenever he's on strike. The boundary that takes him to 50 must be on balls 1 to 5 of the over (he keeps strike), and the dismissal must be his very next ball (game ball count +1, same batter, both visible on the scoreboard). Swing timing automated only: lofts (lead 0.12) to 50; the next ball an early drive (lead 0.30), a real swing; logged as chosen timing. Any dismissal counts; text follows the game's banner. Budget 25 minutes; fallback: drop (never relabel a later ball as "next ball").

| Time | On screen | Text | Viewer thinks |
|---|---|---|---|
| 0.0-2.0 | crease view, scoreboard shows him on 46-49, bowler in the last strides; from 1.0 the ball arrives and he lofts it | gold "PERTH TODAY: FIFTY," / cream "THEN OUT NEXT BALL." (2.0 s) | "ha, that happened" |
| 2.0-2.4 | game's overhead view starts, ball in the air | gold "ME ON 4X:" (real score) | "here we go" |
| 2.4-3.6 | ball racing to the rope (ramped, continuous) | same | tension |
| 3.6-5.0 | FOUR!, the game's fifty celebration left clear | gold "FIFTY." from 3.8 to 5.0, placed clear of the celebration | "nice" |
| 5.0-5.5 | cut to the next ball: crease view, bowler already in the delivery stride | gold "NEXT BALL." | "oh no" |
| 5.5-6.1 | he swings | same | |
| 6.1-7.5 | overhead or crease (whatever the game shows), continuous, ramped | same | dread |
| 7.5-9.0 | the game's dismissal banner | gold "GONE." | laughs, "so cricket" |
| 9.0-10.5 | stamp ending over the dimmed dismissal frame; "Tag the mate who does this" fades in at 9.4 | stamp | |
Caption: `Fifty. Then out next ball 😭 #cricket #videogames #pixelart #cricketlover #ausvnz`
Style: transition not rise or iris (cut between the two balls); ending stamp. Format log: "topical parallel (news vs me)".

## Script 2: "Hit me for four? Next ball." (revenge). Story: he hits me for four; next ball I bowl him.
Recording: exhibition T20 AUS v NZ, we bowl. Tap timing automated only (Bowl tap, run-up bar, release bar); line and length come from the normal tap point, logged. The four must be on balls 1 to 5 of the over and the same batter must face the next ball (ball count and batter score visible on both deliveries). Use whatever camera the game shows after contact, continuous and ramped. Budget 25 minutes; fallback: drop.

| Time | On screen | Text | Viewer thinks |
|---|---|---|---|
| 0.0-1.0 | from bat contact, the game's view of the ball racing to the rope (ramped) | gold "HE HIT ME FOR FOUR." / cream "WATCH THE NEXT BALL." | "ouch, and?" |
| 1.0-2.0 | FOUR banner, scoreboard +4 | same | promise of revenge |
| 2.0-2.4 | cut to the next ball, meters ready | gold "NEXT BALL." | "revenge?" |
| 2.4-3.6 | run-up and the three taps, ramped, continuous | same | |
| 3.6-4.6 | the ball goes down the pitch, normal bowling framing (no crop) | same | tension |
| 4.6-6.5 | stumps fly, BOWLED banner | gold "BOWLED HIM." from 4.9 | satisfaction |
| 6.5-10.0 | full end card (animated: fireworks, cheering characters) | card | "I want to bowl" |
Caption: `Hit me for four? Next ball 😤 #cricket #videogames #pixelart #bowling #ausvnz`
Style: transition cut between the two balls; ending card (if Script 1 posts first, the last two endings will be stamp and ribbon, so card is new). Format log: "revenge".
