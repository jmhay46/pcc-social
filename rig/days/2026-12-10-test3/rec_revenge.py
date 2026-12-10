# Script 2 take search. Exhibition T20 AUS v NZ, we bowl. Tap timing only (Bowl tap, run-up and release bars near best);
# aim is the tap point (full, straight). Records every ball; SUCCESS when a FOUR (balls 1-5 of the over) is followed by
# BOWLED on the next ball. usage: rec_revenge.py tag
import asyncio, sys, time, json
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig.record import async_playwright, boot, adv, Rec, SETUP_EX, clickmain
tag = sys.argv[1]
AUTO = "()=>{const e=bowlState;if(!e)return null;const a=e.bar;window.__bq=window.__bq||{};if(e.phase==='runup'){const q=barQ(a.m1,1);if(q>=.97||(window.__bq.l1>q&&q>.8)){lockBar1(false)}window.__bq.l1=q}else if(e.phase==='release'){const q=barQ(a.m2,2);if(q>=.97||(window.__bq.l2>q&&q>.8)){lockBar2(false)}window.__bq.l2=q}else{window.__bq={}};return [e.phase,e.banner&&e.banner.head,(e.oi&&e.oi.b)]}"
async def main():
    t0 = time.time()
    async with async_playwright() as p:
        for att in range(20):
            if time.time() - t0 > 1500: print("BUDGET OUT"); return
            b, pg, errs = await boot(p); await adv(pg, 800)
            await pg.evaluate(SETUP_EX, {'fmt': 'T20', 'my': 'AUS', 'opp': 'NZ', 'first': 'b'}); await adv(pg, 200); await pg.evaluate('MACT.exgo()')
            prev = None
            for k in range(120):
                if time.time() - t0 > 1500: break
                for i in range(300):
                    st = await pg.evaluate("()=>[typeof bowlState!=='undefined'&&bowlState&&bowlState.phase,(document.querySelector('#screen.on h1')||{}).textContent||'']")
                    if st[0] == 'aim' and not st[1]: break
                    if st[1]: await clickmain(pg)
                    await adv(pg, 100)
                await adv(pg, 300)
                name = f"{tag}_a{att}_{k}"
                R = Rec(pg, name); await R.run(.4)
                await pg.evaluate("()=>bowlClick({button:0,clientX:216,clientY:470})")
                head = None; ob = None
                for i in range(420):
                    s = await pg.evaluate(AUTO); await R.frame(s)
                    if s and s[1] and not head: head = s[1]
                    if s: ob = s[2]
                    if s and s[0] == 'aim' and i > 40: break
                R.done()
                print(att, k, head, "ball#", ob, flush=True)
                if prev and prev[1] and "FOUR" in prev[1] and head and "BOWLED" in head and prev[2] is not None and prev[2] % 6 != 0:
                    print("SUCCESS", prev[0], name, flush=True); await b.close(); return
                prev = (name, head, ob)
            await b.close()
asyncio.run(main())
