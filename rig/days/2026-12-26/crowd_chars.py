# 26 Dec 2026: Boxing Day crowd characters drawn by the game's own cutscene engine (drawChar, dev build), animated
# frame by frame from the figure's own clock (t). Michael, 26 Dec: "use cutscene engine to create the people in the crowd".
import sys, os, asyncio, base64, json; sys.path.insert(0, "/home/claude/pcc-social/rig")
OUT = "/tmp/rig/crowd/"
BASE = "you"
CAST = {  # name: (overrides, frames [(face, pose, walk)])
 "bay13": ({"skin": "#eea58a", "shirt": "#f2c200", "stripe": "#1e6b3a", "pants": "#1e6b3a", "hat": "h_zinc", "hairStyle": "short", "hair": "#c9a35a", "big": 1},
           [("laugh", "cheer", 0), ("happy", "wave", 0), ("laugh", "down", 0), ("happy", "wave", 0)]),
 "dad": ({"shirt": "#3a6ea5", "pants": "#d8c9a0", "hat": "h_floppyhat", "beard": 1, "hair": "#7a6a5a", "big": 1},
         [("angry", "wave", 0), ("angry", "hips", 0), ("happy", "down", 0), ("happy", "wave", 0)]),
 "kiwi": ({"shirt": "#c9b48a", "stripe": "#8a7550", "pants": "#c9b48a", "hairStyle": "curly", "hair": "#5a3a22", "beard": 1},
          [("smug", "cross", 0), ("laugh", "cheer", 0), ("smug", "down", 0), ("happy", "wave", 0)]),
 "kid": ({"kid": 1, "shirt": "#f4f4f0", "stripe": "#1e6b3a", "pants": "#2e5aa8", "hat": "h_hoopedcap", "hair": "#3a2a1a"},
         [("neutral", "down", 0), ("laugh", "cheer", 0)]),
 "auntie": ({"shirt": "#d65a8a", "pants": "#f4efe0", "sunhat": "#f0d890", "hairStyle": "long", "hair": "#3a2a1a"},
            [("happy", "tongs", 0)]),
 "ump": ({"shirt": "#f4f4f0", "stripe": "#c8c8c8", "pants": "#2a2a33", "hat": "h_floppyhat", "hair": "#8a8a8a"},
         [("worried", "down", 0), ("neutral", "hips", 0), ("angry", "wave", 0)]),
 "you": ({"shirt": "#1e6b3a", "stripe": "#f2c200", "pants": "#3b3748"},
         [("neutral", "down", 0), ("worried", "down", 0), ("happy", "down", 1), ("angry", "hips", 0), ("happy", "down", 0)]),
}
JS = """(a)=>{const out=[];for(let f=0;f<a.n;f++){const c=document.createElement('canvas');c.width=420;c.height=520;const e=c.getContext('2d');e.imageSmoothingEnabled=false;
const ch=Object.assign({},CHARS[a.base],a.o);for(const k in ch)if(ch[k]===null)delete ch[k];
const o=ctx;ctx=e;try{drawChar(ch,210,505,a.sc,{t:f/30,pose:a.pose,face:a.face,walk:a.walk})}finally{ctx=o}
out.push(c.toDataURL('image/png').split(',')[1])}return out}"""
async def render(n=30):
    from pcc_rig.record import async_playwright, boot, adv
    os.makedirs(OUT, exist_ok=True)
    async with async_playwright() as p:
        b, pg, errs = await boot(p); await adv(pg, 500)
        for cid, (o, frames) in CAST.items():
            for j, (face, pose, walk) in enumerate(frames):
                ds = await pg.evaluate(JS, {"base": BASE, "o": o, "face": face, "pose": pose, "walk": bool(walk), "sc": 6, "n": n})
                for f, d in enumerate(ds):
                    open(f"{OUT}{cid}-{j}-{f:02d}.png", "wb").write(base64.b64decode(d))
        await b.close()
if __name__ == "__main__":
    asyncio.run(render())
    from PIL import Image
    ims = [Image.open(f"{OUT}{c}-{j}-00.png") for c in CAST for j in range(len(CAST[c][1]))]
    sheet = Image.new("RGBA", (420 * 6, 520 * ((len(ims) + 5) // 6)), (120, 160, 200, 255))
    for i, im in enumerate(ims): sheet.alpha_composite(im.convert("RGBA"), ((i % 6) * 420, (i // 6) * 520))
    sheet.resize((sheet.width // 2, sheet.height // 2)).save(f"{OUT}sheet.png"); print("ok", len(ims))
