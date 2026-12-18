import asyncio, sys, json
sys.path.insert(0,'/home/claude/jmhay46/pcc-social/rig')
from pcc_rig.record import *
from pcc_rig import seeds
INIT="localStorage.setItem('pcc.tours','on');localStorage.setItem('pcc.tourday','1');"
RECT="(s)=>{const e=document.querySelector(s);if(!e)return null;const b=e.getBoundingClientRect();return [b.left+b.width/2,b.top+b.height/2]}"
async def tour(p):
    b,pg,errs=await boot(p,init_js=INIT); await adv(pg,1500)
    R=Rec(pg,'ui_tour'); ev={}
    await R.run(.9); ev['tap_tour']=[R.n,await pg.evaluate(RECT,'#pccTour')]; await R.run(.3)
    await pg.evaluate("document.getElementById('pccTour').click()"); await R.run(1.3)
    ev['tap_aus']=[R.n,await pg.evaluate(RECT,'#screen .trsc .btn')]; await R.run(.25)
    await pg.evaluate("MACT.trjoin('AUS')"); await R.run(.5)
    ev['tap_conf']=[R.n,await pg.evaluate(RECT,'#screen .trsc .btn')]; await R.run(.2)
    await pg.evaluate("MACT.trjoin('AUS')"); ev['hub']=[R.n]; await R.run(1.8)
    await pg.evaluate("MACT.trstore()"); ev['store']=[R.n]; await R.run(1.8)
    R.meta=ev; R.done(); print(errs[:2]); await b.close()
async def jri(p, base):
    b,pg,errs=await boot(p,init_js=INIT+seeds.init_js({"base":base,"br":{}})); await adv(pg,1500)
    R=Rec(pg,f'ui_jri{base}'); ev={}
    await R.run(.5); ev['tap_jri']=[R.n,await pg.evaluate(RECT,'#screen .ttl-menu .jrbar')]; await R.run(.3)
    await pg.evaluate("document.querySelector('#screen .ttl-menu .jrbar').click()"); await R.run(.6)
    for k in (2,3,4,0):
        await pg.evaluate("(k)=>{const s=document.querySelector('.jrs .dft span[data-k=\"'+k+'\"]');s.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))}",k)
        ev[f'k{k}']=[R.n,await pg.evaluate(RECT,f'.jrs .dft span[data-k="{k}"]')]; await R.run(.3 if k else .7)
    ev['tap_play']=[R.n,await pg.evaluate(RECT,'#screen [data-act="m:jrgo"]')]; await R.run(.2)
    await pg.evaluate("MACT.jrgo()"); ev['sit']=[R.n]; await R.run(1.5)
    print(await pg.evaluate("()=>(document.querySelector('#screen.on')||{}).innerText"))
    R.meta=ev; R.done()
    await pg.evaluate("MACT.jrbat()"); await adv(pg,800)
    await pg.evaluate(HOOK,0.13); await pg.evaluate("window.__kind='loft'")
    await to_guard(pg)
    for i in range(3):
        m=await record_ball(pg,f'ui_jri{base}_b{i}',after_result=70); print(base,i,m,flush=True)
        if not await to_guard(pg,200): break
    print(errs[:2]); await b.close()
async def fld(p):
    b,pg,errs=await boot(p,init_js=INIT); await adv(pg,1500)
    await pg.evaluate("MACT.fldhub()"); await adv(pg,300)
    R=Rec(pg,'ui_fld'); await R.run(.4); await pg.evaluate("MACT.fldnew()"); await R.run(.6)
    async def drag(a,c,n=14):
        await pg.mouse.move(*a); await pg.mouse.down()
        for i in range(1,n+1):
            await pg.mouse.move(a[0]+(c[0]-a[0])*i/n,a[1]+(c[1]-a[1])*i/n); await R.frame([a[0]+(c[0]-a[0])*i/n,a[1]+(c[1]-a[1])*i/n])
        await pg.mouse.up(); await R.run(.25)
    await drag((285,233),(338,140)); await drag((209,314),(120,350)); await drag((204,240),(110,160))
    await R.run(.6); R.done(); print(errs[:2]); await b.close()
async def stats(p):
    b,pg,errs=await boot(p,init_js=INIT); await adv(pg,1500)
    FIX="()=>{const l=document.querySelector('#pccAcctM .stLock');l&&l.remove();const s=document.querySelector('#pccAcctM .stBlur');if(s){s.style.filter='none';s.style.opacity=1}}"
    await pg.evaluate("window.PCCCloud.open()"); await adv(pg,400)
    TAB="(t)=>[...document.querySelectorAll('#pccAcctM [data-a]')].find(b=>b.dataset.t===t).click()"
    await pg.evaluate(TAB,'ov'); await pg.evaluate(FIX); await adv(pg,100)
    R=Rec(pg,'ui_stats'); await R.run(1.0)
    for t in ('bat','bowl','rec'):
        await pg.evaluate(TAB,t); await pg.evaluate(FIX); await R.run(.9)
    R.done(); print(errs[:2]); await b.close()
async def main():
    async with async_playwright() as p:
        for w in sys.argv[1:]:
            if w.startswith('jri'): await jri(p,int(w[3:]))
            else: await globals()[w](p)
asyncio.run(main())
