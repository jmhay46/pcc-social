# The same pitch getting older: one still per stage (the game's own wear, set by how many balls the match has had).
import asyncio, json, os, sys; sys.path.insert(0, "/home/claude/pcc-social/rig")
os.environ.setdefault("PCC_PUBLIC", "/tmp/old/1070/public/")
from pcc_rig import scene as S
from playwright.async_api import async_playwright
OUT = "/tmp/rig/wear/"; os.makedirs(OUT, exist_ok=True)
async def main():
    sp = json.load(open("/home/claude/pcc-social/rig/scenes/nb-turn.json")); sp.update(view="modern", inn=1, day=1, dayBalls=0, target=0, score="0/0", overs="0.0", you={"pos": 1, "runs": 0, "balls": 0}, partner={"pos": 2, "runs": 0, "balls": 0}, total=0); sp["play"] = []
    async with async_playwright() as p:
        pg = await S.Page(p, fast=False).open(1)
        for j, t in enumerate(range(0, 2251, 150)):
            await pg.scene(S.parse_spec(sp), 1, {}); await S.to_guard(pg.pg)
            g = await pg.pg.evaluate("(t)=>{game.total=t;return [Math.round(gradeNow()),game.cond.pitch]}", t)
            await S.adv(pg.pg, 100); await pg.pg.evaluate("()=>{recal();startDelivery()}"); await S.adv(pg.pg, 350); await pg.pg.screenshot(path=f"{OUT}{j:02d}.png"); print(j, t, g, flush=True)
        await pg.close()
asyncio.run(main())
