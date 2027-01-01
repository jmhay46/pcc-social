from common import *
EQ = "(e)=>{const l=store.profile.lk;for(const k in e){l.own[e[k]]=1;l.eq[k]=e[k]};try{save()}catch(x){}}"
async def main():
    async with async_playwright() as p:
        b, pg, errs = await boot(p); await adv(pg, 1200); await career(pg)
        await pg.evaluate(EQ, {"stad":"s_space","trail":"t_rainbow","decal":"d_galaxy","sb":"b_galaxy"})
        print(await pg.evaluate("()=>{const b=[...document.querySelectorAll('#screen.on [data-act]')].find(b=>/play fixture/i.test(b.textContent));b.click();return b.dataset.act}"))
        for i in range(12):
            await adv(pg,700)
            h=await pg.evaluate("()=>[game&&game.phase,(document.querySelector('#screen.on h1')||{}).textContent||'',[...document.querySelectorAll('#screen.on [data-act]')].map(b=>b.dataset.act+':'+b.textContent.trim().slice(0,20)).slice(0,6)]")
            print(i,h)
            await pg.screenshot(path=f'c{i}.png')
            if h[0] in ('guard','wait') and not h[1]: break
            if h[1]: await clickmain(pg)
        print(errs[:3]); await b.close()
asyncio.run(main())
