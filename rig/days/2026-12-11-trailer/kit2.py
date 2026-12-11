from common import *
OPEN="()=>{const b=document.querySelector('[data-act=\"m:lkopen\"]');if(b){b.click();return 1}return 0}"
AGAIN="()=>{const b=[...document.querySelectorAll('button')].find(b=>b.offsetParent&&/open another/i.test(b.textContent));if(b){b.click();return 1}return 0}"
HIST="()=>{const A=window.__lkAll||[];return store.profile.lk.hist.map(x=>{const it=A.find(i=>i.id===x.id);return [x.id,it&&it.rar,it&&it.name,it&&it.cat]})}"
class Fake:
    def __init__(s,pg): s.pg=pg; s.n=0
    async def frame(s,info=None):
        await s.pg.clock.run_for(34 if s.n % 3 == 2 else 33); s.n+=1
    async def run(s,secs):
        for _ in range(int(secs*30)): await s.frame()
async def go(p, base, rec=False):
    b, pg, errs = await boot(p, init_js=seeds.init_js({"base": 1, "br": {}})); await adv(pg, 1200); await career(pg); await kittab(pg, 20000)
    R = Rec(pg, f'kit_{base}') if rec else Fake(pg)
    await R.run(.6+base/30); await pg.evaluate(OPEN); await R.run(7.0)
    await pg.evaluate(AGAIN); await R.run(7.5 if rec else .5)
    h = await pg.evaluate(HIST)
    if rec: R.done()
    await b.close(); return h
async def main():
    a0=int(sys.argv[1]); n=int(sys.argv[2]); rec=len(sys.argv)>3
    async with async_playwright() as p:
        for base in range(a0,a0+n):
            h=await go(p,base,rec); print(base,h,flush=True)
            if not rec and len(h)>1 and h[1][1]=='l': print('FOUND',base,flush=True); break
if __name__=="__main__": asyncio.run(main())
