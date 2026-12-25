from kit2 import *
SKIP="()=>{const e=[...document.querySelectorAll('*')].find(x=>x.offsetParent&&/^tap to skip$/i.test(x.textContent.trim()));if(e){e.click();return 1}return 0}"
async def main():
    async with async_playwright() as p:
        b, pg, errs = await boot(p); await adv(pg, 1200); await career(pg); await kittab(pg, 200000)
        await pg.evaluate(OPEN); await adv(pg, 7500)
        got = 0
        for k in range(1, 150):
            await pg.evaluate(AGAIN); h = await pg.evaluate(HIST); r = h[0]
            print(k, r, flush=True)
            if r[1] == 'l':
                R = Rec(pg, f'kit_L{got}'); await R.run(8.0); R.done(); got += 1
                if got >= 2: break
            else:
                await adv(pg, 7300)
        await b.close()
asyncio.run(main())
