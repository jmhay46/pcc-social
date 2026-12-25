# Record N consecutive real deliveries in one fresh exhibition Test (AUS v NZ, we bat), swing timing automated only.
# usage: rec_bat.py tag lead kind nballs [first_only]
import asyncio, sys
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig.record import async_playwright, boot_batting, to_guard, record_ball, HOOK, STATE
tag, lead, kind, nb = sys.argv[1], float(sys.argv[2]), sys.argv[3], int(sys.argv[4])
async def main():
    async with async_playwright() as p:
        b, pg, errs = await boot_batting(p, "TEST", "AUS", "NZ")
        await pg.evaluate(f"()=>{{window.__kind='{kind}'}}"); await pg.evaluate(HOOK, lead)
        for i in range(nb):
            if not await to_guard(pg): print("no guard"); break
            m = await record_ball(pg, f"{tag}_b{i}", after_result=90); s = await pg.evaluate(STATE)
            print("ball", i, "swungAt", await pg.evaluate("window.__swungAt"), "msg", m, "after", s, "errs", errs[:2], flush=True)
        await b.close()
asyncio.run(main())
