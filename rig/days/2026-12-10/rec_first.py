# Challenge take selection: the real FIRST ball of a fresh exhibition Test (AUS v NZ, we bat). New match each try
# until the first ball goes for a boundary. Only the swing timing (lead) is automated. Logs every try.
import asyncio, sys
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig.record import async_playwright, boot_batting, to_guard, record_ball, HOOK, STATE
tag, lead, kind, tries = sys.argv[1], float(sys.argv[2]), sys.argv[3], int(sys.argv[4])
async def main():
    async with async_playwright() as p:
        for t in range(tries):
            b, pg, errs = await boot_batting(p, "TEST", *(sys.argv[5].split("-") if len(sys.argv) > 5 else ("AUS", "NZ")))
            await pg.evaluate(f"()=>{{window.__kind='{kind}'}}"); await pg.evaluate(HOOK, lead)
            if not await to_guard(pg): print("no guard"); await b.close(); continue
            m = await record_ball(pg, f"{tag}_t{t}", after_result=110); s = await pg.evaluate(STATE)
            print("try", t, "swungAt", await pg.evaluate("window.__swungAt"), "msg", m, "after", s, "errs", errs[:2], flush=True)
            await b.close()
            if s[3] >= 4 and s[5] == 1: print("BOUNDARY", f"{tag}_t{t}", flush=True); break
asyncio.run(main())
