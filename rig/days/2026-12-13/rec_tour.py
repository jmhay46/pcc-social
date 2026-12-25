import asyncio, sys
sys.path.insert(0, ".")
from playwright.async_api import async_playwright
from pcc_rig.record import boot, adv, Rec
INIT = "try{localStorage.setItem('pcc.tours','on');localStorage.setItem('pcc.tourday','1')}catch(e){}"
CLICK = "(v)=>{const b=[...document.querySelectorAll('[data-act=\"m:trjoin\"]')].find(x=>x.dataset.v===v);b&&b.click();return !!b}"
async def main():
    async with async_playwright() as p:
        b, pg, errs = await boot(p, init_js=INIT); await adv(pg, 1500)
        await pg.evaluate("MACT.tour()"); await adv(pg, 400)
        R = Rec(pg, "tour-pick")
        await R.run(2.0)
        print(await pg.evaluate(CLICK, "NZ")); await R.run(1.2)
        print(await pg.evaluate(CLICK, "NZ")); await R.run(3.0)
        R.done(); print(errs[:3]); await b.close()
asyncio.run(main())
