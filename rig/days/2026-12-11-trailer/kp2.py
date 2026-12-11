from common import *
from kitsearch import OPEN, LAST
async def main():
    async with async_playwright() as p:
        b, pg, errs = await boot(p, init_js=seeds.init_js({"base": 7, "br": {}})); await adv(pg, 1200); await career(pg); await kittab(pg, 20000)
        await pg.evaluate(OPEN)
        for t in (5000,6000,7000,8000):
            await adv(pg,1000 if t>5000 else 5000); print(t, await pg.evaluate(LAST))
        await pg.screenshot(path='k9.png')
        print(await pg.evaluate("()=>[...document.querySelectorAll('[data-act],button')].filter(b=>b.offsetParent).map(b=>(b.dataset.act||b.tagName)+':'+b.textContent.trim().slice(0,30)).slice(0,40)"))
        await b.close()
asyncio.run(main())
