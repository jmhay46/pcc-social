"""Jump straight to a moment and record it (Michael, 11 Dec: "we should be able to set up / jump straight to moments").

Every helper sets up the situation directly (no playing through menus or innings), then records with the game's
own logic. Nothing is faked: kit bag results, shots and wickets are still the game's; the helpers only choose
the starting state and which of the game's possible outcomes to keep.

    import asyncio
    from pcc_rig import moments as MO
    asyncio.run(MO.kit_pull("legendary", "kit_leg"))                 # a LEGENDARY! kit bag reveal
    asyncio.run(MO.kit_pull("epic", "kit_epic", first=True))         # a new player's first bag (always epic)
    asyncio.run(MO.career_ball("space4", MO.KIT["space"], base=1001)) # career at Outer Space, Rainbow trail, a four
    asyncio.run(MO.ex_ball("six_ind", "IND", "ENG", base=5010))       # first-ball six, India v England
    asyncio.run(MO.story("story1", 1))                                # Road to Glory level 1 opening scene
    asyncio.run(MO.find_ex("IND", "ENG", "SIX"))                      # search seeds for a result, then ex_ball it

Set PCC_PUBLIC to the build to film: /home/claude/pcc-main/public/ for live-only features, pcc-dev for dev.
Known programmes are in stats/seed-library.json (check them first; re-check after a game build change).
"""
import json
from .record import async_playwright, boot, adv, Rec, to_guard, record_ball, STATE, SETUP_EX, clickmain
from . import seeds

# Kit sets to equip (ids from window.__lkAll; rar l = legendary, e = epic)
KIT = {
    "space": {"stad": "s_space", "trail": "t_rainbow", "decal": "d_galaxy", "sb": "b_galaxy"},       # all legendary
    "volcano": {"stad": "s_volcano", "trail": "t_fire", "decal": "d_flame", "sb": "b_lava"},         # all epic
}
RAR = {"common": "c", "rare": "r", "epic": "e", "legendary": "l"}

_CLICK = "(re)=>{const b=[...document.querySelectorAll('#screen.on [data-act], button')].find(b=>b.offsetParent&&new RegExp(re,'i').test(b.textContent));if(b){b.click();return b.textContent.trim()}return null}"
_OPEN = "()=>{const b=document.querySelector('[data-act=\"m:lkopen\"]');if(b){b.click();return 1}return 0}"
_AGAIN = "()=>{const b=[...document.querySelectorAll('button')].find(b=>b.offsetParent&&/open another/i.test(b.textContent));if(b){b.click();return 1}return 0}"
_NEWEST = "()=>{const A=window.__lkAll||[],x=store.profile.lk.hist[0],it=A.find(i=>i.id===x.id);return [x.id,it&&it.rar,it&&it.name,it&&it.cat]}"  # hist is newest-first


async def career(pg, name="Pixel Legend", club="Pixel CC"):
    """A fresh career (spoof name) straight to its hub."""
    await pg.evaluate("(a)=>{try{store.settings.tutDone=true}catch(e){};startCreate();draft.name=a[0];draft.custom=true;draft.cname=a[1];draft.step=3;draftView()}", [name, club])
    await adv(pg, 300); await pg.evaluate("()=>document.querySelector('[data-act=create]').click()"); await adv(pg, 800)


async def equip(pg, kit):
    """Own and wear kit items in the current career (cosmetics only show in career mode)."""
    await pg.evaluate("(e)=>{const l=store.profile.lk;for(const k in e){l.own[e[k]]=1;l.eq[k]=e[k]};try{save()}catch(x){}}", kit)


async def kit_pull(rarity, clip, first=False, coins=1400, max_opens=200):
    """Record one kit bag opening that lands on `rarity`. The result is decided when the bag is clicked, so this
    opens bags off-camera (Tap to skip time) until the click gives the wanted rarity, then records that reel and
    reveal (8 s). Coins are topped back to `coins` before each bag so the screen shows a normal balance.
    first=True records a new player's first bag, which the game always makes epic."""
    async with async_playwright() as p:
        b, pg, errs = await boot(p); await adv(pg, 1200); await career(pg)
        await pg.evaluate("(c)=>{store.profile.lk.coins=c;[...document.querySelectorAll('[data-act=tab]')].find(b=>/kit bag/i.test(b.textContent)).click()}", coins)
        await adv(pg, 500)
        if first:
            R = Rec(pg, clip); await R.run(.3); await pg.evaluate(_OPEN); await R.run(7.7); R.done()
            r = await pg.evaluate(_NEWEST); await b.close(); return r
        await pg.evaluate(_OPEN); await adv(pg, 7500)
        for k in range(max_opens):
            await pg.evaluate("(c)=>{store.profile.lk.coins=c}", coins)
            await pg.evaluate(_AGAIN); r = await pg.evaluate(_NEWEST)
            if r[1] == RAR[rarity]:
                R = Rec(pg, clip); await R.run(8.0); R.done(); await b.close(); return r
            await adv(pg, 7300)
        await b.close()


async def _live(pg, kind, lead, rec=None):
    await to_guard(pg)
    await pg.evaluate("(a)=>{window.__kind=a[0];window.__lead=a[1]}", [kind, lead])
    if rec: return await record_ball(pg, rec, after_result=80)
    await adv(pg, 300); await pg.evaluate("()=>{if(game.phase==='guard'){recal();startDelivery()}}")
    for _ in range(120):
        await pg.clock.run_for(100); s = await pg.evaluate(STATE)
        if s[0] == "wait": await pg.evaluate("()=>{const c=document.querySelector('canvas');c&&c.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))}")
        if s[1]: return s


async def ex_ball(clip, my, opp, base, fmt="T20", kind="loft", lead=0.12):
    """Exhibition, `my` batting first, first ball, seeded programme `base`. clip=None just plays it fast and
    returns the result (for searching)."""
    async with async_playwright() as p:
        b, pg, errs = await boot(p, init_js=seeds.init_js({"base": base, "br": {}})); await adv(pg, 800)
        await pg.evaluate(SETUP_EX, {"fmt": fmt, "my": my, "opp": opp, "first": "a"}); await adv(pg, 200)
        await pg.evaluate("MACT.exgo()"); await adv(pg, 1500)
        await pg.evaluate("(f)=>__fast(f)", clip is None)
        m = await _live(pg, kind, lead, clip); await b.close(); return m


async def find_ex(my, opp, want="SIX", start=5000, n=60, **kw):
    """Search seeds for a first-ball result (SIX, FOUR, BOWLED...). Returns the base to pass to ex_ball."""
    for base in range(start, start + n):
        m = await ex_ball(None, my, opp, base, **kw)
        if m and m[1] and want in m[1]: return base, m


async def career_ball(clip, kit, base, kind="loft", lead=0.12):
    """A fresh career wearing `kit`, first fixture, skip to my innings, record the first live ball (seeded)."""
    async with async_playwright() as p:
        b, pg, errs = await boot(p, init_js=seeds.init_js({"base": base, "br": {}})); await adv(pg, 1200)
        await career(pg); await equip(pg, kit); await pg.evaluate(_CLICK, "play fixture")
        for _ in range(80):
            await adv(pg, 300)
            h = await pg.evaluate("()=>[game&&game.phase,(document.querySelector('#screen.on h1')||{}).textContent||'']")
            if h[0] in ("guard", "wait") and not h[1]: break
            if await pg.evaluate(_CLICK, "skip to my innings"): continue
            if h[1]: await clickmain(pg)
        await pg.evaluate("(f)=>__fast(f)", clip is None)
        m = await _live(pg, kind, lead, clip); await b.close(); return m


async def story(clip, level, secs=12, tap_every=45, taps=None):
    """Road to Glory (story '1') straight into `level`, recording its scene; taps advance the dialogue
    (taps=[frames] taps only then, so a line can be held long enough to read)."""
    async with async_playwright() as p:
        b, pg, errs = await boot(p); await adv(pg, 1200)
        await pg.evaluate("()=>{MACT.stgo('1');STU.first='Pixel';STU.last='Legend';STU.step=3;stSetupView();MACT.stnext()}")
        await adv(pg, 500); await pg.evaluate("(v)=>window.__stPlayLevel(v)", level); await adv(pg, 300)
        R = Rec(pg, clip)
        for i in range(int(secs * 30)):
            await R.frame(await pg.evaluate("()=>[game&&game.phase,(document.querySelector('#screen.on h1')||{}).textContent||'']"))
            if (i in taps) if taps else i % tap_every == tap_every - 1: await pg.mouse.click(216, 500)
        R.done(); await b.close()
