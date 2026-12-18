import asyncio, sys, json, os
os.environ.setdefault("PCC_PUBLIC", "/home/claude/pcc-main/public/")
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig.record import async_playwright, boot, adv, Rec, to_guard, record_ball, STATE, SETUP_EX, clickmain
from pcc_rig import seeds
async def career(pg, name='Pixel Legend'):
    await pg.evaluate("(n)=>{try{store.settings.tutDone=true}catch(e){};startCreate();draft.name=n;draft.custom=true;draft.cname='Pixel CC';draft.step=3;draftView()}", name)
    await adv(pg,300); await pg.evaluate("()=>{document.querySelector('[data-act=create]').click()}"); await adv(pg,800)
async def kittab(pg, coins=5000):
    await pg.evaluate("(c)=>{const l=store.profile.lk;l.coins=c;const t=[...document.querySelectorAll('[data-act=tab]')].find(b=>/kit bag/i.test(b.textContent));t.click()}", coins)
    await adv(pg,500)
