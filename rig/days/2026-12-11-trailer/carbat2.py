from carbat import *
async def run(p, base, eq, lead, rec_at=None, rec_name=None, maxb=40):
    b, pg, errs = await boot(p, init_js=seeds.init_js({"base": base, "br": {}})); await adv(pg, 1200)
    if not await to_bat(pg, eq): await b.close(); return None
    res = None
    for j in range(maxb):
        if rec_at == j:
            await pg.evaluate("(f)=>__fast(f)", False)
            m = await live(pg, 'loft', lead, rec_name); res = (j, m); break
        await pg.evaluate("(f)=>__fast(f)", True)
        try: m = await live(pg, 'loft', lead)
        except Exception as e: m = None
        if rec_at is None: print(' ', base, j, m and m[1:3], flush=True)
        if m is None: break
        if m[1] and 'SIX' in m[1] and rec_at is None: res = (j, m); break
        if m[1] and m[1].rstrip('!') in ('CAUGHT','BOWLED','LBW','RUN OUT','STUMPED'): break
        ph = await pg.evaluate("()=>(document.querySelector('#screen.on h1')||{}).textContent||''")
    await b.close(); return res
async def main():
    which, a0, n, lead = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    eq = SPACE if which == 'space' else VOLC
    async with async_playwright() as p:
        if len(sys.argv) > 5:
            print(await run(p, a0, eq, lead, int(sys.argv[5]), sys.argv[6])); return
        for base in range(a0, a0+n):
            r = await run(p, base, eq, lead)
            if r: print('FOUND', base, r, flush=True); break
if __name__=="__main__": asyncio.run(main())
