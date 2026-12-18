# v1.0 video: Tournament mode, real UI and play from the dev build. Clicks are the only automation.
import sys, asyncio, json; sys.path.insert(0, '/home/claude/pcc-social/rig')
from pcc_rig.record import async_playwright, boot, adv, Rec, HOOK, to_guard, record_ball, clickmain
CL = open('/tmp/ex/click.js').read()
async def main(tag):
    async with async_playwright() as p:
        b, pg, errs = await boot(p); await adv(pg, 1500)
        await pg.evaluate("()=>{try{store.settings.tutDone=true}catch(e){}}")
        R = Rec(pg, f'v1-tn-menu{tag}')
        async def hold(s): await R.run(s)
        async def click(rx, s=0.6):
            r = await pg.evaluate(CL, rx); print('click', rx, r, flush=True); await hold(s)
        await hold(0.6); await click('^tournament', 1.4); await click('^play', 0.9)     # cup posters -> cup presets
        await click('^T20 World Cup', 0.9); await click('^india$', 0.5); await click('^start', 1.0)
        await click('^sim all', 0.25); await click('^tap again', 1.6)
        await pg.evaluate("()=>window.scrollTo(0,0)"); await click('^bracket', 2.2)
        R.done()
        fin = await pg.evaluate("()=>document.querySelector('#screen.on').innerText.slice(0,600)"); print(fin)
        await b.close()
asyncio.run(main(sys.argv[1] if len(sys.argv) > 1 else ''))
