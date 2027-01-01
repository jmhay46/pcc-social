# 22 Dec: backyard (Travis Head innings) and gully (you hit it, you get it), in the two stories' own grounds.
# The game's own physics decide every ball; the seed only picks which ball is bowled, the rig times the swing.
# usage: rec.py yard|lane look | find | rec
import sys, json, asyncio, os; sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import scene as SC
from pcc_rig.record import async_playwright, adv
from pcc_rig import record as R0
async def rb(pg, name, max_frames=420, after_result=75):
    # as record.record_ball, but taps the bowler card until the ball starts (the stories' card opens late)
    await adv(pg, 300); R = R0.Rec(pg, name); msg = None; post = 0
    await pg.evaluate("()=>{if(game.phase==='guard'){recal();startDelivery()}}")
    for i in range(max_frames):
        s = await pg.evaluate(R0.STATE)
        if s[0] == "wait" and i % 10 == 9: await pg.evaluate(R0.TAP)
        await R.frame(s)
        if s[1] and not msg: msg = s
        post += bool(msg)
        if msg and post > after_result: break
    R.done(); return msg
SC.record_ball = rb
HERE = os.path.dirname(os.path.abspath(__file__))
SETUP = r"""(()=>{
const up=()=>{if(player&&player.attrs)Object.assign(player.attrs,{timing:9,power:9});if(game&&game.you&&game.you.attrs)Object.assign(game.you.attrs,{timing:9,power:9});for(const o of [player,game&&game.you]){if(o){o.kit='#c8202e';o.helmet='#c8202e';o.name='S. Claus'}}window.__balls=[]};
const inf=()=>({you:game&&game.you&&game.you.name,hand:game&&game.you&&game.you.hand,phase:game&&game.phase,venue:game&&game.venue&&game.venue.name,bg:game&&game.story&&game.story.bg});
const clr=()=>{for(const k of ['hud','hudm'])store.settings[k]=Object.assign({},store.settings[k]||{},{hit:false,hints:false});try{hide()}catch(_){}try{game=null;bowlState=null}catch(_){}BGS=null;tutStage=null};
// 25 Dec (Michael): hide the story's mission tag in both grounds. Drawing only: storyTick still runs, so results are unchanged.
{const st=document.createElement('style');st.textContent='#slobj{display:none!important}';document.head.appendChild(st);}
window.__hideObj=()=>{try{storyObjHudCore=function(){storyTick();const s=game.story;if(!s||game.paused)return;s.msgT=(s.msgT||0)+(game.lastDt||0.016)}}catch(e){}};
window.__yard=(sc)=>__rng.run('scene',()=>{clr();
 storyState={slot:1,first:'Travis',last:'Heed',club:'Riverside',state:'SA',skipTut:true,opened:true,diff:'super',done:{},tries:{},flags:{},stars:{},meters:{bond:50,spirit:50,fire:50,fame:0,heart:0},look:{skin:SKINPAL[1],hairStyle:'short',hair:'#7a4a2a',eye:'#3a2a1f'}};
 window.__stDiffApply&&__stDiffApply();store.settings.diff='super';stStartLevel(1);if(typeof DIFFS!=='undefined'&&DIFFS.super)game.diff=DIFFS.super;player.hand='L';game.you.hand='L';game.story.goal=50;game.story.msg='';__hideObj();up();return inf()});
window.__lane=(sc)=>__rng.run('scene',()=>{clr();
 storyState=Object.assign({},window.__inS,{skipTut:true,seen:{601:1},tries:{601:1},done:{},mres:null});
 __stStartLevel(601);try{game.sl.b0=game.balls-(game.sl.obj.balls-1);game.sl.r0=game.runs-19}catch(e){};game.story&&(game.story.msg='');up();return inf()});
})();"""
INDIA = ["()=>{try{store.settings.tutDone=true}catch(e){}MACT.stslots()}", 'MACT.stpick("india")', "[1,2,3].forEach(n=>localStorage.removeItem(TB.KEY(n)));MACT.inslots()", "MACT.ingo(1)",
  'document.getElementById("infirst").value="Rohan";document.getElementById("inlast").value="Shah";MACT.innext()', 'MACT.inlook("skin|"+SKINPAL[5]);MACT.innext()', 'MACT.inlook("city|MUM");MACT.innext()']
async def page(p, mode, fast):
    pg = await SC.Page(p, fast=fast).open(1)
    if mode == "lane":
        for s in INDIA:
            await pg.pg.evaluate(s); await adv(pg.pg, 1500 if "stpick" in s else 500); await pg.pg.wait_for_timeout(300)
        await pg.pg.evaluate("()=>{window.__inS=JSON.parse(JSON.stringify(storyState));try{cutSkip()}catch(e){}try{CUT.on=false}catch(e){}}")
        await adv(pg.pg, 400)
    # a normal scene once, so the ball hooks are on; then our set-up replaces it
    await pg.scene(SC.parse_spec({"fmt": "T20", "bat": "AUS", "bowl": "NZ", "score": "0/0", "overs": "0.0", "you": {"pos": 1}}), 1, {})
    await pg.pg.evaluate(SETUP); await pg.pg.evaluate("(m)=>{window.__scene=window['__'+m]}", mode); pg.warm = False
    return pg
WANT = {"yard": [(6, "")], "lane": [(6, "")]}
async def main():
    mode, what = sys.argv[1:3]; lib = f"{HERE}/{mode}.json"
    async with async_playwright() as p:
        if what == "look":
            pg = await page(p, mode, False); print(await pg.scene({}, 1, {}), pg.errs[-3:])
            for i in range(2):
                await SC.to_guard(pg.pg); await pg.pg.evaluate("()=>{recal();startDelivery()}"); await adv(pg.pg, 700)
                await pg.pg.screenshot(path=f"/tmp/{mode}{i}.png"); await adv(pg.pg, 4000)
        elif what == "find":
            pgs = [await page(p, mode, True) for _ in range(2)]; plan, br, res = [], {}, []
            import re; used = set()
            for i, (w, pat) in enumerate(WANT[mode]):
                q = [(n, l) for n in range(80) for l in (0.14, 0.15, 0.17, 0.12)]; hit = []; seen = []
                async def work(pg):
                    while q and not hit:
                        n, l = q.pop(0); b = {"swing": "loft" if w == 6 else "drive", "lead": l, "hold": 60}
                        rr = await pg.run({}, 1, {**br, i: n}, plan + [b], i); r = rr[-1][0] if len(rr) == i + 1 else None
                        sub = await pg.pg.evaluate("()=>{try{return (game.story.pend||game.msg||{}).sub||''}catch(e){return ''}}")
                        if r: seen.append((r["runs"], r["shot"]))
                        if r and sub not in used and re.search(pat, sub) and r["runs"] == w and not r["wkt"] and not r["wide"] and not r["edge"] and not hit: hit.append((n, b, dict(r, sub=sub)))
                await asyncio.gather(*(work(g) for g in pgs))
                if not hit: print("ball", i, "not found", pgs[0].errs[-2:], seen[:60]); return
                n, b, r = hit[0]; br[i] = n; plan.append(b); res.append(r); used.add(r["sub"]); print(i, n, b["lead"], r["runs"], r["sub"], r["shot"], flush=True)
            json.dump({"br": br, "plan": plan, "res": res}, open(lib, "w"), indent=1)
        else:
            L = json.load(open(lib)); pg = await page(p, mode, False)
            out = await pg.run({}, 1, {int(k): v for k, v in L["br"].items()}, L["plan"], len(L["plan"]) - 1, [f"santa-{mode}-{i}" for i in range(len(L["plan"]))])
            print("drawn", [r and (r["runs"], r["shot"]) for r, _ in out], "wanted", [r["runs"] for r in L["res"]])
        for g in ([pg] if what != "find" else pgs): await g.close()
asyncio.run(main())
