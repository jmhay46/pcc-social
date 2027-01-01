# A retake after cold read ("no danger, so what?"): fresh first overs in new matches, every ball in order. Same on-time
# swing for the whole over; take selection only (pick the over with real danger). Stops at a wicket.
import asyncio, sys
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig.record import async_playwright, boot_batting, to_guard, record_ball, HOOK, STATE
tag, lead, kind = sys.argv[1], float(sys.argv[2]), sys.argv[3]
async def main():
    async with async_playwright() as p:
        b, pg, errs = await boot_batting(p, "TEST", "AUS", "NZ")
        await pg.evaluate(f"()=>{{window.__kind='{kind}'}}"); await pg.evaluate(HOOK, lead)
        for k in range(9):
            if not await to_guard(pg): print("no guard", await pg.evaluate(STATE)); break
            m = await record_ball(pg, f"{tag}_b{k}"); s = await pg.evaluate(STATE)
            print("ball", k, m, "after:", s, flush=True)
            if s[4] > 0 or s[5] >= 6: break
        print("errors:", errs[:3]); await b.close()
asyncio.run(main())
