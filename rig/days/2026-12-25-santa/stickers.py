# Santa-suit stickers of the story cast, drawn by the game's own drawChar() (dev build) with Christmas colours,
# then a pixel Santa hat painted on in the edit (Michael, 25 Dec: draw the hats on, not a real cosmetic).
import sys, os, asyncio, base64; sys.path.insert(0, "/home/claude/pcc-social/rig")
from PIL import Image, ImageDraw
OUT = "/tmp/rig/santa/"
RED, DRED, WHITE = "#c8202e", "#8e1420", "#f4f1ea"
CAST = {  # id: overrides (Greg is Santa: white hair and beard)
 "greg": {"shirt": RED, "pants": RED, "cap": None, "hair": "#eeeeee", "beard": 1, "apron": None, "face": "laugh"},
 "lachy": {"shirt": RED, "pants": "#2e3a56", "stripe": WHITE, "face": "laugh"},
 "you": {"shirt": RED, "pants": "#3b3748", "face": "happy"},
 "kim": {"shirt": RED, "pants": "#e8e4d0", "sunhat": None, "face": "happy"},
 "mum": {"shirt": RED, "pants": "#e8e4d0", "face": "happy"},
}
JS = """(a)=>{const c=document.createElement('canvas');c.width=360;c.height=460;const e=c.getContext('2d');e.imageSmoothingEnabled=false;
const ch=Object.assign({},CHARS[a.id],a.o);for(const k in ch)if(ch[k]===null)delete ch[k];
const o=ctx;ctx=e;try{drawChar(ch,180,450,a.sc,{t:0,pose:'cheer',face:a.face})}finally{ctx=o}
return c.toDataURL('image/png').split(',')[1]}"""
async def render():
    from pcc_rig.record import async_playwright, boot, adv
    os.makedirs(OUT, exist_ok=True)
    async with async_playwright() as p:
        b, pg, errs = await boot(p); await adv(pg, 500)
        for cid, o in CAST.items():
            o = dict(o); face = o.pop("face")
            d = await pg.evaluate(JS, {"id": cid, "o": o, "face": face, "sc": 5})
            open(f"{OUT}{cid}-raw.png", "wb").write(base64.b64decode(d))
        await b.close()
def hat(cid, px=5):
    im = Image.open(f"{OUT}{cid}-raw.png").convert("RGBA"); a = im.split()[-1]
    bb = a.getbbox(); top = bb[1]
    # head width from the first rows of the figure (arms are raised in 'cheer', so take the middle columns)
    cx = (bb[0] + bb[2]) // 2; row = top + 3 * px
    xs = [x for x in range(bb[0], bb[2]) if a.getpixel((x, row)) > 0 and abs(x - cx) < 70]
    l, r = min(xs), max(xs); w = r - l
    can = Image.new("RGBA", (im.width, im.height + 140), (0, 0, 0, 0)); can.alpha_composite(im, (0, 140)); top += 140
    D = ImageDraw.Draw(can); q = lambda v: int(round(v / px)) * px
    bl, br = q(l - px), q(r + px); bt = q(top + px)                        # white fur brim over the top of the head
    # red cone, stepped like pixel art, flopping to the right
    h = q(w * 0.95); steps = h // px
    for k in range(steps):
        f = k / steps; half = (br - bl) / 2 * (1 - f * 0.85)
        mid = (bl + br) / 2 + f * f * w * 0.55
        D.rectangle([q(mid - half), bt - (k + 1) * px, q(mid + half) - 1, bt - k * px - 1], fill=RED)
        D.rectangle([q(mid + half) - px, bt - (k + 1) * px, q(mid + half) - 1, bt - k * px - 1], fill=DRED)
    D.rectangle([bl, bt, br - 1, bt + 3 * px - 1], fill=WHITE)
    D.rectangle([bl, bt + 2 * px, br - 1, bt + 3 * px - 1], fill="#d8d2c6")
    tipx = q((bl + br) / 2 + w * 0.55); tipy = bt - steps * px
    D.rectangle([tipx - 2 * px, tipy - 2 * px, tipx + 2 * px - 1, tipy + 2 * px - 1], fill=WHITE)
    can = can.crop(can.getbbox()); can.save(f"{OUT}{cid}.png"); return can
if __name__ == "__main__":
    asyncio.run(render())
    ims = [hat(c) for c in CAST]
    W = sum(i.width for i in ims) + 40 * len(ims); H = max(i.height for i in ims)
    sheet = Image.new("RGBA", (W, H + 40), (120, 160, 200, 255)); x = 20
    for i in ims: sheet.alpha_composite(i, (x, H - i.height + 20)); x += i.width + 40
    sheet.save("/tmp/rig/santa/sheet.png"); print("ok", [i.size for i in ims])
