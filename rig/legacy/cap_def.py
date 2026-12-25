from lib3 import *
import sys
NAME=sys.argv[1]; LEAD=float(sys.argv[2])
INFO="()=>{const g=game;window.__fs=g&&g.field&&[g.field.label||g.field.key,g.field.stance];if(!g)return null;let st=null;try{st=striker()}catch(e){};const f=g.bw&&g.bw.fld;return {ph:g.phase,balls:g.balls,runs:g.runs,wk:g.wkts,msg:g.msg&&g.msg.text,sub:g.msg&&g.msg.sub,st:st&&st.name,ns:(()=>{try{return nonStriker().name}catch(e){return null}})(),sr:st&&[st.runs,st.balls],fld:window.__fs,note:g.bw&&g.bw.fldNote,scr:(document.querySelector('#screen.on h1')||{}).textContent||''}}"
async def m():
    async with async_playwright() as p:
        b,pg,errs=await boot(p)
        await adv(pg,800)
        await pg.evaluate("MACT.edhub();MACT.exed();MACT.exedk('ENG');MACT.exepick('0')")
        await pg.evaluate("()=>{document.getElementById('exe_n').value='Pixel Legend';document.getElementById('exe_b').value='99';MACT.exepsave()}")
        await pg.evaluate(SETUP_EX,{'fmt':'T20','my':'ENG','opp':'AUS'}); await adv(pg,200)
        await pg.evaluate('MACT.exgo()'); await pg.evaluate(HOOK,LEAD)
        sixes=0; k=0; lastb=-1; simd=0
        for it in range(20000):
            s=await pg.evaluate(INFO)
            if not s: await adv(pg,100); continue
            if s['scr']: print('screen',s['scr'],await clickmain(pg),flush=True); await adv(pg,100); continue
            if s['wk'] and s['wk']>0 and 'Legend' not in str(s['st']) and s['balls']<60:
                pass
            if s['balls']>=1 and s['st'] and 'Pixel Legend' not in (s['st'],s['ns']): print('DEAD',s['balls'],flush=True); break
            if s['balls']!=lastb: lastb=s['balls']; print('ball',s['balls'],s['runs'],s['wk'],s['st'],s['sr'],s['fld'],s['note'],flush=True)
            await pg.evaluate("(b)=>{window.__kind='loft'}",s['balls'])
            if s['ph']=='guard':
                if s['balls']<90 and simd<12:
                    simd+=1; await pg.evaluate("MACT.exsim('5')"); await adv(pg,500); continue
                rec = s['balls']>=90 and s['st']=='Pixel Legend' 
                if s['wk']>=1 and s['balls']<36:
                    out=await pg.evaluate("()=>{try{return (game.inn&&0)||[...(game.bats||[])].map(x=>x&&[x.name,x.out]).slice(0,3)}catch(e){return String(e)}}")
                if rec:
                    await adv(pg,300)
                    R=Rec(pg,f'{NAME}_d{k}'); await pg.evaluate("()=>{if(game.phase==='guard'){recal();startDelivery()}}")
                    tapped=False; msg=None; post=0
                    for i in range(460):
                        q=await pg.evaluate("()=>{const g=game;return [g.phase,g.msg&&g.msg.text,g.msg&&g.msg.sub,g.runs,g.wkts,g.balls]}")
                        if q[0]=='wait' and not tapped and i>3: await pg.evaluate(TAP); tapped=True
                        await R.frame(q)
                        if q[1] and not msg: msg=q
                        if msg: post+=1
                        if (msg and post>75) or (q[0]=='guard' and i>60): break
                    R.done(); print('REC',NAME,k,msg,flush=True); k+=1
                    if msg and msg[1]=='SIX!': sixes+=1
                    if sixes>=2 or k>=14: break
                    continue
                await pg.evaluate("()=>{recal();startDelivery()}")
            elif s['ph']=='wait':
                if s['balls']<90 and simd<12:
                    simd+=1; await pg.evaluate("MACT.exsim('5')"); await adv(pg,500); continue
                if s['balls']>=90 and s['st']=='Pixel Legend':
                    await pg.evaluate("()=>{game.phase='guard'}"); continue
                await pg.evaluate(TAP)
            if s['balls']>=36 and 'Legend' not in str(s['st']) and s['ph']=='guard' and k==0:
                pass
            if s['balls']>119 or (s['balls']>=90 and 'Legend' not in str([s['st']])+str(s.get('sr')) and False): break
            await adv(pg,250)
        print(errs[:3]); await b.close()
asyncio.run(m())
