# B "Six or out?": T20 Aus v NZ, on-time lofts (lead 0.11), every ball in order; keep going to find a high hit near the rope.
import asyncio, sys
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig.record import async_playwright, boot_batting, to_guard, record_ball, HOOK, STATE
tag = sys.argv[1]
async def main():
    async with async_playwright() as p:
        b, pg, errs = await boot_batting(p, "T20", "AUS", "NZ")
        await pg.evaluate("()=>{window.__kind='loft'}"); await pg.evaluate(HOOK, 0.11)
        for k in range(14):
            if not await to_guard(pg): print("no guard", await pg.evaluate(STATE)); break
            m = await record_ball(pg, f"{tag}_b{k}", after_result=60); s = await pg.evaluate(STATE)
            print("ball", k, m, "after:", s, flush=True)
        print("errors:", errs[:3]); await b.close()
asyncio.run(main())
