from kit2 import *
async def main():
    stop = int(sys.argv[1]) if len(sys.argv)>1 else None   # record the open with this index
    async with async_playwright() as p:
        b, pg, errs = await boot(p, init_js=seeds.init_js({"base": 1, "br": {}})); await adv(pg, 1200); await career(pg); await kittab(pg, 90000)
        F = Fake(pg); await F.run(.6); await pg.evaluate(OPEN); await F.run(7.0)
        for k in range(1, 80):
            if stop == k:
                R = Rec(pg, 'kit_leg'); await R.run(.3); await pg.evaluate(AGAIN); await R.run(8.0); R.done()
            else:
                await pg.evaluate(AGAIN); await F.run(6.7 if stop==k+1 else 7.0)
            h = await pg.evaluate(HIST); print(k, h[-1], flush=True)
            if stop == k: break
            if stop is None and h[-1][1] == 'l': print('FOUND', k, flush=True); break
        await b.close()
asyncio.run(main())
