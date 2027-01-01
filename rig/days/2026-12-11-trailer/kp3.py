from kit2 import *
async def main():
    async with async_playwright() as p:
        b, pg, errs = await boot(p); await adv(pg, 1200); await career(pg); await kittab(pg, 200000)
        await pg.evaluate(OPEN); await adv(pg, 7500)
        for k in range(3):
            print('again', await pg.evaluate(AGAIN)); await adv(pg, 300); print(await pg.evaluate(HIST)[-1:] if False else (await pg.evaluate(HIST))[-1])
            await adv(pg, 7200); await pg.screenshot(path=f'ka{k}.png')
            print(await pg.evaluate("()=>[...document.querySelectorAll('button')].filter(b=>b.offsetParent).map(b=>b.textContent.trim().slice(0,20))"))
        await b.close()
asyncio.run(main())
