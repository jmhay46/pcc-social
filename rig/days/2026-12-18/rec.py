# Record a moment from a known branch and lead (found with a wider search) and save it to the library.
import sys, json, asyncio, datetime; sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import scene as S
sid, br, lead = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
spec = json.load(open(f"/home/claude/pcc-social/rig/scenes/{sid}.json"))
e = {"id": sid, "kind": "scene", "code": S.seeds.code({"base": spec.get("base", 1), "live": {0: br}}), "build": S.build_no(), "found": datetime.date.today().isoformat(), "spec": spec, "leads": [lead]}
got = asyncio.run(S.replay(e)); print("fast ", S.summary(got[0]), S.check(spec["play"][0]["want"], got[0]), flush=True)
drawn = asyncio.run(S.replay(e, rec=[sid + "-b1"], fast=False)); print("drawn", S.summary(drawn[0]), "same" if S.same(got, drawn) else "DIFFERS")
if S.check(spec["play"][0]["want"], drawn[0]):
    e.update(results=drawn, produces=[S.summary(drawn[0])], clips=[sid + "-b1"]); S.seeds.save_entry(e); print("saved", e["code"])
