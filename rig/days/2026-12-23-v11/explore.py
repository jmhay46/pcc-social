import asyncio, sys, json
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig.record import *
SS="/tmp/claude-0/-home-claude/f695d211-73ab-5e90-a3f9-c02bff5b6f3d/scratchpad/"
async def main():
    async with async_playwright() as p:
        b, pg, errs = await boot(p)
        await adv(pg, 800)
        await pg.evaluate(SETUP_EX, {"fmt": "T20", "my": "AUS", "opp": "IND", "first": "b"})
        await adv(pg, 200); await pg.evaluate("MACT.exgo()"); await adv(pg, 1500)
        for i in range(40):
            st = await pg.evaluate("()=>[typeof bowlState!=='undefined'&&bowlState?bowlState.phase:null,(document.querySelector('#screen.on h1')||{}).textContent||'',game&&game.phase]")
            print(i, st)
            if st[0] == 'aim': break
            if st[1]: print('click', await clickmain(pg))
            await adv(pg, 300)
        await pg.screenshot(path=SS+"v11_aim.png")
        print(await pg.evaluate("()=>JSON.stringify({cur:bowlState.cur,dels:__nb.dels().map(d=>d.id),bat:bowlState.batter&&bowlState.batter.name,style:__nb.styleOf()})"))
        print(errs)
        await b.close()
asyncio.run(main())
