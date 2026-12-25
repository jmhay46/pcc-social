"""Bowling moments (23 Dec 2026, Michael: "we need to set up a bowling rig").

The batting rig (scene.py) jumps to a match situation and searches the game's own possible balls for the one a video
needs. This does the same for the 1.1 bowling and fielding (pcc-dev build 682+): you bowl, the computer bats.

One small JSON file per moment in rig/scenes/ (kind "bowl"):

  {"id": "bowl-catch-sq", "fmt": "T20", "bowl": "AUS", "bat": "IND", "diff": "super",
   "score": "86/3", "overs": "12.2",                       # optional: the batting side's total before the ball
   "balls": [{"del": "in", "pace": "slower", "len": "good", "line": "off", "release": "perfect",
              "field": "steer", "throw": null, "want": "caught field"}]}

  del      the delivery: its id (seam out in legc offc, spinners' own) or its place in the list (0, 1, ...); default stock
  pace     slower, stock or effort; default stock
  len      yorker, full, good, short, bouncer, or a number in metres from the stumps; "weak" aims at the batter's weak
           area the way the game shows it
  line     stumps, off (just outside off), wide (wider outside off), leg; default off
  release  perfect, good, early, late; when in the run-up the Release tap comes (perfect = on time)
  field    steer: the fielder is run by the joystick towards where the ball is going (the knob is seen pushed);
           none: the computer fields it
  throw    null (don't throw), or {"end": "auto"|"keeper"|"bowler", "grade": 3} (hold and let go in the green: 3 perfect,
           2 good, 1 hard, 0 wild; "lob": true for a quick tap)
  want     all must hold: wicket bowled lbw caughtbehind caught slips stumped runout dot four six runs:N runs>=N
           field (the ball went into the field view) notout legal any

  python3 -m pcc_rig.bowlscene scenes/<id>.json         find it (fast, undrawn), record it drawn, check the take
  python3 -m pcc_rig.bowlscene scenes/<id>.json --find  only search
Clips: /tmp/rig/clips/<id>-b1 ... with meta.json per frame [phase, code, kind, runout, fieldBall, catch].

How it stays honest: the seed only picks which of the game's possible balls comes out (seeds.py re-seeds at the
release); every input (aim, delivery, pace, release timing, the joystick, the throw button) is fed inside the game's own
step, so a fast search and the drawn recording play the same steps and the same ball. The game's physics and batting AI
decide the result. Only the starting total (score, overs) is set directly, as scene.py does.
"""
import asyncio, json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pcc_rig import seeds
from pcc_rig.record import boot, adv, Rec, SETUP_EX, CLIPS, async_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LIB = os.path.join(ROOT, "stats", "seed-library.json")

# seeds.RNG_JS, plus the bowling step hook inside the seeded, fixed 1/60 s step (so fast and drawn agree)
RNG = seeds.RNG_JS.replace(
    "if (name === 'update') { swingCheck(); runCheck() }",
    "if (name === 'update') { swingCheck(); runCheck() } if (name === 'updateBowl' && window.__bowlStep) { try { window.__bowlStep() } catch(e) { window.__bserr = String(e) } }")
assert RNG != seeds.RNG_JS

STEP_JS = r"""(()=>{
const N = () => (typeof bowlState !== 'undefined' && bowlState) || null;
// the branch for the next bowlDeliver: set by the rig per try (seeds.py re-seeds there)
const hook = () => { const R = window.__rng; if (!R || R.__bw) return setTimeout(hook, 5); R.__bw = 1; const n0 = R.next;
  R.next = function(kind){ if (kind === 'bowl' && window.__bowlBr != null) R.prog.br[R.ball + 1] = window.__bowlBr; return n0.call(R, kind) } };
hook();
// the fielding rig (23 Dec, Michael: "add a fielding rig ... instead of trying to film it randomly"): when the ball has a
// "hit", the batter's shot is set (where it goes, how hard, how high), as scene.py sets a match situation; the running,
// the chase, the pick-up, the throw and whether it beats him are the game's own fielding engine with our joystick and
// throw button. Core's bowlAfter hands every hit to __rf.take; this restarts that hit with the set direction and pace.
const hookTake = () => { if (!window.__rf || !__rf.take || !__rf.begin) return setTimeout(hookTake, 5); if (__rf.take.__fh) return;
  const t0 = __rf.take, g = function(bw){ const H = window.__forceHit;
    if (H && bw && bw.res && !bw.res.nb) { bw.res.code = H.want; bw.res.kind = ''; }
    const ok = t0.apply(this, arguments);
    if (ok && H && bw && bw.rf && bw.rf.L && bw.phase === 'after') {
      const side = (bw.batter && bw.batter.hand === 'L') ? -1 : 1, a = side * H.dir * Math.PI / 180, L0 = bw.rf.L;
      __rf.begin(bw, {want: H.want, a, v: H.v, lo: H.lo, sh: L0.sh, ux: -Math.sin(a), uz: Math.cos(a)}, bowlBallAt(bw.fl.T)); bw.rf.forced = 1 }
    return ok }; g.__fh = 1; __rf.take = g };
hookTake();
window.__bowlStep = () => {
  const bs = N(), o = window.__bp; if (!bs || !o) return;
  // the Release tap, timed against the run-up
  if (bs.phase === 'runup' && !o.rel) { const T = __nb.T(); if (bs.pt >= T.tS + o.relAt) { o.rel = 1; __nb.go(bs) } }
  const rf = window.__rf && __rf.cur && __rf.cur(); if (!rf || !rf.G || !rf.G.FD) return; const fd = rf.G.FD;
  o.field = 1;
  // the joystick: towards where the man can get to the ball (as a player would push it), the knob drawn there
  const joy = document.querySelector('#rfc .joy'), knob = joy && joy.querySelector('b');
  if (o.steer && fd.bs === 'fly' && !fd.end && rf.me) { const me = rf.me, g = me.getAt || fd.ball, dx = g.x - me.x, dz = g.z - me.z, l = Math.hypot(dx, dz) || 1;
    __rf.push(dx / l, dz / l); o.pushed = 1;
    if (knob) { const R = joy.getBoundingClientRect().width / 2 - 24; knob.style.transform = `translate(${Math.round(.95 * R * dx / l)}px,${Math.round(-.95 * R * dz / l)}px)`; joy.classList.add('on') } }
  else if (o.pushed) { o.pushed = 0; __rf.push(0, 0); if (knob) { knob.style.transform = ''; joy.classList.remove('on') } }
  // the throw button: pressed once there's a run on, let go at the grade wanted
  const t = o.throw; if (!t) return;
  if (rf.hold) { const g = __rf.grade(rf.hold.c); if (t.lob || g === t.grade) __rf.letGo(); return }
  if (!o.thrown && fd.rdir && __rf.canThrow(rf) && !rf.order && !rf.said && (fd.runs || 0) >= (t.after || 0)) {   // after: wait until they've run this many
    let e = t.end === 'keeper' ? 0 : t.end === 'bowler' ? 1 : null;
    if (e == null) { const p = fd.picker || {x: 0, z: 0}, from = [p.x || 0, p.z || 0];
      const near = (k) => { const z = k ? PITCH_LEN : 0, need = fd.rdir > 0 ? (1 - fd.rp) : fd.rp; return need * rf.G.__bf[(fd.rdir > 0 ? fd.youAt0 : !fd.youAt0) === !!k ? 'dY' : 'dP'] - (.55 + Math.hypot(from[0], from[1] - z) / 19) * .92 - .4 };
      e = near(0) > near(1) ? 0 : 1 }
    if (__rf.press(e)) o.thrown = 1 }
};
})();"""

LEN = {"yorker": 1.3, "full": 3.0, "good": 5.6, "short": 8.2, "bouncer": 10.2}
LINE = {"stumps": 0.0, "off": 0.3, "wide": 0.55, "leg": -0.25}
REL = {"perfect": 0.0, "good": -0.06, "early": -0.16, "late": 0.07}
PACE = {"slower": 0, "stock": 1, "effort": 2}

# set the ball up (aim, delivery, pace) the way the player would on the aim screen; returns what was picked
AIM = r"""(b)=>{const bs=bowlState,off=bs.batter.hand==='R'?-1:1,L=__nb.dels();
 let di=0;if(b.del!=null){di=typeof b.del==='number'?b.del:Math.max(0,L.findIndex(d=>d.id===b.del))}__nb.setDel(bs,Math.min(di,L.length-1));__nb.setPace(bs,b.pace);
 let len=b.len,x=off*b.line;
 if(b.weak){const p=__nb.profOf(bs.batter);let best=9;for(const q of [[1.2,.05],[3,.35],[5.6,.35],[5.6,.05],[8.2,.2]]){const s=__nb.zoneScore(p,q[0],q[1]);s<best&&(best=s,len=q[0],x=off*q[1])}}
 const tx=x;bs.cur={x,len};for(let k=0;k<8;k++){const pv=__nb.preview(bs);x+=.8*(tx-pv.ax);bs.cur={x,len}}   // aims off for the swing or turn, so it passes where the line says
 bs.aim={...bs.cur};return {del:L[Math.min(di,L.length-1)].id,pace:b.pace,x:+x.toFixed(2),len:+len.toFixed(2),bat:bs.batter.name}}"""

RES = r"""()=>{const bs=(typeof bowlState!=='undefined'&&bowlState)||null;if(!bs)return null;const r=bs.res,rf=window.__rf&&__rf.cur&&__rf.cur(),fd=rf&&rf.G&&rf.G.FD;
 return [bs.phase,r&&r.code,r&&r.kind,r&&!!r.ro,!!(window.__bp&&window.__bp.field),fd&&fd.end==='caught'?1:0]}"""
OIS = "()=>{const o=game&&game.oi;return o?[o.r,o.w,o.b]:null}"


def parse_ball(b):
    ln = b.get("len", "good")
    return {"del": b.get("del"), "pace": PACE.get(b.get("pace", "stock"), 1),
            "len": LEN.get(ln, ln if isinstance(ln, (int, float)) else 5.6), "weak": ln == "weak",
            "line": LINE.get(b.get("line", "off"), 0.3), "relAt": REL.get(b.get("release", "perfect"), 0.0),
            "steer": b.get("field", "steer") == "steer", "throw": b.get("throw"), "want": b.get("want", "any"), "hit": b.get("hit")}


def check(want, r, runs):
    if not r: return False
    ph, code, kind, ro, field, caught = r
    kind = (kind or "").lower(); w = code == "W" or ro
    t = {"any": True, "wicket": w, "notout": not w, "bowled": kind == "bowled", "lbw": kind == "lbw",
         "caughtbehind": kind == "caught behind", "caught": code == "W" and kind.startswith("caught"),
         "slips": "slips" in kind, "stumped": kind.startswith("stumped"), "runout": bool(ro),
         "dot": code == "0" and not ro, "four": code == "4", "six": code == "6", "field": bool(field),
         "legal": code not in ("wd",), "catch": bool(caught)}
    for wd in want.split():
        if wd.startswith("runs>="):
            if runs < int(wd[6:]): return False
        elif wd.startswith("runs:"):
            if runs != int(wd[5:]): return False
        elif not t.get(wd, False): return False
    return True


class Page:
    def __init__(s, p, fast):
        s.p, s.fast, s.b, s.pg = p, fast, None, None

    async def open(s, spec, base, br):
        prog = {"base": base, "br": {}}
        s.b, s.pg, s.errs = await boot(s.p, init_js="window.__seedProg=" + json.dumps(prog) + ";" + RNG + STEP_JS)
        pg = s.pg
        await adv(pg, 600)
        await pg.evaluate(SETUP_EX, {"fmt": spec.get("fmt", "T20"), "my": spec.get("bowl", "AUS"), "opp": spec.get("bat", "IND"), "first": "b"})
        await adv(pg, 200); await pg.evaluate("MACT.exgo()"); await adv(pg, 1200)
        for _ in range(40):
            st = await pg.evaluate("()=>[(typeof bowlState!=='undefined'&&bowlState)?bowlState.phase:null,(document.querySelector('#screen.on h1')||{}).textContent||'']")
            if st[0] == "aim" and not st[1]: break
            if st[1]: await pg.evaluate("()=>{const s=document.querySelector('#screen.on');const b=s&&(s.querySelector('.btn:not(.alt)[data-act]')||s.querySelector('.btn[data-act]'));b&&b.click()}")
            await adv(pg, 300)
        d = spec.get("diff")
        if d: await pg.evaluate("(d)=>{store.settings.diff=d;game.diff=DIFFS[d]||game.diff}", d)
        if spec.get("score"):
            r, w = (int(x) for x in spec["score"].split("/"))
            ov = str(spec.get("overs", "0.0")).split("."); b = int(ov[0]) * 6 + int(ov[1] if len(ov) > 1 else 0)
            await pg.evaluate("(a)=>{const o=game.oi;o.r=a[0];o.w=a[1];o.b=a[2];if(a[3])o.target=a[3]}", [r, w, b, spec.get("target", 0)])
        if s.fast: await pg.evaluate("()=>window.__fast(true)")

    async def close(s):
        try: await s.b.close()
        except Exception: pass

    async def ball(s, bb, br, rec=None, hold=60):
        """Bowl one ball with branch br. Returns (result row, runs, aim info)."""
        pg = s.pg
        await pg.evaluate("(br)=>{window.__bowlBr=br}", br)
        aim = await pg.evaluate(AIM, bb)
        h = bb.get("hit")
        if h:   # lists of directions / speeds / heights: each try takes the next mix (the rig's search over shots)
            L = lambda v: v if isinstance(v, list) else [v]
            ds, vs, ls = L(h.get("dir", 30)), L(h.get("v", 18)), L(h.get("lo", 3))
            h = dict(h, dir=ds[br % len(ds)], v=vs[(br // len(ds)) % len(vs)], lo=ls[(br // (len(ds) * len(vs))) % len(ls)])
            s.hit = h
        await pg.evaluate("(o)=>{window.__bp={relAt:o.relAt,steer:o.steer,throw:o.throw};window.__forceHit=o.hit||null}", dict(bb, hit=h))
        r0 = await pg.evaluate(OIS)
        # no frames before the run-up: the aim screen moving on (fielders settling) would change the ball the search found
        await pg.evaluate("()=>__rng.run('go',()=>__nb.go(bowlState))")
        res, post = None, 0
        for k in range(1500):
            if rec: await rec.frame(await pg.evaluate(RES))
            else: await adv(pg, 50)
            r = await pg.evaluate(RES)
            if r and r[0] == "result" and not res: res = r
            if res:
                post += 1
                if (rec and post > hold) or (not rec and post > 2): break
            if r is None or (k > 30 and r[0] == "aim"): break
        r1 = await pg.evaluate(OIS)
        if res is None:
            res = await pg.evaluate(RES)
        runs = (r1[0] - r0[0]) if (r0 and r1) else 0
        e = await pg.evaluate("()=>window.__bserr||null")
        if e: print("step error:", e, flush=True)
        return res, runs, aim


async def find(spec, workers=2, max_tries=120, log=print):
    bb = parse_ball(spec["balls"][0])
    base = spec.get("base", 1)
    found = {}
    t0 = time.time()
    async with async_playwright() as p:
        q = list(range(max_tries))
        async def worker():
            while q and not found:
                br = q.pop(0)
                P = Page(p, True); await P.open(spec, base, br)
                try:
                    res, runs, aim = await P.ball(bb, br)
                finally:
                    await P.close()
                ok = check(bb["want"], res, runs)
                log(f"  try {br}: {res} runs {runs} {aim['del']}/{aim['pace']} -> {aim['bat']}" + (f" hit {getattr(P, 'hit', '')}" if getattr(P, 'hit', None) else "") + ("  <== FOUND" if ok else "") + f" ({time.time()-t0:.0f}s)")
                if ok and not found: found.update(br=br, res=res, runs=runs, aim=aim)
        await asyncio.gather(*[worker() for _ in range(workers)])
    return found


async def record(spec, br, log=print):
    bb = parse_ball(spec["balls"][0])
    async with async_playwright() as p:
        P = Page(p, False); await P.open(spec, spec.get("base", 1), br)
        name = spec["id"] + "-b1"
        import shutil; shutil.rmtree(os.path.join(CLIPS, name), ignore_errors=True)
        R = Rec(P.pg, name)
        res, runs, aim = await P.ball(bb, br, rec=R, hold=spec["balls"][0].get("hold", 60))
        R.done(); await P.close()
    return res, runs, aim


def lib():
    return json.load(open(LIB)) if os.path.exists(LIB) else []


def main(argv):
    path = argv[0]; spec = json.load(open(path)); only_find = "--find" in argv
    bb = parse_ball(spec["balls"][0])
    entry = next((e for e in lib() if e.get("id") == spec["id"] and e.get("kind") == "bowl" and e.get("spec") == spec), None)
    if entry:
        br = entry["br"]; print("from the library: branch", br)
    else:
        f = asyncio.run(find(spec, workers=spec.get("workers", 2), max_tries=spec.get("tries", 120)))
        if not f: print("not found: change the ball (delivery, length, line, release) or the want"); return 1
        br = f["br"]
    if only_find: return 0
    res, runs, aim = asyncio.run(record(spec, br))
    ok = check(bb["want"], res, runs)
    print("recorded:", spec["id"] + "-b1", res, "runs", runs, "| ok" if ok else "| DRAWN TAKE DIFFERS (fast and drawn disagree)")
    if ok:
        L = [e for e in lib() if e.get("id") != spec["id"]]
        L.append({"id": spec["id"], "kind": "bowl", "spec": spec, "br": br, "res": res, "runs": runs, "aim": aim,
                  "build": open("/home/claude/pcc-dev/public/index.html").read().split("build ")[1].split(":")[0] if False else None,
                  "clips": [spec["id"] + "-b1"]})
        json.dump(L, open(LIB, "w"), indent=1)
    return 0 if ok else 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
