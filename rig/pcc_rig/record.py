"""Record real gameplay from the dev build, frame by frame, with the game's own clock.

The page is served from a local copy of pcc-dev's public/ (no network). Time is frozen and stepped
33/34 ms per frame, so every frame is exact 30 fps whatever the machine speed. Nothing about how the
game plays is changed: the only automation is WHEN a swing or tap happens (HOOK, TAP).
"""
import asyncio, datetime, json, os
from playwright.async_api import async_playwright

PUB = os.environ.get("PCC_PUBLIC", "/home/claude/pcc-dev/public/")
CLIPS = os.environ.get("PCC_CLIPS", "/tmp/rig/clips/")

PHONE = dict(viewport={"width": 432, "height": 768}, device_scale_factor=2.5, has_touch=True, is_mobile=True,
             user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
                        "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")  # 1080x1920 frames
LAPTOP = dict(viewport={"width": 1280, "height": 720})


async def boot(p, desktop=False, init_js=""):
    """Open the game. Returns (browser, page, errors). init_js runs before the game loads
    (use it to seed localStorage, e.g. a career save)."""
    b = await p.chromium.launch()
    pg = await b.new_page(**(LAPTOP if desktop else PHONE))
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)[:200]))

    async def route(r):
        u = r.request.url
        if u.startswith("http://pcc.local/"):
            n = u.split("pcc.local/")[1].split("?")[0] or "index.html"
            f = os.path.join(PUB, n)
            if os.path.isfile(f):
                await r.fulfill(path=f)
            else:
                await r.fulfill(status=404, body="")
        else:
            await r.abort()  # no analytics, no Supabase, no fonts from the web

    await pg.route("**/*", route)
    await pg.add_init_script("try{localStorage.setItem('pcc.consent','no')}catch(e){}" + init_js)
    await pg.clock.install(time=datetime.datetime(2026, 12, 6, 10, 0))
    await pg.goto("http://pcc.local/")
    await pg.wait_for_timeout(3000)
    await pg.clock.pause_at(datetime.datetime(2026, 12, 6, 10, 1))
    return b, pg, errs


async def adv(pg, ms):
    """Run the game clock forward without recording."""
    while ms > 0:
        await pg.clock.run_for(min(ms, 50))
        ms -= 50


class Rec:
    """Writes clips/<name>/f0000.jpg ... plus meta.json (one entry per frame, whatever you pass)."""

    def __init__(s, pg, name):
        s.pg, s.d, s.n, s.meta = pg, os.path.join(CLIPS, name) + "/", 0, []
        os.makedirs(s.d, exist_ok=True)

    async def frame(s, info=None):
        await s.pg.clock.run_for(34 if s.n % 3 == 2 else 33)
        await s.pg.screenshot(path=f"{s.d}f{s.n:04d}.jpg", type="jpeg", quality=92)
        s.meta.append(info)
        s.n += 1

    async def run(s, secs, info=None):
        for _ in range(int(secs * 30)):
            await s.frame(info)

    def done(s):
        json.dump(s.meta, open(s.d + "meta.json", "w"))
        print(s.d, s.n, "frames", flush=True)


# Auto-timed swing: swings `kind` (loft, drive, ...) when the ball is `lead` seconds from the bat.
# Lead about 0.17 s is on time; smaller is late, larger is early. Direction then comes from the
# game's own timing physics, so shots go where the bat really sends them.
HOOK = """(lead)=>{window.__lead=lead;window.__kind=window.__kind||'loft';if(window.__hk)return;window.__hk=setInterval(()=>{try{const g=game,b=g&&g.ball;
 if(!b||g.phase!=='ball'||b.hit||b.passed||bat.sw||window.__noSwing)return;const sd=(b.sd!=null?b.sd:b.z-1.2),eta=sd/Math.abs(b.vz||1);
 if(eta<=window.__lead){triggerSwing(window.__kind);window.__swungAt=eta}}catch(e){window.__herr=String(e)}},3)}"""
# Phone "tap to face" card: a tap on the canvas.
TAP = "()=>{const c=document.querySelector('canvas');c&&c.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))}"
# Exhibition setup: {fmt:'T5'|'T20'|'ODI', my:'ENG', opp:'AUS', first:'a'|'b'}; then MACT.exgo()
SETUP_EX = """(a)=>{if(!window.__wmw){window.__wmw=1;const _w=watchMatch;watchMatch=function(A,B,f,o,d){o=Object.assign({},o||{},{firstBat:a.first||"a"});return _w.call(this,A,B,f,o,d)}};MACT.ex();MACT.exset('fmt|'+a.fmt);MACT.exset('ctl|team');MACT.exnext();MACT.exmy(a.my);MACT.exnext();MACT.exopp(a.opp);MACT.exnext()}"""
# Rename an exhibition player through the Editor (team code, slot index, new name). Use spoofed names.
RENAME = """(a)=>{MACT.edhub();MACT.exed();MACT.exedk(a.team);MACT.exepick(String(a.slot));document.getElementById('exe_n').value=a.name;MACT.exepsave()}"""
STATE = "()=>{const g=game;return [g.phase,g.msg&&g.msg.text,g.msg&&g.msg.sub,g.runs,g.wkts,g.balls]}"


async def clickmain(pg):
    return await pg.evaluate("()=>{const s=document.querySelector('#screen.on');const b=s&&(s.querySelector('.btn:not(.alt)[data-act]')||s.querySelector('.btn[data-act]'));if(b){const t=b.textContent;b.click();return t}return null}")


async def to_guard(pg, limit=600):
    """Click through any between-ball screens until the batter is at the crease."""
    for _ in range(limit):
        st = await pg.evaluate("()=>[game&&game.phase,(document.querySelector('#screen.on h1')||{}).textContent||'']")
        if st[0] in ("guard", "wait") and not st[1]:
            return True
        if st[1]:
            await clickmain(pg)
        await adv(pg, 100)
    return False


async def record_ball(pg, name, max_frames=420, after_result=75):
    """Record one delivery from guard to just after the result message. meta = STATE per frame."""
    await adv(pg, 300)
    R = Rec(pg, name)
    await pg.evaluate("()=>{if(game.phase==='guard'){recal();startDelivery()}}")
    tapped, msg, post = False, None, 0
    for i in range(max_frames):
        s = await pg.evaluate(STATE)
        if s[0] == "wait" and i % 10 == 9:  # 22 Dec: keep tapping, the bowler card opens late since build 660
            await pg.evaluate(TAP)
            tapped = True
        await R.frame(s)
        if s[1] and not msg:
            msg = s
        if msg:
            post += 1
        if (msg and post > after_result) or (s[0] == "guard" and i > 60):
            break
    R.done()
    return msg


async def boot_batting(p, fmt, my, opp, tries=12):
    """Boot and start an exhibition match where we bat first. Limited-overs matches use SETUP_EX's
    first-bat option; Tests decide it with the game's own random toss, so this reloads until the game
    says "You bat first" (usually 1 to 6 tries). Returns (browser, page, errors)."""
    for t in range(tries):
        b, pg, errs = await boot(p)
        await adv(pg, 800)
        await pg.evaluate(SETUP_EX, {"fmt": fmt, "my": my, "opp": opp})
        await adv(pg, 200)
        await pg.evaluate("MACT.exgo()")
        await adv(pg, 1500)
        h = await pg.evaluate("()=>(document.querySelector('#screen.on h1')||{}).textContent||''")
        if "bowl" not in h.lower():
            print("batting first after", t + 1, "boot(s)", flush=True)
            return b, pg, errs
        await b.close()
    raise RuntimeError("toss never gave us the bat")
