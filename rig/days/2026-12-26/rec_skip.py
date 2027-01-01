# 26 Dec 2026: record "skip the rain" (Michael: pivot #5 to "at least in our game we can skip the rain"). The game's own
# rain break: drizzle on ball 1 (scene rain option), then the game's "Rain stops play" screen with its button "Wait for
# the rain to clear" pressed, "Play resumes", "Back out", and the next ball. Drawn recording, seeded scene.
import sys, json, asyncio; sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import scene as S
from pcc_rig.record import async_playwright, Rec, adv
SPEC = json.load(open("/home/claude/pcc-social/rig/scenes/bd26-rain.json"))
SPEC["rain"] = {"at": 0, "drizzle": 1, "cur": 0.5, "lost": 2, "outcome": "resume"}
CLICK = """(t)=>{const b=[...document.querySelectorAll('button')].find(x=>x.offsetParent&&x.textContent.toLowerCase().includes(t));if(b){b.click();return b.textContent}return null}"""
SHOW = """()=>[...document.querySelectorAll('button')].filter(x=>x.offsetParent).map(x=>x.textContent.trim()).slice(0,8)"""
async def main(base=1, br=None, lead2=0.12):
    sc = S.parse_spec(SPEC); br = br or {}
    async with async_playwright() as p:
        pg = await S.Page(p, fast=False).open(base)
        await pg.scene(sc, base, br)
        r1, _ = await pg.ball(dict(sc["play"][0], lead=0.17, hold=60), "skip-b1")
        print("ball 1:", r1 and S.summary(r1))
        rec = Rec(pg.pg, "skip-rain")
        for i in range(150):
            await rec.frame()
            if i % 10 == 0:
                bs = await pg.pg.evaluate(SHOW)
                if any("rain to clear" in b.lower() for b in bs):
                    break
        for _ in range(45): await rec.frame()
        print("buttons:", await pg.pg.evaluate(SHOW))
        print("clicked:", await pg.pg.evaluate(CLICK, "rain to clear"))
        for _ in range(55): await rec.frame()
        print("buttons:", await pg.pg.evaluate(SHOW))
        print("clicked:", await pg.pg.evaluate(CLICK, "back out") or await pg.pg.evaluate(CLICK, "continue"))
        for _ in range(20): await rec.frame()
        rec.done()
        r2, _ = await pg.ball({"swing": "loft", "lead": lead2, "hold": 70}, "skip-b2")
        print("ball 2:", r2 and S.summary(r2))
        await pg.close()
asyncio.run(main())
