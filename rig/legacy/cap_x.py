from lib3 import *
import sys
MODE=sys.argv[1]
async def career(pg):
    await pg.evaluate("()=>{try{store.settings.tutDone=true}catch(e){};startCreate();draft.name='Pixel Legend';draft.custom=true;draft.cname='Pixel CC';draft.step=3;draftView()}")
    await adv(pg,300); await pg.evaluate("()=>{document.querySelector('[data-act=create]').click()}"); await adv(pg,600)
async def m():
    async with async_playwright() as p:
        b,pg,errs=await boot(p); await adv(pg,800)
        if MODE=='kit':
            await career(pg)
            await pg.evaluate("()=>{const l=store.profile.lk=store.profile.lk||{coins:0,own:{},eq:{},hist:[],opened:0};l.coins=1000;const t=[...document.querySelectorAll('[data-act=tab]')].find(b=>/kit bag/i.test(b.textContent));t.click()}")
            await adv(pg,400); R=Rec(pg,'kit'+sys.argv[2]); await R.run(.5)
            print(await pg.evaluate("()=>{const b=document.querySelector('[data-act=\"m:lkopen\"]');if(b){b.click();return b.textContent}return 'nobtn'}"))
            await R.run(9); R.done()
        if MODE=='story':
            lv=int(sys.argv[2])
            print(await pg.evaluate("()=>{MACT.stgo('1');try{STU.name='Pixel Legend'}catch(e){};STU.step=3;stSetupView();MACT.stnext();return typeof __stPlayLevel}"))
            await adv(pg,500); await pg.evaluate("(v)=>window.__stPlayLevel(v)",lv); await adv(pg,300)
            R=Rec(pg,'story%d'%lv)
            for i in range(600):
                await R.frame(await pg.evaluate("()=>[game&&game.phase,(document.querySelector('#screen.on h1')||{}).textContent||'']"))
                if i%40==39: await pg.mouse.click(216,500)
            R.done()
        if MODE=='bowl':
            await pg.evaluate(SETUP_EX,{'fmt':'T20','my':'AUS','opp':'ENG','first':'b'}); await adv(pg,200); await pg.evaluate('MACT.exgo()')
            for i in range(300):
                st=await pg.evaluate("()=>[typeof bowlState!=='undefined'&&bowlState&&bowlState.phase,(document.querySelector('#screen.on h1')||{}).textContent||'',game&&game.phase]")
                if st[0]=='aim' and not st[1]: break
                if st[1]: print('screen',st[1],await clickmain(pg))
                await adv(pg,150)
            print('bowl',st,flush=True)
            AUTO="()=>{const e=bowlState;if(!e)return null;const a=e.bar;window.__bq=window.__bq||{};if(e.phase==='runup'){const q=barQ(a.m1,1);if(q>=.97||(window.__bq.l1>q&&q>.8)){lockBar1(false)}window.__bq.l1=q}else if(e.phase==='release'){const q=barQ(a.m2,2);if(q>=.97||(window.__bq.l2>q&&q>.8)){lockBar2(false)}window.__bq.l2=q}else{window.__bq={}};return [e.phase,e.banner&&(e.banner.t||e.banner.text||JSON.stringify(e.banner).slice(0,60)),game.runs,game.wkts,game.balls]}"
            for k in range(int(sys.argv[2])):
                for i in range(200):
                    st=await pg.evaluate("()=>[bowlState&&bowlState.phase,(document.querySelector('#screen.on h1')||{}).textContent||'']")
                    if st[0]=='aim' and not st[1]: break
                    if st[1]: print('screen',st[1],await clickmain(pg))
                    await adv(pg,100)
                R=Rec(pg,f'bowl{sys.argv[3]}_{k}'); await R.run(.4)
                await pg.evaluate("()=>bowlClick({button:0,clientX:216,clientY:400})")
                last=None; seen=set()
                for i in range(330):
                    s=await pg.evaluate(AUTO); await R.frame(s)
                    if s and s[0] not in seen: seen.add(s[0])
                    if s and s[0]=='aim' and i>40: break
                    last=s
                R.done(); print(k,sorted(x for x in seen if x),last,flush=True)
        print(errs[:3]); await b.close()
asyncio.run(m())
