# v1.0 video: Gully (India story): the lane (mission 601), then Act 2's franchise league through the dev jump.
import sys, asyncio; sys.path.insert(0, '/home/claude/pcc-social/rig')
from pcc_rig.record import async_playwright, boot, adv, Rec, HOOK, to_guard, record_ball
ADV = '''()=>{ if(typeof CUT!=="undefined"&&CUT&&CUT.on){CUT.choice?cutPick(1):cutAdvance();return 1}
 if(window.TB&&TB.chatOn()){MACT.inchat(document.querySelector('#phapp .phopt')?"0":document.querySelector('#phapp [data-inph="n"]')?"n":"all");return 2} return 0}'''
async def settle(pg, n=600):
    for i in range(n):
        if not await pg.evaluate(ADV): return True
        await adv(pg, 60)
    return False
async def balls(pg, name, k, lead, kind):
    await pg.evaluate(HOOK, lead); await pg.evaluate("(k)=>{window.__kind=k}", kind)
    out = []
    for i in range(k):
        if not await to_guard(pg): break
        m = await record_ball(pg, f'{name}-{i}', after_result=70); out.append(m); print(name, i, m, flush=True)
        if await pg.evaluate("()=>!game||!game.sl||game.sl.over"): break
    return out
async def main(tag, lead, which):
    async with async_playwright() as p:
        b, pg, errs = await boot(p); await adv(pg, 1500)
        await pg.evaluate("()=>{try{store.settings.tutDone=true}catch(e){}}")
        await pg.evaluate('MACT.stslots()'); await adv(pg, 300); await pg.evaluate('MACT.stpick("india")'); await adv(pg, 1500)
        await pg.evaluate('[1,2,3].forEach(n=>localStorage.removeItem(TB.KEY(n)));MACT.inslots()'); await adv(pg, 300)
        await pg.evaluate('MACT.ingo(1)'); await adv(pg, 200)
        await pg.evaluate('document.getElementById("infirst").value="Arjun";document.getElementById("inlast").value="Mehra";MACT.innext()'); await adv(pg, 200)
        await pg.evaluate('MACT.inlook("skin|"+SKINPAL[5]);MACT.innext()'); await adv(pg, 200)
        await pg.evaluate('MACT.inlook("city|MUM");MACT.innext()'); await adv(pg, 1500)
        if 'lane' in which:
            R = Rec(pg, f'v1-gully-scene{tag}'); 
            for i in range(150):
                await R.frame()
                if i % 40 == 39: await pg.evaluate("()=>{if(CUT&&CUT.on&&!CUT.choice)cutAdvance()}")
            R.done()
        await settle(pg); await adv(pg, 300)
        if 'lane' in which:
            await pg.evaluate('MACT.ingo2(601)'); await adv(pg, 2200); await settle(pg)
            await balls(pg, f'v1-lane{tag}', 5, lead, 'loft')
        if 'league' in which:
            await pg.evaluate('(()=>{try{pauseMatch();leaveMatch()}catch(e){}})()'); await adv(pg, 800)
            await pg.evaluate("()=>{window.__PCC_DEV=1;window.__isLive=()=>false;MACT.inslots();MACT.indev(\"2|2\")}"); await adv(pg, 500)
            await pg.evaluate('()=>{storyState.first="Arjun";storyState.last="Mehra"}'); await pg.evaluate('MACT.inplay()'); await adv(pg, 400)
            R = Rec(pg, f'v1-franchise{tag}')
            await R.run(0.8)
            for a in ['pat|hoops', 'an|tiger', 'sh|round', 'c|#1f5fb8']:
                await pg.evaluate('(a)=>MACT.infrc(a)', a); await R.run(0.5)
            await pg.evaluate('document.getElementById("infrn").value="Mumbai Mavericks"'); await R.run(0.8)
            R.done()
            await pg.evaluate('MACT.infrok()'); await adv(pg, 500); await settle(pg); await adv(pg, 400)
            await pg.screenshot(path=f'/tmp/ex/gl-card{tag}.png')
            await pg.evaluate('MACT.ingo2(621)'); await adv(pg, 2200); await settle(pg)
            await balls(pg, f'v1-league{tag}', 5, lead, 'loft')
        print('errs', errs[:4]); await b.close()
asyncio.run(main(sys.argv[1], float(sys.argv[2]), sys.argv[3]))
