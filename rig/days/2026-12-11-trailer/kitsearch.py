from common import *
OPEN="()=>{const b=document.querySelector('[data-act=\"m:lkopen\"]');if(b){b.click();return 1}return 0}"
LAST="()=>{const h=store.profile.lk.hist,x=h[h.length-1];const it=(window.__lkAll||[]).find(i=>i.id===(x&&x.id));return x&&[x.id,it&&it.rar,it&&it.name,it&&it.cat,x.dup]}"
async def run(p, n, rec_at=None):
    b, pg, errs = await boot(p, init_js=seeds.init_js({"base": 7, "br": {}})); await adv(pg, 1200); await career(pg); await kittab(pg, 20000)
    out=[]
    for k in range(n):
        if rec_at==k:
            R=Rec(pg,'kit_leg'); await R.run(.6); await pg.evaluate(OPEN); await R.run(8.5); R.done()
        else:
            await pg.evaluate(OPEN); await adv(pg, 9100)
        r=await pg.evaluate(LAST); out.append(r); print(k, r, flush=True)
        await pg.evaluate("()=>{const s=document.querySelector('#screen.on');const c=[...document.querySelectorAll('.lk-reveal [data-act],.modal [data-act]')];}")
    await b.close(); return out
async def main():
    async with async_playwright() as p:
        if len(sys.argv)>1: await run(p, int(sys.argv[1])+1, int(sys.argv[1])); return
        await run(p, 30)
if __name__=="__main__": asyncio.run(main())
