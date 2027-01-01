# "Can I choose who bowls?": the over card with the bowler list (build 977 on), a tap on a different man.
import asyncio,sys,os; os.environ.setdefault("PCC_PUBLIC","/tmp/old/1070/public/"); sys.path.insert(0,"/home/claude/pcc-social/rig")
from pcc_rig.record import *
async def main():
    async with async_playwright() as p:
        b,pg,errs=await boot(p); ev=pg.evaluate; await adv(pg,800)
        await ev("()=>{window.__exFirst='opp'}"); await ev(SETUP_EX,{"fmt":"T20","my":"AUS","opp":"IND","first":"b"}); await adv(pg,200); await ev("MACT.exgo()"); await adv(pg,1200)
        print(await ev("()=>[(document.querySelector('#screen.on h1')||{}).textContent,document.querySelectorAll('.bpb').length]"))
        # a few overs in, as if bowled: the opening overs are played out by the game's own ball function
        await ev("""()=>{const o=game.oi;[...document.querySelectorAll('#screen .btn')].find(b=>/^(Bowl the over|C)/.test(b.textContent)).click()}"""); await adv(pg,600)
        for k in range(9):
            await ev("""(k)=>{const o=game.oi;if(!bowlState)return;bowlState.ocb=[['1','r']];const q=['0','1','4','0','2','1','0','W'];let i=k*3;while(!o.needOver&&!o.done)oiBall(o,q[i++%8]);bowlLiveDone()}""",k); await adv(pg,700)
            if k<8: await ev("()=>{const c=document.getElementById('ovc');if(c&&c.querySelector('.ovGo'))c.querySelector('.ovGo').click();else{const b=[...document.querySelectorAll('#screen.on .btn')].find(b=>/Bowl the over|Continue/i.test(b.textContent));b&&b.click()}}"); await adv(pg,700)
        print(await ev("()=>[!!document.getElementById('ovc'),(document.getElementById('ovc')||document.querySelector('#screen')).innerText.slice(0,500)]"))
        r=Rec(pg,sys.argv[1]); await r.run(1.6)
        n=await ev("()=>document.querySelectorAll('.bpb').length")
        for i,w in (((2,.7),(1,1.3)) if n else ((0,2),)):
            if not n: await r.run(w); break
            await ev("(i)=>{const L=[...document.querySelectorAll('.bpb')];L[Math.min(i,L.length-1)].click()}",i); await r.run(w)
        r.done()
        if not n: await b.close(); return
        # one player's page: his Fielding rating
        await ev("()=>{MACT.nt('editor');MACT.exed();MACT.exedk('AUS');MACT.exepick('3')}"); await adv(pg,900)
        print(await ev("()=>{const e=[...document.querySelectorAll('#screen *')].filter(e=>/^Fielding/i.test(e.textContent.trim())&&e.children.length<3).pop();e&&e.scrollIntoView({block:'center'});return e&&e.outerHTML.slice(0,200)}")); await adv(pg,400)
        r=Rec(pg,"fldpage"); await r.run(1.2); r.done(); print(n,errs[:3]); await b.close()
asyncio.run(main())
