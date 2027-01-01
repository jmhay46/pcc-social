import asyncio, sys, json, re, time
sys.path.insert(0,'/home/claude/jmhay46/pcc-social/rig')
from pcc_rig import scene as S
from pcc_rig.scene import *
WATCH="()=>{window.__notes=[];if(window.__nw)return;window.__nw=setInterval(()=>{try{const n=game&&game.FD&&game.FD.note;if(n&&window.__notes[window.__notes.length-1]!==n)window.__notes.push(n)}catch(e){}},3)}"
async def main(tag, spec, pat, swing, leads, maxn=70, stop=2):
    sc=parse_spec(spec); t0=time.time(); found=[]
    async with async_playwright() as p:
        pages=[await Page(p).open(1) for _ in range(2)]
        q=[(n,ld) for n in range(maxn) for ld in leads]
        async def w(pg):
            while q and len(found)<stop:
                n,ld=q.pop(0); bb={"swing":swing,"lead":ld}
                await pg.pg.evaluate(WATCH)
                rr=await pg.run(sc,1,{0:n},[bb],0)
                await pg.pg.evaluate("()=>{window.__notes=window.__notes||[]}")
                r=rr[-1][0] if rr else None
                # notes captured during this ball only: WATCH resets at start but scene warm may add; fine
                notes=await pg.pg.evaluate("()=>window.__notes")
                s=summary(r); hit=[x for x in notes if re.search(pat,x)]
                print(tag,n,ld,s,notes[-3:],'<== FOUND' if hit else '',int(time.time()-t0),flush=True)
                if hit: found.append({"n":n,"lead":ld,"notes":notes,"sum":s})
        await asyncio.gather(*(w(pg) for pg in pages))
        for pg in pages: await pg.close()
    json.dump(found,open(f'found_{tag}.json','w'))
SPEC={"id":"v22f","fmt":"T20","bat":"ENG","bowl":"IND","score":"62/2","overs":"8.3","target":0,"you":{"pos":3,"runs":24,"balls":17},"partner":{"runs":18,"balls":15},"bowler":"pace"}
if __name__=="__main__" and sys.argv[1]=='catch': asyncio.run(main('catch',SPEC,r'Diving catch|Leaping catch at|Relay catch','loft',[0.12,0.15,0.18]))
elif __name__=="__main__": asyncio.run(main('save',dict(SPEC,id='v22s',bat='SA',bowl='WI',bowler='spin'),r'Saved on the rope|Slides in|palms it back|Great stop|flicks it','drive',[0.14,0.17,0.2]))
