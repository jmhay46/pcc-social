from lib3 import *
import sys
NAME=sys.argv[1]; NB=int(sys.argv[2]); LEAD=float(sys.argv[3])
async def m():
    async with async_playwright() as p:
        b,pg,errs=await boot(p)
        await adv(pg,800)
        # rename England's opener in the Editor first (same save the exhibition reads)
        await pg.evaluate("MACT.edhub();MACT.exed();MACT.exedk('ENG');MACT.exepick('0')")
        await pg.evaluate("()=>{document.getElementById('exe_n').value='Pixel Legend';MACT.exepsave()}")
        await pg.evaluate(SETUP_EX,{'fmt':'T20','my':'ENG','opp':'AUS'}); await adv(pg,200)
        await pg.evaluate('MACT.exgo()'); await pg.evaluate(HOOK,LEAD)
        for k in range(NB):
            ok=await to_guard(pg)
            if not ok: print('noguard'); break
            await adv(pg,300)
            R=Rec(pg,f'{NAME}_b{k}'); await pg.evaluate("()=>{if(game.phase==='guard'){recal();startDelivery()}}")
            tapped=False; msg=None; post=0
            for i in range(420):
                s=await pg.evaluate("()=>{const g=game;return [g.phase,g.msg&&g.msg.text,g.msg&&g.msg.sub,g.runs,g.wkts,g.balls]}")
                if s[0]=='wait' and not tapped and i>3: await pg.evaluate(TAP); tapped=True
                await R.frame(s)
                if s[1] and not msg: msg=s
                if msg: post+=1
                if (msg and post>75) or (s[0]=='guard' and i>60): break
            R.done(); print(NAME,k,msg,flush=True)
        print(errs[:3]); await b.close()
asyncio.run(m())
