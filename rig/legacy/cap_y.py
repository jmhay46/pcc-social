from lib3 import *
import sys
MODE=sys.argv[1]
async def m():
    async with async_playwright() as p:
        b,pg,errs=await boot(p); await adv(pg,800)
        if MODE=='sim':
            print(await pg.evaluate("()=>{MACT.ex();return [...document.querySelectorAll('[data-act=\"m:exset\"]')].map(b=>b.dataset.v)}"))
            R=Rec(pg,'sim_setup'); await R.run(.6)
            fm=await pg.evaluate("()=>{const b=[...document.querySelectorAll('[data-act=\"m:exset\"]')].find(b=>/^fmt\\|.*test/i.test(b.dataset.v)||/test/i.test(b.textContent));return b&&b.dataset.v}"); print(fm)
            for act,hold in [(f"MACT.exset('{fm}')",.5),("MACT.exset('ctl|sim')",.6),("MACT.exnext()",.5),("MACT.exmy('AUS')",.5),("MACT.exnext()",.4),("MACT.exopp('NZ')",.5),("MACT.exnext()",.9)]:
                await pg.evaluate(act); await R.run(hold)
            R.done(); await pg.screenshot(path='/tmp/w3/sim_ready.png')
            await pg.evaluate("MACT.exgo()")
            await adv(pg,9000)
            toast=await pg.evaluate("()=>{const e=[...document.querySelectorAll('body *')].filter(x=>x.offsetParent&&/streak/i.test(x.textContent)&&x.textContent.length<200).pop();return e?[e.className,e.id,e.parentElement.className]:null}"); print('toast',toast)
            H=await pg.evaluate("()=>{let best=document.scrollingElement,bd=best.scrollHeight-best.clientHeight;for(const c of document.querySelectorAll('body *')){const d=c.scrollHeight-c.clientHeight;const o=getComputedStyle(c).overflowY;if(d>bd&&(o==='auto'||o==='scroll')){best=c;bd=d}};window.__sc=best;return [best.scrollHeight,best.clientHeight,best.tagName,best.id,best.className]}"); print(H)
            R=Rec(pg,'sim_res'); await R.run(1.5)
            mx=H[0]-H[1]
            for i in range(260):
                y=min(i*10,mx); await pg.evaluate("(y)=>{window.__sc.scrollTop=y}",y); await R.frame(y)
            await pg.evaluate("()=>{window.__sc.scrollTop=0}"); await R.run(2.0)
            R.done()
            print(await pg.evaluate("()=>document.querySelector('#screen.on').innerText.split('\\n').filter(l=>/won by|drawn|tied|INNINGS|^(Australia|New Zealand) \\d+/i.test(l)).slice(0,40).join(' ; ')"))
            print(await pg.evaluate("()=>document.querySelector('#screen.on').innerText"))
        if MODE=='story':
            lv=int(sys.argv[2])
            await pg.evaluate("()=>{MACT.stgo('1');STU.first='Pixel';STU.last='Legend';STU.step=3;stSetupView();MACT.stnext()}")
            await adv(pg,500); await pg.evaluate("(v)=>window.__stPlayLevel(v)",lv); await adv(pg,300)
            if len(sys.argv)<5:
                R=Rec(pg,'st%d_cut'%lv)
                for i in range(300):
                    await R.frame(await pg.evaluate("()=>[game&&game.phase,(document.querySelector('#screen.on h1')||{}).textContent||'']"))
                    if i%40==39: await pg.mouse.click(216,500)
                R.done()
            await pg.evaluate(HOOK,0.17)
            st=None
            for i in range(500):
                st=await pg.evaluate("()=>[game&&game.phase,(document.querySelector('#screen.on h1')||{}).textContent||'',game&&game.view]")
                if st[0] in ('guard','wait') and st[2]=='bat' and not st[1]: 
                    sk=await pg.evaluate("()=>!![...document.querySelectorAll('button,[data-act]')].find(b=>b.offsetParent&&/skip scene/i.test(b.textContent))")
                    if not sk: break
                t=await pg.evaluate("()=>{const all=[...document.querySelectorAll('button,[data-act]')].filter(b=>b.offsetParent);const any=[...document.querySelectorAll('a,span,u,button,[data-act]')].filter(b=>b.offsetParent);const p=all.find(b=>/stpc$|stpr$|streply$/.test(b.dataset.act||''))||any.find(b=>/^skip tutorial/i.test(b.textContent.trim()))||all.find(b=>/skip scene|skip/i.test(b.textContent))||all.find(b=>/^play|start|bat|continue|next|ok|go|ready/i.test(b.textContent.trim()));if(p){const t=p.textContent.trim().slice(0,20);p.click();return t}return null}")
                if not t: await pg.mouse.click(216,500)
                elif 'kip' in t: await pg.mouse.click(216,578)
                await adv(pg,200)
            print('reached',st,flush=True); await pg.screenshot(path=f'/tmp/w3/st{lv}_reach.png')
            for k in range(int(sys.argv[3])):
                ok=False
                for i in range(300):
                    s=await pg.evaluate("()=>[game&&game.phase,(document.querySelector('#screen.on h1')||{}).textContent||'',!![...document.querySelectorAll('button,[data-act]')].find(b=>b.offsetParent&&/skip scene/i.test(b.textContent))]")
                    if s[0] in ('guard','wait') and not s[1] and not s[2] and not await pg.evaluate("()=>!![...document.querySelectorAll('a,span,u,button')].find(b=>b.offsetParent&&/^skip tutorial/i.test(b.textContent.trim()))"): ok=True; break
                    tut=await pg.evaluate("()=>{const any=[...document.querySelectorAll('a,span,u,button,[data-act]')].filter(b=>b.offsetParent);const p=any.find(b=>/stpc$|stpr$/.test((b.dataset&&b.dataset.act)||''))||any.find(b=>/^skip tutorial/i.test(b.textContent.trim()));if(p){p.click();return 1}return 0}")
                    if tut: await adv(pg,200); continue
                    if s[2]: await pg.mouse.click(216,578)
                    if s[2]: await pg.evaluate("()=>{const p=[...document.querySelectorAll('button,[data-act]')].find(b=>b.offsetParent&&/skip scene/i.test(b.textContent));p&&p.click()}")
                    elif s[1]: print('screen',s[1],await clickmain(pg))
                    elif s[0]=='sim': await pg.evaluate("()=>{const b=[...document.querySelectorAll('button,[data-act]')].find(b=>b.offsetParent&&/skip to my/i.test(b.textContent));b&&b.click()}")
                    await adv(pg,150)
                if not ok: print('noguard',s); break
                await adv(pg,300)
                R=Rec(pg,f'st{lv}_b{k}'); await pg.evaluate("()=>{if(game.phase==='guard'){recal();startDelivery()}}")
                tapped=False; msg=None; post=0
                for i in range(420):
                    s=await pg.evaluate("()=>{const g=game;return [g.phase,g.msg&&g.msg.text,g.msg&&g.msg.sub,g.runs,g.wkts,g.balls,g.view]}")
                    if s[0]=='wait' and not tapped and i>3: await pg.evaluate(TAP); tapped=True
                    await R.frame(s)
                    if s[1] and not msg: msg=s
                    if msg: post+=1
                    if (msg and post>60) or (s[0]=='guard' and i>60): break
                R.done(); print(lv,k,msg,flush=True)
        print(errs[:3]); await b.close()
asyncio.run(m())
