import asyncio
from b600 import *
async def main():
    async with async_playwright() as p:
        prog = {"base": BASE, "br": {}}
        b, pg, errs = await boot(p, init_js=seeds.init_js(prog)); await adv(pg, 800)
        await pg.evaluate(SETUP_EX, {"fmt": "TEST", "my": "AUS", "opp": "NZ", "first": "a"}); await adv(pg, 200)
        await pg.evaluate("MACT.exgo()"); await adv(pg, 1500); await pg.evaluate("()=>__fast(true)")
        for ov in range(200):
            await to_guard(pg); st = await pg.evaluate(INFO); c = me(st)
            if c and 40 <= c[1] < 50 and st["bats"][st["si"]][0] == CF: break
            await sim_over(pg)
        print("log", await pg.evaluate("()=>__rng.log.slice(-6)"), await pg.evaluate("()=>[typeof startDelivery, startDelivery.__seeded, typeof triggerSwing]"))
        await pg.evaluate("(a)=>{window.__kind=a[0];window.__lead=a[1]}", ["loft", 0.12])
        await adv(pg, 300); await pg.evaluate("()=>{if(game.phase==='guard'){recal();startDelivery()}}")
        for k in range(80):
            await pg.clock.run_for(100); s = await pg.evaluate(STATE)
            if s[1]: break
        print("after", s, await pg.evaluate("()=>[__rng.log.slice(-4), window.__swungAt, game.ball&&game.ball.hit]"), flush=True)
        await b.close()
asyncio.run(main())
