# 21 Dec (Missed day 4 in Adelaide): drawn-mode search on one reused page, so the found take is what gets filmed
# (fast search and drawn replay kept disagreeing, 20 and 21 Dec). Then records it with scene.replay and checks.
# usage: python3 dsearch.py scenes/x.json [start] [tries]
import sys, json, asyncio, time
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import scene as SC, seeds
from playwright.async_api import async_playwright
spec = json.load(open(sys.argv[1])); sc = SC.parse_spec(spec)
start = int(sys.argv[2]) if len(sys.argv) > 2 else 0; tries = int(sys.argv[3]) if len(sys.argv) > 3 else 60
b = sc["play"][0]; leads = b.get("leads") or [b.get("lead")]; base = sc.get("base") or 1
async def go():
    t0 = time.time()
    async with async_playwright() as p:
        pg = await SC.Page(p, fast=False).open(base)
        for n in range(start, start + tries):
            for ld in leads:
                rr = await pg.run(sc, base, {0: n}, [dict(b, lead=ld)], 0)
                r = rr[-1][0] if rr else None
                ok = SC.check(b["want"], r) and r is not None and r["you"]
                print(n, ld, SC.summary(r), "<== FOUND" if ok else "", "%ds" % (time.time() - t0), flush=True)
                if ok:
                    await pg.close(); return n, ld, r
    return None
f = asyncio.run(go())
if not f: print("NONE"); sys.exit(1)
n, ld, r = f; clip = spec["id"] + "-b1"
e = {"id": spec["id"], "kind": "scene", "code": "m%d.L0-%d" % (base, n), "spec": spec, "leads": [ld]}
got = asyncio.run(SC.replay(e, rec=[clip], fast=False))
print("recorded", clip, SC.summary(got[0]) if got else None, "| ok" if got and SC.same(got, [r]) else "| DIFFERS")
if got and SC.check(b["want"], got[0]):
    e.update(build=SC.build_no(), results=got, produces=[SC.summary(got[0])], clips=[clip], note="drawn search"); seeds.save_entry(e); print("KEPT")
