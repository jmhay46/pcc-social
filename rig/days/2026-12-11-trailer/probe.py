import asyncio, sys, json
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig.record import async_playwright, boot, adv
async def main():
    async with async_playwright() as p:
        b, pg, errs = await boot(p); await adv(pg, 1500)
        await pg.screenshot(path='t_title.png')
        print(await pg.evaluate("()=>[...document.querySelectorAll('#screen.on [data-act]')].map(b=>b.dataset.act+':'+b.textContent.trim().slice(0,30))"))
        await pg.evaluate("()=>{try{store.settings.tutDone=true}catch(e){};startCreate();draft.name='Pixel Legend';draft.custom=true;draft.cname='Pixel CC';draft.step=3;draftView()}")
        await adv(pg,300); await pg.evaluate("()=>{document.querySelector('[data-act=create]').click()}"); await adv(pg,800)
        await pg.screenshot(path='t_hub.png')
        print(await pg.evaluate("()=>[...document.querySelectorAll('[data-act=tab]')].map(b=>b.textContent.trim())"))
        A = await pg.evaluate("()=>{const a=window.__lkAll||[];return [a.length, a.slice(0,3), [...new Set(a.map(x=>x.r||x.rar||x.rarity))]]}")
        print(A)
        print(await pg.evaluate("()=>JSON.stringify(store.profile.lk||null).slice(0,300)"))
        print(errs[:3]); await b.close()
asyncio.run(main())
