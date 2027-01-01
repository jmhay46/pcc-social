# b retake: early swing (drive, 0.30), late swing (cut-like late, loft 0.03), then on-time lofts (0.14) until a boundary (max 6 more).
import asyncio, sys
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig.record import async_playwright, boot_batting, to_guard, record_ball, HOOK, STATE
tag = sys.argv[1]
async def main():
    async with async_playwright() as p:
        b, pg, errs = await boot_batting(p, "T20", "AUS", "NZ")
        plan = [("drive", 0.30), ("loft", 0.03)] + [("loft", 0.14)] * 6
        for k, (kind, lead) in enumerate(plan):
            await pg.evaluate(f"()=>{{window.__kind='{kind}'}}"); await pg.evaluate(HOOK, lead)
            if not await to_guard(pg): print("no guard", await pg.evaluate(STATE)); break
            m = await record_ball(pg, f"t2{tag}_b{k}"); s = await pg.evaluate(STATE)
            print("ball", k, kind, lead, "swungAt", await pg.evaluate("window.__swungAt"), m, "after:", s, flush=True)
            if k >= 2 and m and any(w in str(m[1]).upper() for w in ("SIX", "FOUR")): break
        print("errors:", errs[:3]); await b.close()
asyncio.run(main())
