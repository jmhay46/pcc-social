# 23 Dec (Michael: "a video saying 1.1 is now live and show off the bowling and fielding"). Records real 1.1 bowling
# from pcc-dev 38be30d (= live build 704) ball by ball. Only input timing and choices are automated: the aim spot,
# the delivery, the release tap (on time), the fielder's joystick (towards the ball) and the throw button (held, let go in
# the green, at the end the batters are running to). Every result is the game's own.
#   python3 bowl.py <tag> <balls> <plan: yorker|length|mix> [fmt]
import asyncio, sys, json, os, random, shutil
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig.record import *
TAG, NB, PLAN = sys.argv[1], int(sys.argv[2]), sys.argv[3]
FMT = sys.argv[4] if len(sys.argv) > 4 else "T20"
STEER = r"""()=>{window.__rfSt=(rf,me)=>{const b=rf.G.FD.ball,g=me.getAt||b,dx=g.x-me.x,dz=g.z-me.z,l=Math.hypot(dx,dz)||1;rf.used=true;rf.st={x:dx/l,z:dz/l}}}"""
TICK = r"""()=>{const bs=typeof bowlState!=="undefined"&&bowlState;if(!bs)return null;const rf=window.__rf&&__rf.cur&&__rf.cur();let thr=null;
 if(rf&&rf.G&&rf.G.FD){const fd=rf.G.FD;
  if(rf.hold){if(__rf.grade(rf.hold.c)===3){__rf.letGo();thr='let'}}
  else if(!window.__nothrow&&!rf.order&&!rf.said&&fd.rdir&&__rf.canThrow(rf)&&!window.__thrown){
   const from=[(fd.picker||{}).x||0,(fd.picker||{}).z||0];
   const near=(e)=>{const z=e?PITCH_LEN:0;const need=fd.rdir>0?(1-fd.rp):fd.rp;return need*rf.G.__bf[(fd.rdir>0?fd.youAt0:!fd.youAt0)===!!e?'dY':'dP']-(.55+Math.hypot(from[0],from[1]-z)/19)*.92-.4};
   const e=near(0)>near(1)?0:1;if(__rf.press(e)){window.__thrown=1;thr='press'+e}}}
 const r=bs.res;return [bs.phase,r&&r.code,r&&r.kind,r&&!!r.ro,thr,rf&&rf.G&&rf.G.FD?rf.G.FD.bs:null]}"""

JOYQ = r"""()=>{const rf=window.__rf&&__rf.cur&&__rf.cur();if(!rf||!rf.G||!rf.G.FD)return null;const fd=rf.G.FD,me=rf.me;
 const j=document.querySelector('#rfc .joy');if(!j||!j.offsetParent||fd.bs!=='fly'||!me||fd.end)return {off:1};
 const r=j.getBoundingClientRect(),R=r.width/2-24,g=me.getAt||fd.ball,dx=g.x-me.x,dz=g.z-me.z,l=Math.hypot(dx,dz)||1;
 return {cx:r.left+r.width/2,cy:r.top+r.height/2,R,ux:dx/l,uz:dz/l,d:l}}"""
async def steer(pg, st):
    q = await pg.evaluate(JOYQ)
    if not q or q.get('off'):
        if st['down']: await pg.mouse.up(); st['down'] = False
        return
    x, y = q['cx'] + 0.95 * q['R'] * q['ux'], q['cy'] - 0.95 * q['R'] * q['uz']
    if not st['down']:
        await pg.mouse.move(q['cx'], q['cy']); await pg.mouse.down(); st['down'] = True
    await pg.mouse.move(x, y)
async def main():
    async with async_playwright() as p:
        b, pg, errs = await boot(p)
        await adv(pg, 800)
        await pg.evaluate(SETUP_EX, {"fmt": FMT, "my": "AUS", "opp": "IND", "first": "b"})
        await adv(pg, 200); await pg.evaluate("MACT.exgo()"); await adv(pg, 1500)
        JOY = os.environ.get("JOY")
        if not JOY: await pg.evaluate(STEER)
        else: await pg.evaluate("()=>{window.__nothrow=1}")
        D = os.environ.get("DIFF")
        if D: print("diff", await pg.evaluate("(d)=>{store.settings.diff=d;game.diff=DIFFS[d]||game.diff;return Object.keys(DIFFS)}", D))
        log = []
        for n in range(NB):
            for i in range(60):
                st = await pg.evaluate("()=>[typeof bowlState!=='undefined'&&bowlState?bowlState.phase:null,(document.querySelector('#screen.on h1')||{}).textContent||'']")
                if st[0] == 'aim' and not st[1]: break
                if st[1]: await clickmain(pg)
                await adv(pg, 300)
            plan = PLAN if PLAN != 'mix' else random.choice(['yorker', 'length'])
            await pg.evaluate("(pl)=>{const bs=bowlState,off=bs.batter.hand==='R'?-1:1,L=__nb.dels();window.__thrown=0;"
                              "if(pl==='yorker'){__nb.setDel(bs,Math.random()<.5?0:2);bs.cur={x:off*.04*Math.random(),len:1.2+.4*Math.random()}}"
                              "else{__nb.setDel(bs,Math.floor(Math.random()*Math.min(3,L.length)));bs.cur={x:off*(.1+.3*Math.random()),len:4.5+2.5*Math.random()}}"
                              "if(pl==='plan'){const p=__nb.profOf(bs.batter);let best=-9,len=5.6,x=off*.32;for(const q of [[1.2,.05],[3,.35],[5.6,.35],[5.6,.05],[8.2,.2]]){const s=-__nb.zoneScore(p,q[0],q[1])+.35*Math.random()+(q[0]>3.8&&q[0]<7.4?.15:0);s>best&&(best=s,len=q[0],x=off*q[1])}"
                              "window.__nn=(window.__nn||0)+1;const v=__nn%3===0;__nb.setPace(bs,v?0:1);__nb.setDel(bs,v?Math.min(2,L.length-1):__nn%2);bs.cur={x,len};const pv=__nb.preview(bs);x+=.8*(x-pv.ax);bs.cur={x,len}}"
                              "if(pl==='stumps'){__nb.setPace(bs,Math.random()<.3?0:1);__nb.setDel(bs,Math.random()<.6?0:Math.min(3,L.length-1));let len=Math.random()<.6?1.4+.6*Math.random():2.6+1.6*Math.random(),x=0;bs.cur={x,len};for(let k=0;k<6;k++){const pv=__nb.preview(bs);x-=.8*pv.ax;bs.cur={x,len}}}"
                              "bs.aim={...bs.cur}}", plan)
            name = f"{TAG}-{n:02d}"
            R = Rec(pg, name)
            for k in range(20): await R.frame(await pg.evaluate(TICK))
            await pg.evaluate("()=>__nb.go(bowlState)")
            released = False; res = None; jst = {'down': False}
            for k in range(700):
                if not released and await pg.evaluate("()=>bowlState.phase==='runup'&&bowlState.pt>=__nb.T().tS-0.02"):
                    await pg.evaluate("()=>__nb.go(bowlState)"); released = True
                if JOY: await steer(pg, jst)
                s = await pg.evaluate(TICK)
                await R.frame(s)
                if s and s[1] is not None: res = s
                if s is None or (k > 60 and s[0] == 'aim') or (k > 60 and await pg.evaluate("()=>!!(document.querySelector('#screen.on h1')||{}).textContent")):
                    for j in range(25): await R.frame(await pg.evaluate(TICK))
                    break
            if jst['down']: await pg.mouse.up()
            R.done()
            info = await pg.evaluate("()=>{const o=game.oi||{};return [o.r,o.w,o.b]}")
            thr = any(m and m[4] for m in R.meta)
            log.append([name, res, info, thr]); print(name, res, info, 'threw' if thr else '', flush=True)
            keep = res and (res[1] == 'W' or res[3] or thr or res[1] in ('4', '6'))
            if not keep: shutil.rmtree(R.d, ignore_errors=True)
        json.dump(log, open(f"/tmp/rig/{TAG}.json", "w"))
        print(errs[:3])
        await b.close()
asyncio.run(main())
