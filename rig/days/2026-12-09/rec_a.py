# A "First ball nerves": the real first ball of a fresh exhibition Test innings (Aus v NZ), a genuine but late drive (lead 0.04).
# Take selection only: new match each try until the first ball is bowled/out. Logs every try.
import asyncio, sys
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig.record import async_playwright, boot_batting, to_guard, record_ball, HOOK, STATE
lead = float(sys.argv[1]) if len(sys.argv) > 1 else 0.04
async def main():
    async with async_playwright() as p:
        for t in range(12):
            b, pg, errs = await boot_batting(p, "TEST", "AUS", "NZ")
            await pg.evaluate("()=>{window.__kind='drive'}"); await pg.evaluate(HOOK, lead)
            if not await to_guard(pg): print("no guard"); await b.close(); continue
            m = await record_ball(pg, f"d9a{sys.argv[2]}_t{t}", after_result=230); s = await pg.evaluate(STATE)
            print("try", t, "swungAt", await pg.evaluate("window.__swungAt"), m, "after:", s, "errs", errs[:2], flush=True)
            await b.close()
            if s[4] > 0: break
asyncio.run(main())
