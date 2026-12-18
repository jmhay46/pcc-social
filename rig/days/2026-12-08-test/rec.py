import asyncio, sys, os, json
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig.record import async_playwright, boot, adv, to_guard, record_ball, HOOK, SETUP_EX, STATE
which = sys.argv[1]; N = int(sys.argv[2])
CFG = {"a": dict(fmt="TEST", my="AUS", opp="NZ", kind="drive", lead=float(sys.argv[3]) if len(sys.argv)>3 else 0.30),
       "b": dict(fmt="T20", my="IND", opp="AUS", kind="loft", lead=float(sys.argv[3]) if len(sys.argv)>3 else 0.17)}[which]
async def main():
    async with async_playwright() as p:
        for t in range(8):
            b, pg, errs = await boot(p)
            await adv(pg, 800)
            await pg.evaluate(SETUP_EX, {"fmt": CFG["fmt"], "my": CFG["my"], "opp": CFG["opp"]})
            await adv(pg, 200)
            await pg.evaluate("MACT.exgo()")
            await adv(pg, 1500)
            h = await pg.evaluate("()=>(document.querySelector('#screen.on h1')||{}).textContent||''")
            print("toss try", t, h, flush=True)
            if "bowl" not in h.lower(): break
            await b.close()
        await pg.evaluate(f"()=>{{window.__kind='{CFG['kind']}'}}")
        await pg.evaluate(HOOK, CFG["lead"])
        for k in range(N):
            if not await to_guard(pg):
                print("no guard", await pg.evaluate(STATE)); break
            m = await record_ball(pg, f"{which}{(sys.argv[4] if len(sys.argv)>4 else "")}_b{k}")
            print("ball", k, m, flush=True)
        print("errors:", errs[:3]); await b.close()
asyncio.run(main())
