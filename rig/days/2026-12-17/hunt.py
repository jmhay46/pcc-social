# Find a moment and keep trying new match seeds until the drawn recording matches the fast search.
import sys, json, asyncio
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import scene as S
async def main(path, b0):
    spec = json.load(open(path))
    for base in range(b0, b0 + 8):
        spec["base"] = base
        try: e = await S.find(spec, workers=2, max_tries=30)
        except RuntimeError as x: print("miss", base, x, flush=True); continue
        clips = [spec["id"] + "-b1"]
        got = await S.replay(e, rec=clips, fast=False)
        ok = S.same(got, e["results"]); print("base", base, "drawn ok" if ok else "differs", [S.summary(r) for r in got], flush=True)
        if ok:
            json.dump(spec, open(path, "w"), indent=1); e["clips"] = clips; S.seeds.save_entry(e); return
asyncio.run(main(sys.argv[1], int(sys.argv[2])))
