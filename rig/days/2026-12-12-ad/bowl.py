from common import *
from kit2 import Fake
AUTO="()=>{const e=bowlState;if(!e)return null;const a=e.bar;window.__bq=window.__bq||{};if(e.phase==='runup'){const q=barQ(a.m1,1);if(q>=.97||(window.__bq.l1>q&&q>.8)){lockBar1(false)}window.__bq.l1=q}else if(e.phase==='release'){const q=barQ(a.m2,2);if(q>=.97||(window.__bq.l2>q&&q>.8)){lockBar2(false)}window.__bq.l2=q}else{window.__bq={}};const r=e.phase==='result'&&e.res;return [e.phase,r?String(r.code):null,r?Object.keys(r).join(','):null,r&&(r.how||r.out||r.wk||r.kind||'')]}"
PH="()=>[typeof bowlState!=='undefined'&&bowlState&&bowlState.phase,(document.querySelector('#screen.on h1')||{}).textContent||'']"
async def to_aim(pg):
    for i in range(300):
        st = await pg.evaluate(PH)
        if st[0] == 'aim' and not st[1]: return True
        if st[1]: await clickmain(pg)
        await adv(pg, 100)
    return False
async def ball(pg, R=None):
    if not await to_aim(pg): return None
    F = R or Fake(pg)
    await F.run(.3)
    await pg.evaluate("()=>bowlClick({button:0,clientX:216,clientY:400})")
    res = None; post = 0
    for i in range(400):
        s = await pg.evaluate(AUTO)
        await F.frame(s)
        if s and s[1] and not res: res = s
        if res: post += 1
        if res and post > 75: break
    if R: R.done()
    return res
async def main():
    base = int(sys.argv[1]); rec_at = int(sys.argv[2]) if len(sys.argv) > 2 else None
    async with async_playwright() as p:
        b, pg, errs = await boot(p, init_js=seeds.init_js({"base": base, "br": {}})); await adv(pg, 800)
        await pg.evaluate(SETUP_EX, {'fmt':os.environ.get('FMT','TEST'),'my':'AUS','opp':'NZ','first':'b'}); await adv(pg, 200); await pg.evaluate('MACT.exgo()'); await adv(pg, 1500)
        for j in range(48 if rec_at is None else (rec_at + 1 if rec_at >= 0 else 6)):
            rec = rec_at == j
            r = await ball(pg, Rec(pg, sys.argv[3] if len(sys.argv) > 3 else 'bowl_w') if rec else None)
            print(j, r, await pg.evaluate(PH), flush=True)
            if rec: break
            if r and r[1]=='W' and 'bowl' in str(r[3]).lower(): print('FOUND', base, j, flush=True); break
        if rec_at is not None: pass
        print(errs[:2]); await b.close()
if __name__=='__main__': asyncio.run(main())
