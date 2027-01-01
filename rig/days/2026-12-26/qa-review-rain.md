# QA review: rain-delay promos (26 Dec 2026)

Fresh reviewer. Michael asked for these as promos ("the perfect game to play during the rain delays", web address and iOS App Store), so the end card is allowed here and the no-promo rule is set aside. Audience: AU/NZ on TikTok during the Boxing Day Test. Frames checked at full size in /tmp/claude-0/qa5/.

## Shared problem: the end card's App Store line (all three)
- `APP STORE: SEARCH PIXEL CRICKET CLUB` has letters about 20 px tall on a 1080-wide frame, which is about 7 pt on an iPhone. That's below comfortable reading size, and half the size of the web address.
- It's on screen for about 1.2 s in R1 and R2 (it appears at about 9.75 s; the video ends at 11.0 or 10.9 s) and about 1.9 s in R5. That's too short to read twice.
- **Fix:** make that row at least as big as `IN YOUR BROWSER OR ON IPHONE` (letters about 30 px or more). If it doesn't fit, shorten it to `FREE ON THE APP STORE` (the app is free: it's in the Top Free charts). Then hold the finished card at least 2 s after the last row appears (adds about 0.8 s to R1 and R2).
- Everything else on the card is fine: the headline is large, and the web address is big on its own button.

## R1 split: FAIL (easy fixes)
**Cold read:** The top shows rain at the Test and the bottom shows a phone playing the same game in sunshine. A viewer gets "it's raining at the MCG, but I'm still playing on my phone" in one glance. The six on the phone lands, and the end card says no rain in here. It's appealing rather than funny, and clear.
- **Broken frames at the hook:** frames 0 and 1 show the game's `THE FIELD` field-plan panel over the top half, then it snaps away. That flash is a glitch on the very first frame. The end card's blurred background is also taken from that frame, so the panel shows behind the card. **Fix:** start `RAIN` at frame 2 or later (`range(2, 96)`), and build the card from a clean frame.
- End card: the shared fix above.
- Accepted: the top half plays on in the rain (the 31/0 to 35/0 four, then a field view). The box only says "rain", not "play stops", so it's honest. The phone frame makes "MCG vs my phone" readable even though both halves are the game. The phone is small, but `SIX!` is readable.
- Slop and honesty: fine. Three real balls in the phone half, no smash cuts, spoofed names (T. Heed, A. Carree, M. Neeser).

## R2 phones: PASS once the shared end-card fix is made, plus one small fix
**Cold read:** A soaked fan in hour two of a rain delay at the MCG gets his phone out and hits a six. Then an Aussie fan and a Kiwi fan do the same ("ONE MORE OVER...", "SWEET AS. 6 OFF 1."). The umpire calls "PLAY!!" and all three ignore him: "NOBODY NOTICES". It reads instantly with the sound off, it's a relatable fan truth, and it actually gets a smile. It's the most shareable of the three.
- **Fix (small but real):** the phones float on the characters' stomachs, and no hand holds them. In the three-fan shot (7 to 8.5 s), the gold-and-green fan has both hands on his head while his phone hovers at his waist, so it reads as a phone printed on his shirt. Add two skin-coloured hand blocks gripping each phone's sides (or pick a pose with the arms down). For the gold fan at least, drop the hands-on-head pose.
- End card: the shared fix above.
- Accepted: the speech bubbles are part of the drawn scene, and the caption box steps and types as usual. `NOBODY / NOTICES` is one word per line, but the two lines are a matched setup and punchline, so that's fine. The characters come from the game's own renderer. The gameplay on the phones is too small to read, but that's acceptable for this format.

## R5 flip: FAIL (premise contradicts itself)
**Cold read:** The game is raining at 35/0, with the box "RAIN AT THE MCG / PLAY STOPS". It fades to the same scoreboard, batters and score in sunshine, with "IN HERE / IT NEVER RAINS", and the next ball goes for six. A viewer has just watched it rain inside this exact game, with the same HUD and the same match, so "in here it never rains" reads as false. Most would think "huh, so the game's weather cleared?" Also, the DRIVE/LOFT buttons are ready the whole time "play stops". This fails Makes sense.
- **Other problems:** frame 0 has no shot buttons, and they pop in on frame 1. At about 0.5 to 0.7 s, the game's dark shot panel slides in behind the caption box, which overlaps game UI.
- **Fix:** the same idea is already done better by R1, where the phone frame separates the MCG from the game. **Recommend dropping R5.** If Michael wants it anyway, keep the rain the whole way through, since the game really does play on in the rain (R1's top half shows the four at 31 to 35). Text: "RAIN AT THE MCG / PLAY STOPS", then the next ball in the rain goes to the rope with "IN HERE / WE PLAY ON", and the end card "NO RAIN DELAYS". Start the clip after the buttons and shot panel have settled.

## Post first
**R2** (TikTok, AU/NZ, during today's or tomorrow's rain or a break). It's the relatable-fan-truth shape that does best on TikTok, and it gives people a reason to send it to a mate. Post R1 at least 4 hours later, or on Instagram. Skip R5.
