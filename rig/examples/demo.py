"""End-to-end example and smoke test: record real deliveries in an exhibition match on the dev build,
pick the best hit, and cut a 12-second vertical video with a hook, a callout, game music and an end card.

  cd rig && python3 examples/demo.py record     # ~3 to 5 minutes
  cd rig && python3 examples/demo.py edit /tmp/rig/demo.mp4
  cd rig && python3 -m pcc_rig.qa /tmp/rig/demo.mp4

Copy this file as the starting point for a day's video, then change the idea.
"""
import asyncio, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pcc_rig.record import async_playwright, boot, adv, to_guard, record_ball, HOOK, SETUP_EX, RENAME
from pcc_rig import edit as E
from pcc_rig import music as M
from pcc_rig.endcard import EndCard

BALLS = 4


async def record():
    async with async_playwright() as p:
        b, pg, errs = await boot(p)
        await adv(pg, 800)
        await pg.evaluate(RENAME, {"team": "ENG", "slot": 0, "name": "Pixel Legend"})  # spoofed name
        await pg.evaluate(SETUP_EX, {"fmt": "T20", "my": "ENG", "opp": "AUS"})
        await adv(pg, 200)
        await pg.evaluate("MACT.exgo()")
        await pg.evaluate(HOOK, 0.17)               # swing on time; the game decides where it goes
        for k in range(BALLS):
            if not await to_guard(pg):
                break
            print("ball", k, await record_ball(pg, f"demo_b{k}"), flush=True)
        print("errors:", errs[:3])
        await b.close()


def best_ball():
    """The recorded ball with the most runs off it."""
    best, score = None, -1
    for k in range(BALLS):
        c = f"demo_b{k}"
        if not os.path.isdir(os.path.join(E.CLIPS, c)):
            continue
        m = E.meta(c)
        runs = [x[3] for x in m if x]
        r = max(runs) - min(runs) if runs else 0
        if r > score:
            best, score = c, r
    return best, score


def make(out):
    clip, runs = best_ball()
    print("using", clip, "runs", runs)
    r = E.result_frame(clip)
    shot = E.seq(clip, max(0, r - 120), r + 45)            # real time, 4 s before the result to 1.5 s after
    hook = [shot[-30]] * 0                                  # (a held "payoff first" frame could go here)
    end = 90                                                # end card, 3 s
    frames = hook + shot
    n = len(frames) + end
    hook_txt = E.caption("Can you clear the rope?", 62)   # use "\n" to choose a line break
    callout = E.pill(f"+{runs}" if runs else "DOT BALL", 150)
    card = EndCard(cta="Can you do better?")          # the designed end card; never a plain screen
    last = E.fr(*frames[-1])

    def draw(i):
        if i < len(frames):
            im = E.fr(*frames[i])
            if i < 75:  # hook text for the first 2.5 s, inside the safe area
                E.paste(im, hook_txt, E.W / 2, 330, E.pop(i))
            if i >= len(frames) - 45:
                E.paste(im, callout, E.W / 2, 760, E.pop(i - (len(frames) - 45)))
            return im
        k = i - len(frames)
        return E.wipe(last, card.frame(k), (k + 1) / 12) if k < 12 else card.frame(k)

    mix = E.Mix(n)
    track, info = M.pick("demo", mood="fast")
    E.music_bed(mix, track, n, vol=0.55)
    hit = next((i for i, (c, f) in enumerate(frames) if E.meta(c)[int(f)] and E.meta(c)[int(f)][0] == "field"), None)
    if hit:
        mix.put(E.load_wav(M.sfx("bat")), hit - 2, 0.8)
    if runs >= 4:
        mix.put(E.load_wav(M.sfx("six")), len(frames) - 45, 0.6)
    E.sheet(n, draw, [0, 15, 45, 75, len(frames) - 40, len(frames) - 10, len(frames) + 6, n - 1], out.replace(".mp4", "-preview.png"))
    E.render(out, n, draw, mix)


if __name__ == "__main__":
    if sys.argv[1] == "record":
        asyncio.run(record())
    else:
        make(sys.argv[2] if len(sys.argv) > 2 else "/tmp/rig/demo.mp4")
