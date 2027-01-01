# Record a found moment again with the player's HUD setting "Hit info" off (the shot panel covers the CENTURY!/150 UP! banner).
import sys, asyncio, json
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import scene as S
i = sys.argv[1]
e = next(x for x in S.seeds.load() if x.get("id") == i)
e["spec"]["hud"] = {"hit": False}
for b in e["spec"]["play"]: b["hold"] = 170
got = asyncio.run(S.replay(e, rec=[i + "-b1"], fast=False))
ok = S.same(got, e["results"]); print(i, "ok" if ok else "DIFFERS", [S.summary(r) for r in got])
if ok: json.dump(e["spec"], open(f"/home/claude/pcc-social/rig/scenes/{i}.json", "w"), indent=1); S.seeds.save_entry(e)
