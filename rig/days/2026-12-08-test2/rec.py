# Test run 2 recordings. a: first over of an exhibition Test, Aus v NZ, every ball in order, on-time drive (lead 0.17).
# b: T20 exhibition, ball 1 early swing (0.30), ball 2 late (0.04), then on-time lofts (0.11) until a boundary (max 5).
import asyncio, sys
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig.record import async_playwright, boot_batting, adv, to_guard, record_ball, HOOK, STATE
which = sys.argv[1]
async def main():
    async with async_playwright() as p:
        if which == "a":
            b, pg, errs = await boot_batting(p, "TEST", "AUS", "NZ")
            await pg.evaluate("()=>{window.__kind='drive'}"); await pg.evaluate(HOOK, 0.17)
            for k in range(9):
                if not await to_guard(pg): print("no guard", await pg.evaluate(STATE)); break
                m = await record_ball(pg, f"t2a_b{k}"); s = await pg.evaluate(STATE)
                print("ball", k, m, "after:", s, flush=True)
                if s[4] > 0 or s[5] >= 6: break
        else:
            b, pg, errs = await boot_batting(p, "T20", "IND", "AUS")
            await pg.evaluate("()=>{window.__kind='loft'}")
            plan = [0.30, 0.04, 0.11, 0.11, 0.11, 0.11, 0.11]
            for k, lead in enumerate(plan):
                await pg.evaluate(HOOK, lead)
                if not await to_guard(pg): print("no guard", await pg.evaluate(STATE)); break
                m = await record_ball(pg, f"t2b_b{k}"); s = await pg.evaluate(STATE)
                print("ball", k, "lead", lead, "swungAt", await pg.evaluate("window.__swungAt"), m, "after:", s, flush=True)
                if k >= 2 and m and ("SIX" in str(m[1]).upper()): break
                if s[4] > 0 and k >= 2: break
        print("errors:", errs[:3]); await b.close()
asyncio.run(main())
