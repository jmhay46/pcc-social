# 28 Dec: Mum at the back door, drawn by the game's own cutscene engine (drawChar, dev build), as 26 Dec crowd_chars.py.
import sys, asyncio, os; sys.path.insert(0, "/home/claude/pcc-social/rig"); sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-26")
import crowd_chars as CC
CC.CAST = {
 "mum": ({"shirt": "#d65a8a", "stripe": "#f4efe0", "pants": "#3a4a6a", "hairStyle": "long", "hair": "#5a3a22"},
         [("angry", "hips", 0), ("angry", "wave", 0), ("worried", "down", 0)]),
}
if __name__ == "__main__":
    asyncio.run(CC.render())
    print(sorted(os.listdir(CC.OUT))[:3])
