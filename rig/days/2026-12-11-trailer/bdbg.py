from bowl import *
async def m():
    async with async_playwright() as p:
        b, pg, errs = await boot(p); await adv(pg, 800)
        await pg.evaluate(SETUP_EX, {'fmt':'T20','my':'SA','opp':'ENG','first':'b'}); await adv(pg, 200); await pg.evaluate('MACT.exgo()'); await adv(pg, 1500)
        print(await to_aim(pg)); await pg.screenshot(path='b0.png')
        print(await pg.evaluate("()=>[typeof bowlClick, typeof lockBar1, JSON.stringify(Object.keys(bowlState)), bowlState.phase]"))
        await pg.evaluate("()=>bowlClick({button:0,clientX:216,clientY:400})")
        for i in range(8):
            await adv(pg,250); print(await pg.evaluate(AUTO))
        await pg.screenshot(path='b1.png'); print(errs[:3]); await b.close()
asyncio.run(m())
