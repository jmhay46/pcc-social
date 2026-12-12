from bowl import *
import shutil
async def main():
    base=int(sys.argv[1])
    async with async_playwright() as p:
        b, pg, errs = await boot(p, init_js=seeds.init_js({"base": base, "br": {}})); await adv(pg, 800)
        await pg.evaluate(SETUP_EX, {'fmt':'T20','my':'AUS','opp':'NZ','first':'b'}); await adv(pg, 200); await pg.evaluate('MACT.exgo()'); await adv(pg, 1500)
        for j in range(30):
            name=f'ad-bowl-{j}'
            r = await ball(pg, Rec(pg, name)); print(j, r and r[1], r and r[3], flush=True)
            if r and r[1]=='W' and 'bowl' in str(r[3]).lower(): print('KEEP', name); break
            shutil.rmtree(f'/tmp/rig/clips/{name}', ignore_errors=True)
        await b.close()
asyncio.run(main())
