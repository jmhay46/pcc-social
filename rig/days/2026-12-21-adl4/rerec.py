# 21 Dec: re-film stored adl5 takes with the scene file's current spec (testSc, dayBalls, names) and the same code;
# keeps it only if the ball plays the same. usage: rerec.py id [id ...]
import sys, json, asyncio
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import scene as SC, seeds
lib = {e["id"]: e for e in seeds.load() if e.get("kind") == "scene"}
for i in sys.argv[1:]:
    e = dict(lib[i]); e["spec"] = json.load(open("/home/claude/pcc-social/rig/scenes/%s.json" % i))
    got = asyncio.run(SC.replay(e, rec=[i + "-b1"], fast=False))
    same = got and SC.same(got, e["results"][:1]) if False else (got and all(got[0][k] == e["results"][0][k] for k in ("runs", "wkt", "kind", "boundary", "edge")))
    print(i, SC.summary(got[0]) if got else None, "| same" if same else "| DIFFERS", flush=True)
    if same:
        e.update(results=got, produces=[SC.summary(got[0])], build=SC.build_no()); seeds.save_entry(e)
