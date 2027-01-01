"""Film everything in 1.3 that isn't a ball: cutscenes, the kit bag shop, tournaments, the Community page, stories, stadiums.
(27 Dec 2026, Michael: "update our social media video making to the v1.3 rigs, so the new designs".)

Nothing in the game is changed. Every helper jumps to a screen or scene the way the game's own tests do, then records it frame by
frame (record.py). Clips land in /tmp/rig/clips/<clip>/ like everything else.

    import asyncio
    from pcc_rig import features as F
    asyncio.run(F.moments([("tr-trophy", "tn_trophy", {"lvl": "nat", "tod": "night"}, {"comp": "T20 World Cup"}, 3, 3.5)]))
    asyncio.run(F.bag("tr-bag", "marquee", "l"))          # opens bags off camera until one lands on a Legendary or better
    asyncio.run(F.community("tr-comm"))                    # the Community page, against the game's own stand-in server
    asyncio.run(F.cup("tr-cup"))                           # Tournament: set up, groups, bracket
    asyncio.run(F.stadium("tr-volcano", "s_volcano"))      # batting in a stadium, no ball searched for

- `moments`: [(clip, kind, match, event, seed, seconds)]. Kinds are MO.REC's (open walkout hundred six wicket m_hattrick end
  tn_anthem tn_walk tn_trophy ms ...); `match` is MO.fakeX's {lvl: club|state|nat|fr, tod: day|dusk|night, fmt, sit}, plus any field
  to set on X (my, op, myName, opName, you: {name, runs, balls}). The seed picks which version of the scene plays: same seed, same scene.
- `bag(..., item="mythic")`: straight to the bag's Mythic (d_liquidgold in "treasury", d_magma in "heatwave" ...), one take. A Mythic is
  about a 1 in 100 open, so say so if an advert leans on it.
- `bag`: the pretend shop (?shopdemo=1). The reel's result is decided at the press, so bags are opened off camera until one gives the
  tier (as moments.kit_pull does). The odds are the game's own.
- The Community page's edits, names and load counts are samples typed in here (SAMPLE), because the real server can't be reached.
"""
import json, os, re
from .record import async_playwright, boot, adv, Rec

ROOT = "/home/claude/pcc-dev/"
CLICK = "(s)=>{const e=[...document.querySelectorAll(s)].find(e=>e.offsetParent);if(e){e.click();return 1}return 0}"


async def _wait(pg, js, n=80):
    """Step the game and give real time for lazy parts to load until js is true."""
    for _ in range(n):
        if await pg.evaluate(js): return True
        await adv(pg, 100); await pg.wait_for_timeout(40)
    raise RuntimeError("never ready: " + js)


async def _open(p, q="", init=""):
    b, pg, errs = await boot(p, init_js=init, q=q)
    # the phone's Skip scene button is the viewer's, not the film's
    await pg.evaluate("()=>{const e=[...document.querySelectorAll('body>button.pxb')].find(e=>e.textContent==='Skip scene');if(e)e.style.setProperty('visibility','hidden')}")
    await _wait(pg, "()=>typeof MACT!=='undefined'&&!!MACT.nt")
    await adv(pg, 1500); await pg.wait_for_timeout(300); await adv(pg, 500)
    return b, pg, errs


async def _run(R, pg, secs, step=None):
    for i in range(int(secs * 30)):
        if step: await step(i)
        await R.frame(None)


PLAY = r"""([kind,m,ev,seed])=>{const {you,...rest}=m,base={lvl:'nat',tod:'night',fmt:'T20',sit:'normal'};
 const X=MO.fakeX(Object.assign(base,rest));for(const k in rest)X[k]=rest[k];if(you)Object.assign(X.you,you);X.ev=ev||{};
 try{hide()}catch(e){}window.__moEnd=0;MO.play(kind,X,()=>{window.__moEnd=1},{lab:1,seed,talk:kind==='ms'})}"""


async def moments(L):
    async with async_playwright() as p:
        for clip, kind, m, ev, seed, secs in L:
            b, pg, errs = await _open(p)
            await _wait(pg, "()=>!!(window.MO&&MO.ready&&MO.REC&&MO.REC.ms&&MO.fakeX&&MO.REC.tn_trophy)", 300)
            await pg.evaluate(PLAY, [kind, m, ev, seed])
            R = Rec(pg, clip)
            for _ in range(int(secs * 30)):
                if await pg.evaluate("()=>window.__moEnd"): break
                await R.frame(None)
            R.done(); print(clip, await pg.evaluate("()=>MO.lastBuilt&&MO.lastBuilt.combo"), errs, flush=True); await b.close()


async def bag(clip, bag_id="marquee", tier="l", secs=6.0, item=None):
    want = {"c": "crelm", "r": "relm", "e": "elm", "l": "lm", "m": "m"}[tier]
    async with async_playwright() as p:
        for t in range(40):
            b, pg, errs = await _open(p, "?shopdemo=1", f"window.__t={t};")
            await pg.evaluate("MACT.nt('locker')"); await _wait(pg, "()=>!!document.querySelector('.shbg')", 300)
            # item="mythic": the draw's random number is the top one, which is the Mythic's slice of the odds, so one take is enough
            await pg.evaluate("(m)=>{const f=window.__shopFake;window.__shopFake=(n,x)=>{const r0=Math.random;if(n==='kit_open'&&m)Math.random=()=>.99999;return f(n,x).then(r=>{Math.random=r0;if(n==='kit_open')window.__got=r;return r})}}", item == "mythic")
            await pg.evaluate("(g)=>__shopGo(g)", bag_id); await adv(pg, 600)
            R = Rec(pg, clip)
            await _run(R, pg, .5)
            await pg.evaluate(CLICK, ".shop[data-act='m:shopen']")
            it = None
            for i in range(60):
                await R.frame(None)
                it = await pg.evaluate("()=>window.__got&&(__got.item||__got.id)")
                if it: break
            rar = await pg.evaluate("(i)=>{const a=Object.values(__SHOPCAT.items).join(';').split(';').map(s=>s.split('|')).find(a=>a[0]===i);return a?[a[3],a[1]]:null}", it)
            print("bag try", t, it, rar, flush=True)
            if rar and rar[0] in want:
                await _run(R, pg, secs); R.done(); await b.close(); return rar
            await b.close()
            import shutil; shutil.rmtree(R.d, ignore_errors=True)


SAMPLE = [("90s Throwback Kits", "Every team in the colours I grew up with.", ["AUS", "ENG", "NZ", "SA", "WI"], 412),
          ("The All Moustache XI", "Eleven players, eleven moustaches, no apologies.", ["AUS"], 268),
          ("My Local Club, Div 4", "The whole Saturday side. Dave opens the batting.", ["ENG"], 143),
          ("Monsoon League", "Four new squads and brighter colours.", ["IND", "SL", "BAN", "PAK"], 97)]


async def community(clip, secs=4):
    fake = re.search(r"FAKE = r'''(.*?)'''", open(ROOT + "tests/community.py").read(), re.S).group(1)
    init = fake + "__mkFake();(()=>{const S=" + json.dumps(SAMPLE) + ";const C={AUS:'#ffcc00',ENG:'#1f3a8a',NZ:'#15131c',SA:'#0b6b3a',WI:'#7a1f2b',IND:'#1155cc',SL:'#1d4fa0',BAN:'#0b6b3a',PAK:'#0f7a3f'};" \
        "const by=['cover_drive_ken','Tash_11','sunday_seamer','gully_king'];__W.name='you';__W.list.splice(0,99,...S.map((s,i)=>({id:i+1,title:s[0],descr:s[1],by:by[i],teams:s[2],cols:C,tags:['Names','Colours','Squads'],loads:s[3]*3,week:s[3],ver:1,mine:false,got:null,from:null})));})();"
    async with async_playwright() as p:
        b, pg, errs = await _open(p, "?community=1", init)
        await pg.evaluate("()=>{PCCCloud.signedIn=true;PCCCloud.uid='u1';MACT.nt('editor')}"); await adv(pg, 500)
        await pg.evaluate("MACT.comm()"); await _wait(pg, "()=>!!document.querySelector('.cmk')", 300); await adv(pg, 600)
        R = Rec(pg, clip)
        async def scroll(i):
            t = max(0, min(1, (i - 12) / 60)); t = t * t * (3 - 2 * t)
            await pg.evaluate("(y)=>{document.querySelector('#screen').scrollTop=y}", 420 * t)
        await _run(R, pg, secs, scroll); R.done(); print(errs); await b.close()


async def editor_player(clip, team="AUS", slot=3, secs=3):
    """The Editor's own player page."""
    async with async_playwright() as p:
        b, pg, errs = await _open(p)
        await pg.evaluate("(a)=>{MACT.nt('editor');MACT.exed();MACT.exedk(a[0]);MACT.exepick(String(a[1]))}", [team, slot]); await adv(pg, 800)
        R = Rec(pg, clip); await _run(R, pg, secs); R.done(); await b.close()


async def cup(clip, my="IND"):
    """Tournament: <clip>-home, then <clip>-bracket at the semi-finals. Sims until your side is still in it (a few tries)."""
    tab = "(re)=>{const e=[...document.querySelectorAll('button')].find(e=>e.offsetParent&&new RegExp('^'+re,'i').test(e.textContent.trim()));if(e){e.click();return e.textContent}return null}"
    async with async_playwright() as p:
        b, pg, errs = await _open(p)
        await pg.evaluate("MACT.tn()"); await _wait(pg, "()=>window.TN&&TN.PRESETS&&!!document.querySelector('#screen .tnpick')", 300)
        for k in range(12):
            await pg.evaluate("(m)=>{[1,2,3].forEach(n=>TN.save('cup'+n,null));MACT.tnkp('cup');MACT.tnpre('t20wc');MACT.tnset('my|'+m);MACT.tnset('ctl|team');MACT.tnstart()}", my); await adv(pg, 600)
            if k == 0:
                R = Rec(pg, clip + "-home"); await _run(R, pg, 1.5); R.done()
            for _ in range(2): await pg.evaluate("()=>{try{MACT.tnsimstage()}catch(e){}}"); await adv(pg, 500)
            await pg.evaluate(tab, "Bracket"); await adv(pg, 500)
            t = await pg.evaluate("()=>document.querySelector('#screen').innerText")
            if {"IND": "India", "AUS": "Australia"}.get(my, my).lower() in t.lower(): break
        R = Rec(pg, clip + "-bracket"); await _run(R, pg, 1.5); R.done(); print(t[:300], errs); await b.close()


async def paper(clip, name="Dee Taylor", club="Wattle Creek", secs=2.5):
    """A career's newspaper: sims a round (with a This week answer after each match) until the first paper is out, then opens it."""
    async with async_playwright() as p:
        b, pg, errs = await _open(p); ev = pg.evaluate
        await ev("(a)=>{startCreate();draft.name=a[0];draft.custom=true;draft.cname=a[1];draft.step=3;draftView();document.querySelector('[data-act=create]').click()}", [name, club]); await adv(pg, 1200)
        for _ in range(30):
            if await ev("()=>{const e=CUT;if(e&&e.on){e.choice?cutPick(0):cutSkip()}return !(e&&e.on)&&!MO.busy&&!!document.querySelector('#screen.on .hub')}"): break
            await adv(pg, 300)
        await _wait(pg, "()=>!!window.PAPER", 200)
        for i in range(6):
            await ev("()=>{const f=nextFixture(store.profile);tossView(f.fmt,f.id);document.querySelector('#screen [data-act=\"m:fixsim\"]').click()}")
            for _ in range(400):
                if await ev("()=>!!(game&&game.simDone&&document.querySelector('#screen.on [data-act=hub]'))"): break
                await adv(pg, 500)
            await ev("()=>{game=null;bowlState=null;hubTab='home';hubView(!0)}"); await adv(pg, 300)
            if not await ev("store.profile.np.is.length"):
                await ev(CLICK, "#screen [data-act=fix]"); await adv(pg, 500); await ev(CLICK, "#screen .cwpop .cwo"); await adv(pg, 700)
            if await ev("store.profile.np.is.length"): break
        await ev("()=>{hubTab='home';hubView(!0)}"); await adv(pg, 300); await ev(CLICK, "#screen .npcard"); await adv(pg, 800)
        R = Rec(pg, clip); await _run(R, pg, secs); R.done(); print(errs); await b.close()


async def title(clip, secs=6):
    """The Home screen's match with the menus hidden: a clean plate for a title."""
    async with async_playwright() as p:
        b, pg, errs = await _open(p)
        await pg.evaluate("()=>{const s=document.createElement('style');s.textContent='#screen,#nf,#nt,.ntup>*:not(canvas):not(#app):not(#wrap):not(#game){visibility:hidden!important}canvas{visibility:visible!important}';document.head.append(s)}")
        await adv(pg, 1500); R = Rec(pg, clip); await _run(R, pg, secs); R.done(); await b.close()


async def stadium(clip, stad, kit=None, bat="AUS", bowl="ENG", lead=0.13, swing="loft", hold=40, tod="day"):
    """Your batter in a stadium: one ball, whatever it does (for a glimpse; use scene.py when the result matters)."""
    from . import scene as S
    spec = S.parse_spec({"id": clip, "fmt": "T20", "bat": bat, "bowl": bowl, "score": "88/2", "overs": "9.3", "noAch": 1, "tod": tod,
                         "you": {"pos": 3, "runs": 41, "balls": 27}, "partner": {"runs": 30, "balls": 24}, "bowler": "pace",
                         "kit": dict(kit or {}, stad=stad), "play": [{"swing": swing, "lead": lead, "want": "any", "hold": hold}]})
    async with async_playwright() as p:
        pg = await S.Page(p, fast=False).open(3)
        out = await pg.run(spec, 3, {}, spec["play"], 0, [clip]); print(clip, S.summary(out[-1][0])); await pg.close()
