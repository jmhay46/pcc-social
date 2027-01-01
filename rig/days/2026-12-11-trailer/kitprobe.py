from common import *
async def main():
    async with async_playwright() as p:
        b, pg, errs = await boot(p); await adv(pg, 1200); await career(pg); await kittab(pg)
        await pg.screenshot(path='k0.png')
        print(await pg.evaluate("()=>[...document.querySelectorAll('#screen.on [data-act]')].map(b=>b.dataset.act+':'+b.textContent.trim().slice(0,30)).slice(0,30)"))
        print(await pg.evaluate("()=>{const b=document.querySelector('[data-act=\"m:lkopen\"]');if(b){b.click();return b.textContent}return 'nobtn'}"))
        for i,t in enumerate([300,700,1200,2000,3000,4500]):
            await adv(pg, t - ([0,300,700,1200,2000,3000][i])); await pg.screenshot(path=f'k{i+1}.png')
        print(await pg.evaluate("()=>JSON.stringify(store.profile.lk.hist).slice(0,400)"))
        print(errs[:3]); await b.close()
asyncio.run(main())
