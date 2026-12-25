# Real consecutive kit bag openings in a fresh career until the first LEGENDARY. Every bag is recorded in part
# (start of the spin and the reveal; the middle of the spin is skipped without recording), the legendary in full.
# Coins are topped up to 1400 before each bag (as moments.kit_pull does) so the balance stays normal.
import asyncio, json, sys
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig.record import async_playwright, boot, adv, Rec
from pcc_rig import moments as MO
async def main():
    log = []
    async with async_playwright() as p:
        b, pg, errs = await boot(p); await adv(pg, 1200); await MO.career(pg)
        await pg.evaluate("(c)=>{store.profile.lk.coins=c;[...document.querySelectorAll('[data-act=tab]')].find(b=>/kit bag/i.test(b.textContent)).click()}", 1400)
        await adv(pg, 500)
        R = Rec(pg, "loot-run")
        await R.run(0.6, "hub")
        for k in range(1, 61):
            await pg.evaluate("(c)=>{store.profile.lk.coins=c}", 1400)
            await pg.evaluate(MO._OPEN if k == 1 else MO._AGAIN)
            r = await pg.evaluate(MO._NEWEST); start = R.n
            if r[1] == 'l':
                await R.run(8.0, f"bag{k}")
            else:
                await R.run(0.7, f"bag{k}"); await adv(pg, 4300); await R.run(2.3, f"bag{k}")
            log.append({"bag": k, "id": r[0], "rar": r[1], "name": r[2], "cat": r[3], "start": start, "end": R.n})
            print(log[-1], flush=True)
            if r[1] == 'l': break
        R.done(); json.dump(log, open("/tmp/rig/clips/loot-run/bags.json", "w"), indent=1); await b.close()
asyncio.run(main())
