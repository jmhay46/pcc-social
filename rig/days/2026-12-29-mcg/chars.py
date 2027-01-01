# 29 Dec 2026: characters for the maths and lunch shorts, drawn by the game's own drawChar; f = extra draw options (what they hold)
import sys, os, asyncio, base64; sys.path.insert(0, "/home/claude/pcc-social/rig")
OUT = "/tmp/rig/crowd/"
W = {"shirt": "#f4f4f0", "stripe": "#20202a", "pants": "#f4f4f0", "long": 1}
A = {"shirt": "#f4f4f0", "stripe": "#1e6b3a", "pants": "#f4f4f0", "long": 1}
CAST = {
 "sums": ({"skin": "#eea58a", "shirt": "#f2c200", "stripe": "#1e6b3a", "pants": "#1e6b3a", "hairStyle": "short", "hair": "#c9a35a", "big": 1},
          [("neutral", "point", {}), ("smug", "cross", {}), ("happy", "cheer", {}), ("worried", "down", {}), ("smug", "point", {})]),
 "bat": ({**W, "helmet": "#20202a", "hair": "#5a3a22"},
         [("neutral", "down", {"hold": [["bat"]]}), ("neutral", "wave", {"hold": [["bat"]]}), ("smug", "down", {"hold": [["bat"]]}), ("worried", "hips", {}), ("happy", "wave", {"hold": [["batunder"]]})]),
 "bowl": ({**A, "hairStyle": "short", "hair": "#3a2a1a", "beard": 1},
          [("neutral", "down", {"hold": [["ball"]]}), ("angry", "hips", {}), ("angry", "wave", {}), ("angry", "cheer", {}), ("worried", "down", {})]),
}
JS = """(a)=>{const out=[];for(let f=0;f<a.n;f++){const c=document.createElement('canvas');c.width=420;c.height=520;const e=c.getContext('2d');e.imageSmoothingEnabled=false;
const ch=Object.assign({},CHARS['you'],a.o);const o=ctx;ctx=e;try{drawChar(ch,210,505,6,Object.assign({t:f/30,pose:a.pose,face:a.face},a.f))}finally{ctx=o}
out.push(c.toDataURL('image/png').split(',')[1])}return out}"""
async def main():
    from pcc_rig.record import async_playwright, boot, adv
    async with async_playwright() as p:
        b, pg, errs = await boot(p); await adv(pg, 500)
        for cid, (o, fr) in CAST.items():
            for j, (face, pose, f) in enumerate(fr):
                for k, d in enumerate(await pg.evaluate(JS, {"o": o, "face": face, "pose": pose, "f": f, "n": 30})): open(f"{OUT}{cid}-{j}-{k:02d}.png", "wb").write(base64.b64decode(d))
        await b.close()
    from PIL import Image
    s = Image.new("RGBA", (420 * 5, 520 * 3), (120, 160, 200, 255))
    for r, c in enumerate(CAST):
        for j in range(5): s.alpha_composite(Image.open(f"{OUT}{c}-{j}-00.png").convert("RGBA"), (420 * j, 520 * r))
    s.resize((1050, 780)).convert("RGB").save("/tmp/rig/chars2.png")
asyncio.run(main())
