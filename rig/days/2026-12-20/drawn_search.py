# 20 Dec: Ackerman's balls played differently drawn than in the fast search (drawn replay differs, 3 times).
# This searches in drawn mode itself: each try is recorded drawn, and the first that does the 'want' is kept.
# Same programme rules (seeded ball choice, timed swing only); the drawn take is what's on screen.
import sys, json, asyncio, shutil
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import scene as SC, seeds
spec = json.load(open(sys.argv[1])); sc = SC.parse_spec(spec); start = int(sys.argv[2]) if len(sys.argv) > 2 else 0
b = sc["play"][0]; leads = b.get("leads") or [b.get("lead")]
clip = spec["id"] + "-b1"
for n in range(start, start + 40):
    for ld in leads:
        e = {"spec": spec, "code": "m1.L0-%d" % n, "leads": [ld]}
        got = asyncio.run(SC.replay(e, rec=[clip], fast=False))
        r = got[0] if got else None
        ok = r is not None and SC.check(b["want"], r)
        print(n, ld, SC.summary(r) if r else None, "<== FOUND" if ok else "", flush=True)
        if ok:
            e.update(id=spec["id"], kind="scene", build=SC.build_no(), results=got, produces=[SC.summary(r)], note="found by drawn search (fast search differed)")
            seeds.save_entry(e); print("KEPT", clip, e["code"], ld); sys.exit(0)
