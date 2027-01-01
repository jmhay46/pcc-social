from common import *
EQ = "(e)=>{const l=store.profile.lk;for(const k in e){l.own[e[k]]=1;l.eq[k]=e[k]};try{save()}catch(x){}}"
CLICK = "(re)=>{const b=[...document.querySelectorAll('#screen.on [data-act], button')].find(b=>b.offsetParent&&new RegExp(re,'i').test(b.textContent));if(b){b.click();return b.textContent.trim()}return null}"
async def to_bat(pg, eq):
    await career(pg); await pg.evaluate(EQ, eq)
    await pg.evaluate(CLICK, 'play fixture')
    for i in range(80):
        await adv(pg, 300)
        h = await pg.evaluate("()=>[game&&game.phase,(document.querySelector('#screen.on h1')||{}).textContent||'']")
        if h[0] in ('guard','wait') and not h[1]: return True
        if await pg.evaluate(CLICK, 'skip to my innings'): continue
        if h[1]: await clickmain(pg)
    return False
async def live(pg, kind, lead, rec=None):
    await to_guard(pg)
    await pg.evaluate("(a)=>{window.__kind=a[0];window.__lead=a[1]}", [kind, lead])
    if rec: return await record_ball(pg, rec, after_result=80)
    await adv(pg, 300); await pg.evaluate("()=>{if(game.phase==='guard'){recal();startDelivery()}}")
    for k in range(120):
        await pg.clock.run_for(100); s = await pg.evaluate(STATE)
        if s[0] == "wait": await pg.evaluate("()=>{const c=document.querySelector('canvas');c&&c.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))}")
        if s[1]: return s
async def one(p, base, eq, kind, lead, rec=None, shot=None):
    b, pg, errs = await boot(p, init_js=seeds.init_js({"base": base, "br": {}})); await adv(pg, 1200)
    ok = await to_bat(pg, eq)
    if not ok: await b.close(); return None
    if shot: await adv(pg,400); await pg.screenshot(path=shot)
    await pg.evaluate("(f)=>__fast(f)", rec is None)
    m = await live(pg, kind, lead, rec)
    await b.close(); return m
SPACE = {"stad":"s_space","trail":"t_rainbow","decal":"d_galaxy","sb":"b_galaxy"}
VOLC = {"stad":"s_volcano","trail":"t_fire","decal":"d_flame","sb":"b_lava"}
async def main():
    which, a0, n, lead = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    eq = SPACE if which == 'space' else VOLC
    async with async_playwright() as p:
        for base in range(a0, a0+n):
            m = await one(p, base, eq, 'loft', lead, shot='bat_%s.png'%which if base==a0 else None)
            print(base, m, flush=True)
            if m and m[1] and 'SIX' in m[1]: print('FOUND', base, flush=True); break
if __name__=="__main__": asyncio.run(main())
