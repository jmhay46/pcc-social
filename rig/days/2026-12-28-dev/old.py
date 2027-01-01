# Films an old saved version (30 Nov, build 217, the oldest there is): nets, then a career innings. python3 old.py nets|career
import asyncio,sys,os,json
B="217"; os.environ["PCC_PUBLIC"]=f"/tmp/old/{B}/public/"
sys.path.insert(0,"/home/claude/pcc-social/rig")
from pcc_rig import record as R
from playwright.async_api import async_playwright
HK=R.HOOK.replace("const g=game,","const g=M,")
ST="()=>{const s=document.querySelector('#screen.on');return [M&&M.phase,M&&M.fmt,(s&&(s.querySelector('h1')||{}).textContent)||'',M&&M.msg&&M.msg.text]}"
async def main():
    async with async_playwright() as p:
        b,pg,errs=await R.boot(p); await R.adv(pg,1500)
        ck=lambda s:pg.evaluate("(s)=>{const e=document.querySelector(s);e&&e.click();return !!e}",s)
        await ck("[data-act=tslots]"); await R.adv(pg,500); await ck("[data-act=tslotnew]"); await R.adv(pg,500)
        for i,q in enumerate(await pg.query_selector_all("#screen.on input")):
            try: await q.fill(["Sam","Willow"][i%2],timeout=800)
            except Exception: pass
        await ck("#screen.on .btn[data-act=next]") or await ck("#screen.on .btn:not(.alt)"); await R.adv(pg,500)
        await pg.evaluate("()=>{const b=[...document.querySelectorAll('#screen.on button')].find(b=>/Bluegum/i.test(b.textContent));b&&b.click()}"); await R.adv(pg,300)
        await ck("[data-act=create]"); await R.adv(pg,900)
        if sys.argv[1]=="career":
            r=R.Rec(pg,"old-home"); await r.run(2.2); r.done()
            await ck("[data-act=fix]"); await R.adv(pg,900); await ck("[data-act=decide]"); await R.adv(pg,900)
            await pg.evaluate("()=>{const b=[...document.querySelectorAll('button')].find(b=>/skip to my/i.test(b.textContent));b&&b.click()}"); await R.adv(pg,2500)
        else:
            await pg.evaluate("()=>[...document.querySelectorAll('[data-act=tab]')].find(b=>/Play/.test(b.textContent)).click()"); await R.adv(pg,600)
            print(await pg.evaluate("()=>[...document.querySelectorAll('#screen.on [data-act]')].map(b=>JSON.stringify({...b.dataset})+b.textContent.trim().slice(0,26)).join(' | ')"))
            await pg.screenshot(path="/tmp/rig/oplay.png")
            await pg.evaluate("()=>{const b=[...document.querySelectorAll('#screen.on [data-act]')].find(b=>/nets|bat/i.test(b.dataset.act+b.textContent)&&!/tab/.test(b.dataset.act));b&&b.click()}"); await R.adv(pg,1200)
        SK="()=>{const b=[...document.querySelectorAll('button')].find(b=>/skip to my/i.test(b.textContent));b&&b.click()}"
        for i in range(60):
            if sys.argv[1]=="career": await pg.evaluate(SK)
            st=await pg.evaluate(ST); print(st,flush=True)
            if st[0] in("guard","wait","runup","ball") and not st[2]: break
            await pg.evaluate("()=>{const s=document.querySelector('#screen.on');const b=s&&(s.querySelector('.btn:not(.alt)[data-act]')||s.querySelector('.btn[data-act]'));b&&b.click()}"); await R.adv(pg,1000)
        await pg.evaluate("()=>{window.__kind='loft'}"); await pg.evaluate(HK,0.13)
        r=R.Rec(pg,"old-"+sys.argv[1]); last=None
        for i in range(620):
            st=await pg.evaluate(ST)
            if st[0]!=last: print(i,st,flush=True); last=st[0]
            if st[0]=="guard": await pg.evaluate("()=>{recal();startDelivery()}")
            if st[0]=="wait" and i%12==6: await (pg.evaluate(R.TAP) if i%24==6 else pg.touchscreen.tap(216,520))
            await r.frame(st)
        r.done(); print(errs[:3],await pg.evaluate("()=>window.__herr")); await b.close()
asyncio.run(main())
