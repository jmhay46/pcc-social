import asyncio, sys, json
sys.path.insert(0,'/home/claude/jmhay46/pcc-social/rig')
from pcc_rig.scene import *
import fsearch as F
async def one(name, spec, n, swing, lead, hold=90):
    sc=parse_spec(spec)
    async with async_playwright() as p:
        pg=await Page(p,fast=False).open(1)
        await pg.pg.evaluate(F.WATCH)
        out=await pg.run(sc,1,{0:n},[{"swing":swing,"lead":lead,"hold":hold}],0,[name])
        print(name, summary(out[-1][0]), await pg.pg.evaluate("()=>window.__notes"), flush=True)
        await pg.close()
S1=F.SPEC; S2=dict(F.SPEC,id='v22s',bat='SA',bowl='WI',bowler='spin')
S3=dict(F.SPEC,id='v22c2',bat='IND',bowl='ENG',bowler='spin',score='121/3',overs='14.2')
J={'six':('g_six',S1,4,'loft',0.15),'stop':('g_stop',S2,3,'drive',0.2),'stop2':('g_stop2',S2,12,'drive',0.17)}
for a in sys.argv[1:]:
    if a in J: asyncio.run(one(*J[a]))
    else:
        nm,n,ld=a.split(','); asyncio.run(one(nm,S3,int(n),'loft',float(ld),hold=110))
