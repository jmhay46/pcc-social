import asyncio, sys, time
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig.record import async_playwright, boot_batting, to_guard, adv, HOOK, STATE
async def main():
    async with async_playwright() as p:
        b, pg, errs = await boot_batting(p, "TEST", "AUS", "NZ")
        await pg.evaluate("()=>{window.__kind='drive'}"); await pg.evaluate(HOOK, 0.17)
        t=time.time()
        for i in range(3):
            await to_guard(pg); await adv(pg,300)
            await pg.evaluate("()=>{if(game.phase==='guard'){recal();startDelivery()}}")
            for k in range(200):
                await adv(pg,100); s=await pg.evaluate(STATE)
                if s[1]: break
            print(i, s, time.time()-t)
        print(await pg.evaluate("()=>Object.keys(game).join(',')"))
        print(await pg.evaluate("()=>JSON.stringify(Object.fromEntries(Object.entries(game).filter(([k,v])=>v&&typeof v==='object'&&!Array.isArray(v)).map(([k,v])=>[k,Object.keys(v).slice(0,15)]))).slice(0,1500)"))
        await b.close()
asyncio.run(main())
