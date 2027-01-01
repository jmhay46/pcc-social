from common import *
async def main():
    lv = int(sys.argv[1])
    async with async_playwright() as p:
        b, pg, errs = await boot(p); await adv(pg, 1200)
        print(await pg.evaluate("()=>{MACT.stgo('1');STU.first='Pixel';STU.last='Legend';STU.step=3;stSetupView();MACT.stnext();return typeof __stPlayLevel}"))
        await adv(pg, 500); await pg.evaluate("(v)=>window.__stPlayLevel(v)", lv); await adv(pg, 300)
        R = Rec(pg, f'story{lv}')
        for i in range(360):
            await R.frame(await pg.evaluate("()=>[game&&game.phase,(document.querySelector('#screen.on h1')||{}).textContent||'']"))
            if i % 45 == 44: await pg.mouse.click(216, 500)
        R.done(); print(errs[:3]); await b.close()
asyncio.run(main())
