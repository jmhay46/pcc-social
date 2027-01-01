"""Scenes: jump straight to any match situation (moments.py covers kit pulls, career kit and story levels). Jump straight to an exact match situation, find the ball you want, record it. (11 Dec 2026)

Michael (11 Dec): making videos took too long; we need to replicate the exact moments we want easily, with the match
set up to jump straight to the moment instead of simming or playing until it happens.

A moment is a small spec (JSON, see rig/scenes/). It says the situation and what each ball should do:

    {"id": "six-to-100", "fmt": "ODI", "bat": "IND", "bowl": "AUS",
     "score": "247/4", "overs": "44.2", "target": 0,
     "you": {"pos": 4, "runs": 99, "balls": 104}, "partner": {"runs": 23, "balls": 30},
     "bowler": "spin",
     "play": [{"swing": "loft", "lead": 0.12, "want": "six reach:100"}]}

How it works (no change to the game):
- `__scene(spec)` builds the match state directly in the recording browser, the way the game's own Jump Right In
  does (startMatch with a line-up, then the score, overs, wickets and the batters' runs and balls set so the
  scorecard adds up). It runs as a seeded step, so the same spec always gives the same match.
- Each ball is then bowled live and played with the rig's timed swing. The seed (seeds.py) only picks which of the
  game's own possible balls is bowled; the game's physics decide the result.
- `find()` tries branches (and the leads listed) for each ball in a fast, undrawn page, reusing the page between
  tries (about 1 to 2 s a try) in two pages at once, until the ball does what `want` says. The result is a
  programme, stored in stats/seed-library.json under the moment's id with the build it was found on.
- `record()` replays the programme drawn, 1080x1920, one clip per ball in /tmp/rig/clips/<id>-b<N>/, and checks
  the results match. A stored moment on the current build is recorded straight away; on a newer build it is
  re-checked fast first and searched again only if the game now does something different.

    python3 -m pcc_rig.scene rig/scenes/six-to-100.json          # find (or reuse) and record
    python3 -m pcc_rig.scene rig/scenes/six-to-100.json --find   # find only
    python3 -m pcc_rig.scene --list                               # moments in the library

`want` words (all must hold): six four boundary dot runs:N runs>=N out notout bowled caught lbw stumped runout edge
sub:<regex> nosub:<regex> (the game's own line under the result, _ for a space, e.g. nosub:No_shot_offered so a bowled batter really swung)
noedge reach:N (your score goes past N on this ball) win (the chase is won on this ball) any
at:deep|long-on (where he was caught)
legal (no wide or no-ball) shot:lofted_on-drive|lofted_straight_drive (the game's name for the shot, spaces as _).
"""
import asyncio, datetime, json, os, re, sys, time

from .record import async_playwright, boot, adv, to_guard, record_ball, STATE, set_view
from . import seeds

ROOT = seeds.ROOT
PUB = os.environ.get("PCC_PUBLIC", "/home/claude/pcc-dev/public/")

# Builds the situation. Mirrors Jump Right In's launch() (layer 056) without its challenge rules, so a moment can
# be a first innings, a chase or a Test day, with the bowler, names, pitch and weather chosen.
SCENE_JS = r"""(()=>{
const RN = (a, b) => a + Math.random() * (b - a);
function clear(){
  try { if (game) game.paused = true } catch(_){}
  try { CELE = null } catch(_){}
  try { modeLeave() } catch(_){}
  try { game = null; bowlState = null } catch(_){}
  try { BGS = null } catch(_){}
  window.__jriOn = 0; window.__balls = [];
}
function team(k, ren, ov){
  const t = engTeam(__exTeam(k));
  // 12 Dec: a club side (e.g. a BBL team) dressed on a nation's players: {name, col}
  if (ov) { if (ov.name) t.name = ov.name; if (ov.col) t.col = ov.col; t.key = 'sc|' + (ov.name || k) }
  for (const s in (ren || {})) { const i = +s - 1; if (t.players[i]) t.players[i] = Object.assign({}, t.players[i], {name: ren[s]}) }
  return t;
}
// what each ball did, from the game's own onBall hook (added once the game has loaded)
function hooks(){ if (window.__mhk) return; window.__mhk = 1;
onBall.before(() => { try { const b = striker(); window.__b0 = {you: !!(b && b.isYou), r0: b ? b.runs : 0, name: b && b.name, ref: b} } catch(_) { window.__b0 = null } });
onBall.after((t) => { const g = game, b0 = window.__b0 || {};
  const how = String((b0.ref && b0.ref.out) || t.kind || '');
  const kind = /run ?out/i.test(how) || t.runout ? 'runout' : /^st/i.test(how) ? 'stumped' : /^lbw/i.test(how) ? 'lbw' : /^(c|caught)/i.test(how) ? 'caught' : /^(b |bowled)/i.test(how) ? 'bowled' : how.toLowerCase();
  (window.__balls = window.__balls || []).push({runs: t.bat || 0, wkt: !!t.wkt, kind: t.wkt ? kind : '', how: t.wkt ? how : '', runout: !!t.runout,
    shot: (g.lastShot && g.lastShot.name) || '', len: (g.dl && g.dl.len) || 0, boundary: !!t.boundary, wide: !!t.wide, noball: !!t.noball, edge: !!(g.contact && g.contact.edge), free: !!g.freeHit,
    you: b0.you, r0: b0.r0, name: b0.name, sim: !!g.lastWasSim, team: [g.runs, g.wkts, g.balls], target: g.target || 0}) });
}
// 27 Dec (Michael: "so we don't need to do thousands of sims, but can create moments we want"): a ball's "shot" sets how it leaves the
// bat, {dir: degrees from straight (plus = off side), up: degrees, v: m/s}. The bat still has to meet it (the ball gets an "aim" by
// itself) and everything after that, the camera, the chase, the rope, the scoreboard, is the game's own.
function setShots(){ if (window.__ssOn) return; window.__ssOn = 1; const s0 = swingLaunch;
  swingLaunch = function(){ const r = s0.apply(this, arguments), H = window.__setHit; if (!H) return r;
    // 28 Dec: H.trap = [name, x, z] moves the square leg (or mid-wicket) man there first, e.g. a leg gully the captain has set
    if (H.trap && game.field && game.field.list) { const L = game.field.list, k = Math.max(L.findIndex(f => /square leg|leg slip|short leg/i.test(f[0])), 0) || L.length - 1; L[k] = [H.trap[0], H.trap[1], H.trap[2]].concat(L[k].slice(3)) }
    const side = (striker() || {}).isYou && player && player.hand === 'L' ? -1 : 1; return [side * H.dir * Math.PI / 180, H.up * Math.PI / 180, H.v] } }
window.__scene = (sc) => __rng.run('scene', () => {
  hooks(); setShots();
  clear();
  modeEnter();
  window.__pwMul = 1;
  store.settings.diff = sc.diff || 'pro';
  if (sc.hud) store.settings.hud = store.settings.hudm = sc.hud;
  if (sc.guide === false) store.settings.guide = false;  // 2 Jan 2027: the dashed hit-box guide off (drawing only)  // the player's own HUD switches, e.g. {hit: false} hides the shot panel so the 50/100/150 banner reads
  const fc = sc.fmt === 'TEST', fmt = fc ? 'FC' : sc.fmt;
  const our = team(sc.bat, sc.batNames, sc.batTeam), opp = team(sc.bowl, sc.bowlNames, sc.bowlTeam);
  const Y = sc.you || {}, P = sc.partner || {};
  const pos = Y.pos || 3;
  const me = our.players[pos - 1];
  let pl; try { pl = mkGuest(me) } catch(_) { pl = mkGuest(null) }
  pl.name = Y.name || me.name;
  pl.role = Y.role || 'bat';
  pl.hand = Y.hand || pl.hand || 'R';
  const sk = Y.skill || 7;
  pl.attrs = Object.assign({}, pl.attrs, {timing: sk, power: sk, defence: sk, running: sk});
  pl.lk = {coins: 0, own: {}, eq: {}, hist: [], opened: 0, ce: {}, cs: {}, ceNew: []};
  if (sc.kit) for (const c in sc.kit) { pl.lk.own[sc.kit[c]] = 1; pl.lk.eq[c] = sc.kit[c] }  // cosmetics, e.g. {trail: 't_comet', decal: 'd_tour1_aus'}
  if (sc.batTeam && sc.batTeam.col) { pl.kit = sc.batTeam.col; pl.helmet = sc.batTeam.col; pl.club = our.name }
  if (sc.country) pl.country = sc.country;  // the ground looks like this country (layer 015)
  // 25 Dec: a special stadium (e.g. 's_snow') shown the way the Locker previews it; achievements pre-earned so no banner covers the shot
  window.__lkTry = sc.stad ? {cat: 'stad', id: sc.stad} : null;
  // 27 Dec: since the look is shared by the whole account (__kitShare), the newest eqT wins: stamp it so sc.kit is the one worn
  pl.lk.eqT = (window.__eqT = (window.__eqT || 9e12) + 1);
  if (sc.noAch) { try { const o = {}; for (const k in __ach.all) o[k] = '2026-12-01'; localStorage.setItem('willow.achv', JSON.stringify(o)) } catch (_) {} }
  store.profile = pl; player = pl;
  try { leaveTitle() } catch(_){}
  try { hide() } catch(_){}
  try { tutStage = null } catch(_){}
  MD.ret = null; MD.abort = () => {};
  const lineup = our.players.map(x => x.name).slice(0, 11); lineup.splice(pos - 1, 1, 'YOU');
  startMatch(fmt, {ourTeam: our, opp, tier: 2, cond: {pitch: sc.pitch || 'flat', weather: sc.weather || 'clear', tod: sc.tod || 'day'},
                   batFirst: true, target: sc.target || 0, lineup});
  if (!game) return {err: 'startMatch made no game'};
  if (fc) { try { hide(); pendingCb = null } catch(_){} }
  const runs = sc.runs || 0, wkts = sc.wkts || 0, balls = sc.balls || 0;
  if (pos > wkts + 2) return {err: `No. ${pos} can't be in with ${wkts} down (needs ${pos - 2}+)`};
  const roster = game.roster, you = game.you;
  // who has batted: the first wkts + 2 in the order; you and the partner are in, the rest are out
  const batted = roster.slice(0, wkts + 2);
  const others = batted.filter(b => b !== you);
  const pb = P.pos ? roster[P.pos - 1] : others[others.length - 1];
  const gone = others.filter(b => b !== pb);
  if (P.name) pb.name = P.name;
  const yr = Y.runs || 0, ext = sc.extras != null ? sc.extras : Math.round(runs * 0.05);
  let left = Math.max(0, runs - ext - yr);
  const pr = P.runs != null ? Math.min(P.runs, left) : (gone.length ? Math.round(left * RN(0.25, 0.45)) : left);
  left -= pr;
  const rate = fc ? 1.8 : sc.fmt === 'ODI' ? 1.05 : 0.8;
  gone.forEach((b, j) => {
    const r = j === gone.length - 1 ? left : Math.min(left, Math.round(left / (gone.length - j) * RN(0.6, 1.4)));
    b.runs = r; b.balls = Math.max(1, Math.round(r * rate + RN(1, 6)));
    b.f = Math.floor(r / 9); b.s = fc ? 0 : Math.floor(r / 25);
    b.out = 'c ' + opp.players[Math.floor(RN(0, 10))].name + ' b ' + opp.players[6 + Math.floor(RN(0, 4))].name;
    left -= r;
  });
  if (gone.length === 0) left = 0;
  pb.runs = pr + left; pb.balls = P.balls != null ? P.balls : Math.max(pb.runs ? 1 : 0, Math.round(pb.runs * rate + RN(0, 4)));
  pb.f = P.f != null ? P.f : Math.floor(pb.runs / 9); pb.s = P.s != null ? P.s : (fc ? 0 : Math.floor(pb.runs / 25)); pb.out = null;
  Object.assign(you, {runs: yr, balls: Y.balls != null ? Y.balls : Math.round(yr * rate), f: Y.f != null ? Y.f : Math.floor(yr / 9),
                      s: Y.s != null ? Y.s : (fc ? 0 : Math.floor(yr / 25)), out: null});
  Object.assign(game, {runs, wkts, balls, extras: ext, overNo: Math.floor(balls / 6), bats: [you, pb], si: 0,
                       next: Math.max(...batted.map(b => roster.indexOf(b))) + 1, youIn: true, fow: [], over: []});
  game.target = sc.target || 0;
  if (fc && game.test) {
    const inn = sc.inn || 1;
    game.F = Object.assign({}, game.F, {label: 'Test'});
    game.innOff = inn - 1;
    game.test.day = sc.day || (inn >= 4 ? 5 : inn);
    game.test.dayBalls = sc.dayBalls != null ? sc.dayBalls : Math.min(540, balls % 540);
    game.test.T = null;   // 23 Dec: rebuild the day clock (build 633+) from dayBalls, or it shows the start of play
    game.total = sc.total || balls;   // 28 Dec: balls bowled in the whole match, for pitch wear (a Test about 2,100 by day 5)
    if (sc.testSc) { game.test.sc = sc.testSc.map(x => Object.assign({}, x)); game.test.k = Math.max(game.test.k || 0, sc.testSc.length) }  // earlier innings, so the scoreboard reads 'Lead by N'
  }
  game.rain = null; game.rainTarget = 0; game.light = null;
  // the bowler for this over: by name, or 'spin' / 'pace'
  if (sc.bowler) {
    const w = sc.bowler, ok = b => b && (b.name === w || (w === 'spin' ? b.type === 'spin' : w === 'pace' ? b.type !== 'spin' : false));
    const j = game.bowlers.findIndex(ok);
    // 18 Dec: the game keeps its over plan in game.bwSt (keyed on the bowlers' order), so put him in the plan for this
    // over instead of reordering the bowlers: reordering rebuilt the plan and the scoreboard showed someone else.
    if (j >= 0 && !ok(game.bowlers[bwI()]) && game.bwSt) {
      game.bwSt.seq[Math.max(0, game.overNo | 0)] = j;
      game.bwSt.cur = {i: j, r: 0, w: 0};
    }
  }
  // the over so far (balls % 6 marks) and the bowler's figures, so the scoreboard reads like a real mid-over
  const inOver = balls % 6, bwNow = game.bowlers[bwI()];
  const pickM = () => ['\u2022', '1', '\u2022', '1', '2', '\u2022', '4'][Math.floor(RN(0, 7))];
  game.over = sc.thisOver ? sc.thisOver.slice() : Array.from({length: inOver}, pickM);
  if (bwNow && balls) {
    const F = sc.bowlerFig || {}, cap = fc ? 1e9 : sc.fmt === 'ODI' ? 9 : 3;
    const ov = Math.min(cap, Math.floor(game.overNo / 5));
    bwNow.b = F.b != null ? F.b : ov * 6 + inOver;
    bwNow.r = F.r != null ? F.r : Math.round(bwNow.b * (runs / Math.max(1, balls)) * RN(0.8, 1.2));
    bwNow.w = F.w != null ? F.w : Math.min(wkts, Math.floor(RN(0, 2.4)));
  }
  // 27 Dec: a stadium worn with the rest of the set (kit.stad), as in a career home match: at home, not in a mode
  if (sc.kit && sc.kit.stad) { game.home = true; window.MODEON = false; try { BGS = null } catch(_){} }
  beginInnings();
  // 26 Dec: optional rain (set after beginInnings, which clears it) (the game's own planRain shape): drizzle starts after `at` more balls, rain stops play `drizzle` balls later
  if (sc.rain) { const R = sc.rain; game.rain = {stage: 'idle', done: false, at: (fc ? game.total : balls) + (R.at || 0), lost: R.lost || 20,
                 outcome: R.outcome || 'resume', drizzle: R.drizzle == null ? 2 : R.drizzle}; if (R.cur) { game.rainCur = R.cur; game.rainTarget = R.cur } }
  const bw = game.bowlers[bwI()];
  return {you: you.name, youRuns: you.runs, partner: pb.name, partnerRuns: pb.runs, score: game.runs + '/' + game.wkts,
          balls: game.balls, target: game.target, bowler: bw && bw.name, btype: bw && bw.type, phase: game.phase};
});
})();"""

# wait until the scene's script has loaded and the game is ready
READY = "()=>typeof window.__scene==='function'&&typeof __exTeam==='function'&&typeof startMatch==='function'"


def alt_ball(bb, a):
    """Ball bb played another way: a's swing/lead (and want) replace bb's."""
    x = dict(bb)
    x.pop("also", None)
    x.update({k: v for k, v in a.items() if k in ("swing", "lead", "want", "hold", "aim")})
    return x


def parse_spec(spec):
    """Fill runs/wkts/balls from 'score' and 'overs' ("247/4", "44.2")."""
    s = dict(spec)
    if "score" in s:
        r, _, w = str(s["score"]).partition("/")
        s["runs"], s["wkts"] = int(r), int(w or 0)
    if "overs" in s:
        o, _, b = str(s["overs"]).partition(".")
        s["balls"] = int(o) * 6 + int(b or 0)
    return s


def build_no():
    try:
        m = re.search(r'"build (\d+)"', open(os.path.join(PUB, "index.html")).read())
        return int(m.group(1)) if m else None
    except OSError:
        return None


def check(want, r):
    """Does ball result r (from __balls) do what `want` asks?"""
    if not r:
        return False
    out = r["wkt"] and not (r["free"] and not r["runout"])
    runs = r["runs"]
    for w in (want or "any").split():
        k, _, v = w.partition(":")
        ok = {"any": True, "six": runs == 6 and r["boundary"], "four": runs == 4 and r["boundary"],
              "boundary": r["boundary"], "dot": runs == 0 and not out and not r["wide"] and not r["noball"],
              "out": out, "notout": not out, "bowled": out and r["kind"] == "bowled", "caught": out and r["kind"] == "caught",
              "lbw": out and r["kind"] == "lbw", "stumped": out and r["kind"] == "stumped", "runout": out and r["runout"],
              "legal": not r["wide"] and not r["noball"], "noball": r["noball"], "edge": r["edge"], "noedge": not r["edge"],
              "win": r["target"] > 0 and r["team"][0] >= r["target"]}.get(k)
        if k == "runs":
            ok = runs == int(v)
        elif k.startswith("runs>="):
            ok = runs >= int(k[6:] or v)
        elif k.startswith("len>=") or k.startswith("len<="):  # where the ball pitched, metres from the batter's stumps (7+ is short)
            ok = (r.get("len", 0) >= float(k[5:])) if k[3] == ">" else (r.get("len", 0) <= float(k[5:]))
        elif k == "reach":
            ok = r["you"] and r["r0"] < int(v) <= r["r0"] + runs
        elif k == "shot":  # shot:lofted_on-drive|lofted_straight_drive (the game's own shot name)
            ok = str(r.get("shot", "")).lower().replace(" ", "_") in v.lower().split("|")
        elif k in ("sub", "nosub"):  # sub:Early_swing|beaten / nosub:No_shot_offered (regex on the game's result line; _ = space)
            hit = bool(re.search(v.replace("_", " "), str(r.get("sub", "")), re.I)); ok = hit if k == "sub" else not hit
        elif k == "at":  # at:deep_mid-wicket|long-on (where he was caught, the game's own fielder name; "at:deep" = any name with deep)
            ok = any(x in str(r.get("how", "")).lower().replace(" ", "_") for x in v.lower().split("|"))
        if not ok:
            return False
    return True


def summary(r):
    if not r:
        return "no result"
    out = r["wkt"] and not (r["free"] and not r["runout"])
    s = ("OUT " + (r.get("how") or r["kind"] or "")) if out else ("%d run%s" % (r["runs"], "" if r["runs"] == 1 else "s"))
    if r["boundary"]:
        s += " (boundary)"
    if r["edge"]:
        s += " edge"
    if r.get("shot"):
        s += " [" + r["shot"] + "]"
    return "%s: %s, %s %d* -> %d/%d" % (r["name"], s, "you" if r["you"] else "partner", r["r0"] + (0 if out else r["runs"]),
                                         r["team"][0], r["team"][1])


class Page:
    """A seeded game page that can build the scene again and again (no reload between tries)."""

    def __init__(s, p, fast=True):
        s.p, s.fast = p, fast

    async def open(s, base=1):
        s.b, s.pg, s.errs = await boot(s.p, init_js=seeds.init_js({"base": base, "br": {}}) + SCENE_JS)
        for _ in range(40):
            if await s.pg.evaluate(READY):
                break
            await adv(s.pg, 100)
        await adv(s.pg, 300)
        await s.pg.evaluate("(f)=>__fast(f)", s.fast)
        return s

    async def close(s):
        await s.b.close()

    async def scene(s, spec, base, br):
        if not getattr(s, "warm", False):
            # 12 Dec: the first build on a fresh page can play differently from later ones (first-time caches use
            # the seeded stream), so every page builds the scene once before its first real build.
            s.warm = True
            await s.scene(spec, base, br)
        await s.pg.evaluate("(a)=>{const P=__rng.prog;P.base=a[0];P.br={};P.live=a[1];__rng.ball=-1;__rng.live=-1;__rng.log=[]}",
                            [base, {str(k): v for k, v in br.items()}])
        await set_view(s.pg, spec.get("view"))
        info = await s.pg.evaluate("(sc)=>__scene(sc)", spec)
        if info.get("err"):
            raise RuntimeError(info["err"])
        # 21 Dec: pitch wear (game build 598) picks each match's crack map lazily with Math.random (cond.ck). Drawn,
        # the first caller is the drawing (unseeded stream); fast, it's the simulation (seeded stream), so the two
        # got different cracks and different balls (the fast/drawn mismatches of 20 and 21 Dec). Pin it per scene.
        await s.pg.evaluate("(b)=>{if(typeof game!=='undefined'&&game&&game.cond)game.cond.ck=1000+b}", base)
        await adv(s.pg, 200)
        return info

    async def ball(s, b, rec=None):
        """Play one live ball (to guard first). Returns (result of your ball or None, rng ball number it used)."""
        if not await to_guard(s.pg):
            return None, None
        n0 = await s.pg.evaluate("()=>[__balls.length, __rng.ball]")
        await s.pg.evaluate("(a)=>{window.__kind=a[0];window.__lead=a[1];window.__runAt=a[2];window.__ran=0;window.__aim=a[3]||null}", [b.get("swing", "loft"), b.get("lead", 0.12), b.get("run"), b.get("aim") or ({"side": "off", "ex": 0.0} if b.get("shot") else None)])
        await s.pg.evaluate("(h)=>{window.__setHit=h}", b.get("shot"))
        if rec:
            await record_ball(s.pg, rec, after_result=b.get("hold", 75))
        else:
            await adv(s.pg, 300)
            await s.pg.evaluate("()=>{if(game.phase==='guard'){recal();startDelivery()}}")
            for _ in range(150):
                await s.pg.clock.run_for(100)
                st = await s.pg.evaluate("()=>[game&&game.phase,__balls.length]")
                if st[0] == "wait":
                    await s.pg.evaluate("()=>{const c=document.querySelector('canvas');c&&c.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))}")
                if st[1] > n0[0]:
                    break
        res = await s.pg.evaluate("(n)=>__balls.slice(n)", n0[0])
        if res:   # 23 Dec: the game's own line under the result ("Early swing, missed the blade"), for want sub:/nosub:
            res[0]["sub"] = await s.pg.evaluate("()=>{try{return String((game.msg||{}).sub||'')}catch(e){return ''}}")
        return (res[0] if res else None), n0[1] + 1

    async def run(s, spec, base, br, plan, upto, rec=None):
        """Scene, then balls 0..upto. plan[i] = the ball spec with its found 'lead'. Returns results per ball."""
        await s.scene(spec, base, br)
        out = []
        for i in range(upto + 1):
            r, k = await s.ball(plan[i], rec[i] if rec else None)
            out.append((r, k))
            if r is None:
                break
        return out


async def find(spec, workers=2, max_tries=80, base=None, log=print):
    """Search each ball in turn. Returns the library entry (also saved)."""
    sc = parse_spec(spec)
    balls = sc.get("play") or [{"swing": "loft", "lead": 0.12, "want": "any"}]
    base = base or sc.get("base") or 1
    br, plan, results, also = {}, [], [], {}
    t0 = time.time()
    async with async_playwright() as p:
        pages = [await Page(p).open(base) for _ in range(workers)]
        info = await pages[0].scene(sc, base, br)
        log("scene:", json.dumps(info))
        for i, b in enumerate(balls):
            leads = b.get("leads") or [b.get("lead", 0.12)]
            tries = [(n, ld) for n in range(sc.get("from", 0), max_tries) for ld in leads]   # "from": 1 skips branch 0, whose drawn take can differ (24 Dec)
            found, q = None, list(tries)

            async def worker(pg):
                nonlocal found
                while q and found is None:
                    n, ld = q.pop(0)
                    bb = dict(b, lead=ld)
                    trial = {**br, i: n}
                    rr = await pg.run(sc, base, trial, plan + [bb], i)
                    r = rr[-1][0] if len(rr) == i + 1 else None
                    ok = check(b.get("want"), r) and (r is not None and r["you"])
                    alts = []
                    for a in (b.get("also") or []) if ok else []:
                        # the same ball played another way (split screens: early vs on time)
                        ra = (await pg.run(sc, base, trial, plan + [alt_ball(bb, a)], i))[-1][0]
                        alts.append(ra)
                        ok = ok and check(a.get("want"), ra) and bool(ra and ra["you"])
                        log("     also %s %s: %s" % (a.get("swing", bb.get("swing")), a.get("lead"), summary(ra)))
                    log("  ball %d try %d lead %s: %s%s (%ds)" % (i + 1, n, ld, summary(r), "  <== FOUND" if ok else "", time.time() - t0))
                    if ok and found is None:
                        found = (trial, bb, r, alts)

            await asyncio.gather(*(worker(pg) for pg in pages))
            if not found:
                for pg in pages:
                    await pg.close()
                raise RuntimeError("ball %d: nothing did '%s' in %d tries. Change the situation or the want." % (i + 1, b.get("want"), len(tries)))
            br, bb, r, alts = found
            plan.append(bb)
            results.append(r)
            also[i] = alts
        for pg in pages:
            await pg.close()
    entry = {"id": sc["id"], "kind": "scene", "code": seeds.code({"base": base, "live": br}), "build": build_no(),
             "found": datetime.date.today().isoformat(), "spec": spec, "leads": [b["lead"] for b in plan],
             "produces": [summary(r) for r in results], "results": results, "secs": round(time.time() - t0)}
    if also:
        entry["also"] = {str(i): a for i, a in also.items() if a}
        entry["produces"] += ["ball %d also: %s" % (int(i) + 1, " / ".join(summary(x) for x in a)) for i, a in entry["also"].items()]
    seeds.save_entry(entry)
    log("FOUND %s in %ds: %s" % (entry["code"], entry["secs"], " | ".join(entry["produces"])))
    return entry


async def replay(entry, rec=None, fast=True, alt=None):
    """Play a stored moment (fast check, or drawn and recorded with rec=[clip names]). alt=(i, also-spec) plays
    ball i the other way and stops there."""
    sc = parse_spec(entry["spec"])
    prog = seeds.parse(entry["code"])
    plan = [dict(b, lead=ld) for b, ld in zip(sc.get("play") or [{}], entry["leads"])]
    upto = len(plan) - 1
    if alt:
        plan[alt[0]] = alt_ball(plan[alt[0]], alt[1])
        upto = alt[0]
    async with async_playwright() as p:
        pg = await Page(p, fast=fast).open(prog["base"])
        out = await pg.run(sc, prog["base"], prog.get("live", {}), plan, upto, rec)
        await pg.close()
    return [r for r, _ in out]


def same(a, b):
    keys = ("runs", "wkt", "kind", "boundary", "edge", "team")
    return all(x and y and all(x[k] == y[k] for k in keys) for x, y in zip(a, b)) and len(a) == len(b)


async def get(spec, record=True, log=print, **kw):
    """The moment for this spec: from the library if it still plays the same on this build, else found again.
    With record=True, records it drawn into /tmp/rig/clips/<id>-b1, -b2, ... and returns (entry, clip names)."""
    lib = {e["id"]: e for e in seeds.load() if e.get("kind") == "scene"}
    e = lib.get(spec["id"])
    if e and e.get("spec") == spec:
        if e.get("build") != build_no():
            log("stored on build %s, checking on build %s" % (e.get("build"), build_no()))
            if same(await replay(e), e["results"]):
                e["build"] = build_no()
                seeds.save_entry(e)
            else:
                log("plays differently now: searching again")
                e = None
        else:
            log("from the library: %s (%s)" % (e["code"], " | ".join(e["produces"])))
    else:
        e = None
    if not e:
        e = await find(spec, log=log, **kw)
    if not record:
        return e, []
    clips = ["%s-b%d" % (spec["id"], i + 1) for i in range(len(e["leads"]))]
    got = await replay(e, rec=clips, fast=False)
    if same(got, e["results"]):
        log("recorded:", ", ".join(clips), "| ok")
    else:
        # 23 Dec: a drawn take that plays out differently from the found ball must never reach an edit (seen on the very
        # first ball of a match, 0/0 at 0.0 overs: found a six, drew a dot). The clips are moved aside and the run fails.
        import shutil
        for c in clips:
            d = os.path.join(os.environ.get("PCC_CLIPS", "/tmp/rig/clips/"), c)
            if os.path.isdir(d):
                shutil.rmtree(d + "-MISMATCH", ignore_errors=True); os.rename(d, d + "-MISMATCH")
        log("recorded:", ", ".join(clips), "| MISMATCH, clips moved to <clip>-MISMATCH: drawn replay differs: %s" % [summary(r) for r in got])
        raise SystemExit("drawn replay differs from the found ball: change the situation (not the first ball of a match) and run again")
    sc = parse_spec(e["spec"])
    for i, a_list in (e.get("also") or {}).items():
        i = int(i)
        for j, a in enumerate(sc["play"][i].get("also") or []):
            name = "%s-b%d-also%d" % (spec["id"], i + 1, j + 1)
            got = await replay(e, rec=[None] * i + [name], fast=False, alt=(i, a))
            clips.append(name)
            log("recorded:", name, "| ok" if same(got[i:i + 1], [a_list[j]]) else "| WARNING: drawn replay differs: %s" % summary(got[-1]))
    e["clips"] = clips
    seeds.save_entry(e)
    return e, clips


def main(argv):
    if "--list" in argv:
        for e in seeds.load():
            if e.get("kind") == "scene":
                print("%-28s build %-4s %s  %s" % (e["id"], e.get("build"), e["code"], " | ".join(e["produces"])))
        return
    path = argv[0]
    spec = json.load(open(path))
    t0 = time.time()
    e, clips = asyncio.run(get(spec, record="--find" not in argv))
    print("done in %ds" % (time.time() - t0))


if __name__ == "__main__":
    main(sys.argv[1:])
