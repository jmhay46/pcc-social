import sys, asyncio; sys.path.insert(0, '/home/claude/pcc-social/rig')
from pcc_rig.record import async_playwright, boot, adv, Rec
async def m():
    async with async_playwright() as p:
        b, pg, errs = await boot(p); await adv(pg, 2500)
        R = Rec(pg, 'v1-title'); await R.run(3.5); R.done(); await b.close()
asyncio.run(m())
