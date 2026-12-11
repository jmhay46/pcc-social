from common import *
EQ = "(e)=>{const l=store.profile.lk;for(const k in e){l.own[e[k]]=1;l.eq[k]=e[k]};save&&save()}"
async def main():
    async with async_playwright() as p:
        b, pg, errs = await boot(p); await adv(pg, 1200); await career(pg)
        await pg.evaluate(EQ, {"stad":"s_space","trail":"t_rainbow","decal":"d_galaxy","sb":"b_galaxy"})
        await pg.evaluate("()=>MACT.totitle&&MACT.totitle()"); await adv(pg,600)
        await pg.evaluate(SETUP_EX, {"fmt":"T20","my":"IND","opp":"ENG","first":"a"}); await adv(pg,200)
        await pg.evaluate("MACT.exgo()"); await adv(pg,1500); await to_guard(pg); await adv(pg,500)
        await pg.screenshot(path='st1.png'); print(await pg.evaluate("()=>JSON.stringify(store.profile&&store.profile.lk&&store.profile.lk.eq)"))
        print(errs[:3]); await b.close()
asyncio.run(main())
