from kit2 import *
async def m():
    async with async_playwright() as p:
        b, pg, errs = await boot(p); await adv(pg, 1200); await career(pg); await kittab(pg, 1400)
        R = Rec(pg, 'kit_epic'); await R.run(.3); await pg.evaluate(OPEN); await R.run(7.7); R.done()
        print(await pg.evaluate(HIST)); await b.close()
asyncio.run(m())
