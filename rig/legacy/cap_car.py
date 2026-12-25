from lib3 import *
import sys
NAME=sys.argv[1]; DEC=sys.argv[2]; TR=sys.argv[3]; NB=int(sys.argv[4])
async def m():
    async with async_playwright() as p:
        b,pg,errs=await boot(p)
        await adv(pg,800)
        await pg.evaluate("()=>{try{store.settings.tutDone=true}catch(e){};startCreate();draft.name='Pixel Legend';draft.custom=true;draft.cname='Pixel CC';draft.step=3;draftView()}")
        await adv(pg,300)
        await pg.evaluate("()=>{const b=document.querySelector('[data-act=create]');b&&b.click()}")
        await adv(pg,500)
        await pg.evaluate(HOOK,0.17)
        await pg.evaluate("()=>{store.profile.attrs&&Object.keys(store.profile.attrs).forEach(k=>0)}")
        await pg.evaluate("()=>{const b=[...document.querySelectorAll('[data-act=tab]')].find(b=>/^play/i.test(b.textContent.trim()));b.click()}"); await adv(pg,300)
        await pg.evaluate("()=>{const b=[...document.querySelectorAll('[data-act=play]')].find(b=>/^T20/i.test(b.textContent.trim()));b.click()}"); await adv(pg,500)
        seen=[]; st=None
        for i in range(400):
            st=await pg.evaluate("()=>[game&&game.phase,(document.querySelector('#screen.on h1')||{}).textContent||'',game&&game.view]")
            if st[0] in ('guard','wait') and not st[1]: break
            if st[0]=='sim':
                await pg.evaluate("()=>{const b=[...document.querySelectorAll('button,[data-act]')].find(b=>b.offsetParent&&/skip to my innings/i.test(b.textContent));b&&b.click()}"); await adv(pg,300); continue
            t=await pg.evaluate("()=>{const bs=[...document.querySelectorAll('#screen.on [data-act]')].filter(b=>b.offsetParent);const p=bs.find(b=>/^bat|bat first|play|start|next|continue|skip|walk|ok|go/i.test(b.textContent.trim()))||bs.find(b=>b.classList.contains('btn')&&!b.classList.contains('alt'));if(p){const t=p.textContent.trim().slice(0,20)+'|'+p.dataset.act;p.click();return t}return null}")
            if t and len(seen)<30: seen.append(t)
            await adv(pg,200)
        print('reached',st,seen,flush=True)
        if st[0] not in ('guard','wait'): await pg.screenshot(path=f'/tmp/w3/car_{NAME}_fail.png'); print(errs[:3]); await b.close(); return
        await pg.evaluate("(a)=>{const l=store.profile.lk=store.profile.lk||{coins:0,own:{},eq:{},hist:[],opened:0};l.own=l.own||{};l.eq=l.eq||{};l.own[a[0]]=1;l.own[a[1]]=1;l.eq.decal=a[0];l.eq.trail=a[1]}",[DEC,TR])
        for k in range(NB):
            for _ in range(200):
                ph=await pg.evaluate('()=>game&&game.phase')
                if ph!='sim': break
                await pg.evaluate("()=>{const b=[...document.querySelectorAll('button,[data-act]')].find(b=>b.offsetParent&&/skip to my innings/i.test(b.textContent));b&&b.click()}"); await adv(pg,300)
            ok=await to_guard(pg)
            if not ok: print('noguard'); break
            on=await pg.evaluate("()=>{try{return youOnStrike()}catch(e){return null}}")
            await adv(pg,300)
            R=Rec(pg,f'{NAME}_b{k}'); await pg.evaluate("()=>{if(game.phase==='guard'){recal();startDelivery()}}")
            tapped=False; msg=None; post=0
            for i in range(420):
                s=await pg.evaluate("()=>{const g=game;return [g.phase,g.msg&&g.msg.text,g.msg&&g.msg.sub,g.runs,g.wkts,g.balls,g.view]}")
                if s[0]=='wait' and not tapped and i>3: await pg.evaluate(TAP); tapped=True
                await R.frame(s)
                if s[1] and not msg: msg=s
                if msg: post+=1
                if (msg and post>70) or (s[0]=='guard' and i>60): break
            R.done(); print(NAME,k,on,msg,flush=True)
        print(errs[:3]); await b.close()
asyncio.run(m())
