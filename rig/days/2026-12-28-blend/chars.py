# 28 Dec: characters for the six blended shorts, drawn by the game's own drawChar (as 26 Dec crowd_chars.py).
import sys, asyncio; sys.path.insert(0, "/home/claude/pcc-social/rig"); sys.path.insert(0, "/home/claude/pcc-social/rig/days/2026-12-26")
import crowd_chars as CC
W = {"shirt": "#f4f4f0", "stripe": "#20202a", "pants": "#f4f4f0", "long": 1}
B = {"shirt": "#c9b48a", "stripe": "#8a7550", "pants": "#c9b48a"}
CC.CAST = {
 "mate": ({"skin": "#eea58a", "shirt": "#f2c200", "stripe": "#1e6b3a", "pants": "#1e6b3a", "hat": "h_hoopedcap", "hair": "#c9a35a", "big": 1},
          [("smug", "cross", 0), ("worried", "hips", 0), ("angry", "wave", 0), ("worried", "down", 0)]),
 "kiwi": ({**B, "hairStyle": "curly", "hair": "#5a3a22", "beard": 1},
          [("worried", "down", 0), ("worried", "cross", 0), ("smug", "cross", 0), ("laugh", "cheer", 0), ("happy", "wave", 0)]),
 "kiwi2": ({**B, "hat": "h_floppyhat", "hair": "#2a1a12"}, [("happy", "wave", 0), ("laugh", "cheer", 0), ("worried", "down", 0)]),
 "kiwi3": ({**B, "hairStyle": "bald", "skin": "#c98f68", "big": 1}, [("happy", "wave", 0), ("laugh", "cheer", 0), ("worried", "down", 0)]),
 "kiwi4": ({**B, "hairStyle": "long", "hair": "#b5562a"}, [("happy", "wave", 0), ("laugh", "cheer", 0), ("worried", "down", 0)]),
 "kiwi5": ({**B, "hat": "h_hoopedcap", "hair": "#2a1a12", "beard": 1, "skin": "#9a6a48"}, [("happy", "wave", 0), ("laugh", "cheer", 0), ("worried", "down", 0)]),
 "capt": ({**W, "hat": "h_floppyhat", "hair": "#7a4a2a"}, [("neutral", "cross", 0), ("smug", "cross", 0), ("happy", "hips", 0)]),
 "team1": ({**W, "hat": "h_floppyhat", "hair": "#2a1a12", "skin": "#c98f68"}, [("laugh", "wave", 0), ("worried", "down", 0)]),
 "team2": ({**W, "hairStyle": "short", "hair": "#c9a35a", "beard": 1}, [("laugh", "hips", 0), ("worried", "down", 0)]),
 "batter": ({**W, "stripe": "#1e6b3a", "hairStyle": "short", "hair": "#5a3a22"}, [("happy", "wave", 0), ("smug", "cross", 0), ("happy", "hips", 0)]),
 "teen": ({"kid": 1, "shirt": "#f4f4f0", "stripe": "#2e5aa8", "pants": "#f4f4f0", "long": 1, "hat": "h_floppyhat", "hair": "#5a3a22"}, [("happy", "wave", 0), ("smug", "hips", 0), ("worried", "down", 0)]),
}
if __name__ == "__main__":
    asyncio.run(CC.render())
    from PIL import Image
    ims = [Image.open(f"{CC.OUT}{c}-{j}-00.png") for c in CC.CAST for j in range(len(CC.CAST[c][1]))]
    s = Image.new("RGBA", (420 * 8, 520 * ((len(ims) + 7) // 8)), (120, 160, 200, 255))
    for i, im in enumerate(ims): s.alpha_composite(im.convert("RGBA"), ((i % 8) * 420, (i // 8) * 520))
    s.resize((s.width // 3, s.height // 3)).convert("RGB").save("/tmp/rig/chars.png")
    # the mate's cap button is white in the game's art: make it maroon, so there's nothing white about his head
    import glob, numpy as np
    for f in glob.glob(CC.OUT + "mate-*.png"):
        a = np.array(Image.open(f).convert("RGBA")); top = np.argmax(a[..., 3].any(1)); r = a[top:top + 14]
        r[(r[..., :3].min(-1) > 200) & (r[..., 3] > 0)] = (110, 20, 34, 255); Image.fromarray(a).save(f)
