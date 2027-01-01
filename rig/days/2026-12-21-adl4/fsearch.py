# 21 Dec: fast search that keeps going and collects every branch doing the want, then films each candidate drawn
# until one plays the same on screen (fast/drawn mismatch, 20 and 21 Dec). usage: fsearch.py scenes/x.json [tries] [base]
import sys, json, asyncio, time
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import scene as SC, seeds
from playwright.async_api import async_playwright
spec = json.load(open(sys.argv[1])); tries = int(sys.argv[2]) if len(sys.argv) > 2 else 80
if len(sys.argv) > 3: spec["base"] = int(sys.argv[3])
sc = SC.parse_spec(spec); b = sc["play"][0]; leads = b.get("leads") or [b.get("lead")]; base = sc.get("base") or 1
cands = []
async def go():
    t0 = time.time(); q = [(n, ld) for n in range(tries) for ld in leads]
    async with async_playwright() as p:
        pages = [await SC.Page(p).open(base) for _ in range(2)]
        async def w(pg):
            while q and len(cands) < 4:
                n, ld = q.pop(0)
                rr = await pg.run(sc, base, {0: n}, [dict(b, lead=ld)], 0)
                r = rr[-1][0] if rr else None
                if SC.check(b["want"], r) and r and r["you"]:
                    cands.append((n, ld, r)); print("cand", n, ld, SC.summary(r), "%ds" % (time.time() - t0), flush=True)
        await asyncio.gather(*(w(pg) for pg in pages))
        for pg in pages: await pg.close()
asyncio.run(go())
print(len(cands), "candidates", flush=True)
clip = spec["id"] + "-b1"
for n, ld, r in cands:
    e = {"id": spec["id"], "kind": "scene", "code": "m%d.L0-%d" % (base, n), "spec": spec, "leads": [ld]}
    got = asyncio.run(SC.replay(e, rec=[clip], fast=False))
    print("drawn", n, ld, SC.summary(got[0]) if got else None, flush=True)
    if got and SC.check(b["want"], got[0]):
        e.update(build=SC.build_no(), results=got, produces=[SC.summary(got[0])], clips=[clip]); seeds.save_entry(e)
        print("KEPT", clip, e["code"], ld); sys.exit(0)
print("NONE"); sys.exit(1)
