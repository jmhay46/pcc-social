# Bowl real deliveries in an exhibition T20 (we bowl first, AUS v NZ). Only the tap timing is automated:
# tap to start the run-up, lock the run-up bar and the release bar near their best point. Aim = default tap point.
# usage: rec_bowl.py tag nballs aimx aimy
import asyncio, sys
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig.record import async_playwright, boot, adv, Rec, SETUP_EX, clickmain
tag, nb = sys.argv[1], int(sys.argv[2]); ax, ay = float(sys.argv[3]), float(sys.argv[4])
AUTO = "()=>{const e=bowlState;if(!e)return null;const a=e.bar;window.__bq=window.__bq||{};if(e.phase==='runup'){const q=barQ(a.m1,1);if(q>=.97||(window.__bq.l1>q&&q>.8)){lockBar1(false)}window.__bq.l1=q}else if(e.phase==='release'){const q=barQ(a.m2,2);if(q>=.97||(window.__bq.l2>q&&q>.8)){lockBar2(false)}window.__bq.l2=q}else{window.__bq={}};const g=game||{};return [e.phase,e.banner&&e.banner.head,g.runs,g.wkts,g.balls,e.bar.q1,e.bar.q2]}"
async def main():
    async with async_playwright() as p:
        b, pg, errs = await boot(p); await adv(pg, 800)
        await pg.evaluate(SETUP_EX, {'fmt': 'T20', 'my': 'AUS', 'opp': 'NZ', 'first': 'b'}); await adv(pg, 200); await pg.evaluate('MACT.exgo()')
        for k in range(nb):
            for i in range(300):
                st = await pg.evaluate("()=>[typeof bowlState!=='undefined'&&bowlState&&bowlState.phase,(document.querySelector('#screen.on h1')||{}).textContent||'']")
                if st[0] == 'aim' and not st[1]: break
                if st[1]: print('screen', st[1], await clickmain(pg), flush=True)
                await adv(pg, 100)
            await adv(pg, 400)
            R = Rec(pg, f'{tag}_{k}'); await R.run(.6)
            await pg.evaluate(f"()=>bowlClick({{button:0,clientX:{ax},clientY:{ay}}})")
            last = None; seen = []
            for i in range(360):
                s = await pg.evaluate(AUTO); await R.frame(s)
                if s and (not seen or seen[-1] != s[0]): seen.append(s[0])
                if s and s[0] == 'aim' and i > 40: break
                last = s
            R.done(); print(k, seen, last, flush=True)
        print(errs[:3]); await b.close()
asyncio.run(main())
