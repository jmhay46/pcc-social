# Real consecutive kit bag openings in a fresh career until the first LEGENDARY. Every bag is recorded in part
# (start of the spin and the reveal; the middle of the spin is skipped without recording), the legendary in full.
# v2 (QA: coins must add up): start at 3000 coins, no top-up, so the balance drops 200 a bag on screen. First two bags and the legendary in full; bags between: start of spin and reveal.
import asyncio, json, sys
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig.record import async_playwright, boot, adv, Rec
from pcc_rig import moments as MO
async def main():
    log = []
    async with async_playwright() as p:
        b, pg, errs = await boot(p); await adv(pg, 1200); await MO.career(pg)
        await pg.evaluate("(c)=>{store.profile.lk.coins=c;[...document.querySelectorAll('[data-act=tab]')].find(b=>/kit bag/i.test(b.textContent)).click()}", 3000)
        await adv(pg, 500)
        R = Rec(pg, "loot-run2")
        await R.run(0.6, "hub")
        for k in range(1, 15):
            await pg.evaluate(MO._OPEN if k == 1 else MO._AGAIN)
            r = await pg.evaluate(MO._NEWEST); start = R.n
            if r[1] == 'l' or k <= 2:
                await R.run(8.0, f"bag{k}")
            else:
                await R.run(0.7, f"bag{k}"); await adv(pg, 4300); await R.run(2.3, f"bag{k}")
            log.append({"bag": k, "id": r[0], "rar": r[1], "name": r[2], "cat": r[3], "start": start, "end": R.n})
            print(log[-1], flush=True)
            if r[1] == 'l': break
        R.done(); json.dump(log, open("/tmp/rig/clips/loot-run2/bags.json", "w"), indent=1); await b.close()
asyncio.run(main())
