"""Seeded, replayable gameplay for the social rig (no change to the game).

The game draws all its chance from Math.random. Before the game loads, the rig swaps Math.random for a seeded
generator and re-seeds it at the start of every ball (live deliveries, sim balls and bowled balls), from:

    (match seed, ball number, branch)

so a ball's outcome depends only on the match state, its seed and the swing/tap timing. The clock is already frozen
by record.boot(), so the same seed programme + the same timing replays exactly, frame for frame.

A *programme* is {"base": match seed, "br": {ball number: branch}}: every ball uses branch 0 unless the programme
picks another. Searching a ball = trying branches 0, 1, 2, ... for that ball number. Programmes are written as short
codes, e.g. "m7f3.b41-12.b42-3" (match 0x7f3; ball 41 branch 12; ball 42 branch 3), and stored with what they
produce in stats/seed-library.json.
"""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LIBRARY = os.path.join(ROOT, "stats", "seed-library.json")

# sfc32 seeded from (base, ball, branch) through splitmix32; re-seeded at each ball's start.
RNG_JS = r"""(()=>{
const P = window.__seedProg || {base: 1, br: {}};
let a=0,b=0,c=0,d=0;
function sm(x){x|=0;x=(x+0x9e3779b9)|0;let z=x;z=Math.imul(z^(z>>>16),0x85ebca6b);z=Math.imul(z^(z>>>13),0xc2b2ae35);return (z^(z>>>16))>>>0}
function seed(base,ball,br){let h=sm(base);h=sm(h^sm(ball+0x51ed));h=sm(h^sm(br+0x2c1b));a=h;b=sm(h+1);c=sm(h+2);d=sm(h+3)||1;for(let i=0;i<12;i++)rnd()}
function rnd(){a>>>=0;b>>>=0;c>>>=0;d>>>=0;let t=(a+b)|0;a=b^(b>>>9);b=(c+(c<<3))|0;c=(c<<21)|(c>>>11);d=(d+1)|0;t=(t+d)|0;c=(c+t)|0;return (t>>>0)/4294967296}
// P.live (moment.py): branch by live delivery instead of by step number: the i-th live ball after the scene uses
// branch P.live[i], and so does every step after it until the next live ball.
const R = window.__rng = {prog: P, ball: -1, live: -1, log: [],
  next(kind){R.ball++; if (kind === 'live') R.live++; if (kind === 'scene') R.live = -1;
    const lv = P.live && R.live >= 0 ? P.live[R.live] : null;
    const br = lv != null ? lv : (P.br[R.ball] || 0); seed(P.base, R.ball, br); R.log.push([R.ball, kind, br, R.live]);}};
seed(P.base, -1, 0);
// a second generator for everything outside the game's simulation (drawing, crowd, HUD), so drawing frames or not
// never shifts the match's random stream
let va = 0x9e37, vs = 1;
function vrnd(){ vs = (vs * 1103515245 + 12345) & 0x7fffffff; return vs / 0x80000000 }
let depth = 0;
Math.random = () => depth > 0 ? rnd() : vrnd();
R.depth = () => depth;
// run fn as a seeded step of its own (used by moment.py to build a match state the same way every time)
R.run = (kind, fn) => { R.next(kind); depth++; try { return fn() } finally { depth-- } };
const wrap = (name, kind) => { const f = window[name]; if (typeof f !== 'function' || f.__seeded) return false;
  const g = function(){ R.next(kind); depth++; try { return f.apply(this, arguments) } finally { depth-- } }; g.__seeded = 1; window[name] = g; return true };
const inSim = (name) => { const f = window[name]; if (typeof f !== 'function' || f.__sim) return false;
  const g = function(){ depth++; try { return f.apply(this, arguments) } finally { depth-- } }; g.__sim = 1; window[name] = g; return true };
// fixed game step (1/60 s) so a fast, undrawn search and a drawn recording run the same steps; the swing is
// triggered inside the step (when the ball is window.__lead s from the bat), so it lands on the same step in both.
const wrapUpd = (name) => { const f = window[name]; if (typeof f !== 'function' || f.__seeded) return false;
  const g = function(){ depth++; try { if (name === 'update') { aimCheck(); swingCheck(); runCheck() } return f.call(this, 1/60) } finally { depth-- } }; g.__seeded = 1; window[name] = g; return true };
// 24 Dec: scene 'aim' = slide the bat to the ball the way a finger drags it (through the game's own input.dx/dy, inside the
// step, at most `cap` m a step), so a short ball can be met and the ball sent to a chosen side. ex = where across the
// blade the ball should meet the bat (0 middle, about 0.45 square, 1 the edge; side 'leg'/'off' sets the sign), ey = up
// or down from the sweet spot. Before the bounce it follows the ball's line; after it, where the ball will arrive.
function aimCheck(){ const A = window.__aim, gm = (typeof game !== 'undefined') ? game : null, b = gm && gm.ball; if (!A || !b || gm.phase !== 'ball' || b.hit || b.passed) return;
  try { const sd = (b.sd != null ? b.sd : b.z - 1.2), eta = Math.max(0, sd / Math.abs(b.vz || 1)), hw = hitHW(), sens = 0.0055 * store.settings.sens, cap = A.cap || 0.06;
    const ex = A.side === 'leg' ? -Math.abs(A.ex || 0) * flipOf() : A.side === 'off' ? Math.abs(A.ex || 0) * flipOf() : (A.ex || 0);
    const px = b.bounced ? b.x + b.vx * eta : b.x, tx = px - ex * hw;
    const ty = b.bounced ? b.y + b.vy * eta - 4.905 * eta * eta + curSweet() + 0.4 * (A.ey || 0) : bat.y;
    input.dx += Math.max(-cap, Math.min(cap, tx - bat.x)) / sens; input.dy -= Math.max(-cap, Math.min(cap, ty - bat.y)) / sens } catch(e) { window.__aimErr = String(e) } }
function swingCheck(){ const gm = (typeof game !== 'undefined') ? game : null, b = gm && gm.ball; if (window.__lead == null || !b || gm.phase !== 'ball' || b.hit || b.passed || bat.sw || window.__noSwing) return;
  const sd = (b.sd != null ? b.sd : b.z - 1.2), eta = sd / Math.abs(b.vz || 1);
  if (eta <= window.__lead) { triggerSwing(window.__kind || 'drive'); window.__swungAt = eta } }
// 21 Dec: scene 'run' = call a run this many seconds into the field view (inside the step, so fast and drawn agree)
function runCheck(){ const gm = (typeof game !== 'undefined') ? game : null; if (window.__runAt == null || window.__ran || !gm || gm.phase !== 'field' || !gm.FD || gm.FD.t < window.__runAt || typeof runClick !== 'function') return;
  window.__ran = 1; runClick() }
const NODRAW = ['renderBat','renderField','renderBowl','pixelPass','drawMenuScene'];
window.__fast = (on) => { window.__tSpeed = on ? 8 : 1; for (const n of NODRAW) { const f = window[n]; if (!f) continue;
  if (on && !f.__orig) { const g = function(){}; g.__orig = f; window[n] = g } else if (!on && f.__orig) window[n] = f.__orig } };
const tryWrap = () => { const ok = ['startDelivery','rollSim','bowlDeliver','nextBall'].map((n,i)=>wrap(n,['live','sim','bowl','next'][i])).concat([wrapUpd('update'), wrapUpd('updateBowl')]);
  ['runSimInstant','triggerSwing','applyBall','innEnd','watchMatch','makeFielders','fillHow','lockBar1','lockBar2','bowlClick','genCond'].forEach(inSim);
  if (!ok.every(Boolean)) setTimeout(tryWrap, 5) };
tryWrap();
})();"""


def init_js(prog):
    """The init script for record.boot(p, init_js=...)."""
    return "window.__seedProg=" + json.dumps({"base": prog["base"], "br": {str(k): v for k, v in prog.get("br", {}).items()}}) + ";" + RNG_JS


def code(prog):
    s = "m%x" % prog["base"]
    for k in sorted(prog.get("br", {}), key=int):
        s += ".b%d-%d" % (int(k), prog["br"][k])
    for k in sorted(prog.get("live", {}), key=int):
        s += ".L%d-%d" % (int(k), prog["live"][k])
    return s


def parse(c):
    m = re.match(r"m([0-9a-f]+)", c)
    prog = {"base": int(m.group(1), 16), "br": {}}
    for k, v in re.findall(r"\.b(\d+)-(\d+)", c):
        prog["br"][int(k)] = int(v)
    for k, v in re.findall(r"\.L(\d+)-(\d+)", c):
        prog.setdefault("live", {})[int(k)] = int(v)
    return prog


def load():
    return json.load(open(LIBRARY)) if os.path.exists(LIBRARY) else []


def save_entry(entry):
    lib = [e for e in load() if e.get("id") != entry["id"]] + [entry]
    json.dump(lib, open(LIBRARY, "w"), indent=1)
    return entry
