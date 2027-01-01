# 28 Dec (dev shorts): the developer (no facecam: a pixel stand-in), a player, and a 1700s ball maker, drawn by the game's own drawChar.
import sys, asyncio; sys.path.insert(0, "/home/claude/pcc-social/rig"); sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-26")
import crowd_chars as CC
CC.CAST = {
 "dev": ({"shirt": "#39406a", "stripe": "#242a4a", "pants": "#3a3a44", "long": 1, "hairStyle": "short", "hair": "#6a4528"},
         [("neutral", "down", 0), ("smug", "cross", 0), ("happy", "hips", 0), ("worried", "down", 0), ("angry", "hips", 0), ("happy", "wave", 0)]),
 "fan": ({"shirt": "#2f7d5a", "stripe": "#f2c200", "pants": "#4a5a7a", "hat": "h_hoopedcap", "hair": "#2a1a12", "skin": "#c98f68"},
         [("neutral", "hips", 0), ("happy", "wave", 0), ("laugh", "cheer", 0), ("smug", "cross", 0)]),
 "fan2": ({"shirt": "#c25a3a", "stripe": "#f4f4f0", "pants": "#3a3a44", "hairStyle": "long", "hair": "#8a4a2a"}, [("happy", "wave", 0), ("laugh", "cheer", 0)]),
 "fan3": ({"shirt": "#3a7ab8", "stripe": "#f4f4f0", "pants": "#3a3a44", "hairStyle": "curly", "hair": "#1a1210", "skin": "#8a5a3c", "beard": 1}, [("happy", "wave", 0), ("laugh", "cheer", 0)]),
 "maker": ({"shirt": "#efe6d0", "stripe": "#7a5232", "pants": "#6a4a30", "long": 1, "hat": "h_floppyhat", "hair": "#7a7a78", "beard": 1}, [("smug", "hips", 0), ("happy", "hips", 0), ("happy", "wave", 0)]),
}
if __name__ == "__main__":
    asyncio.run(CC.render())
