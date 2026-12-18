from fx import *
TAIL=sys.argv[2] if len(sys.argv)>2 else None
def P(t,s=74,bg=GOLD): return pill(t,s,bg=bg)
HOOK1=P('I SIMMED THE PERTH TEST',84); HOOK2=P('AUSTRALIA v NEW ZEALAND · STARTS WEDNESDAY',46,WHITE)
# timeline entries: (clip, frame, [(pill, y)], scene id)
T=[]
for k in range(90): T.append(('sim_setup',k*1.5,[(HOOK1,1740),(HOOK2,1850)],0))
def y2f(y): return 45+y/10
STOPS=[(200,48,['NZ PILE ON 507','LATHBURY 168 · LYALL 5/129']),(870,48,['AUSTRALIA ALL OUT 329','HEALD 105 · STILL 178 BEHIND']),
       (1520,44,['NZ SET AUSTRALIA 337','158/2 SECOND TIME ROUND']),(2070,50,['AUSTRALIA CHASE IT DOWN','337/5 · LABOUCHARD 91 · GREENWAY 86*'])]
prev=None
for si,(y,n,(a,b)) in enumerate(STOPS):
    f=y2f(y); pa=P(a,80); pb=P(b,46,WHITE)
    if prev is not None:
        for k in range(8): T.append(('sim_res',prev+(f-prev)*ease((k+1)/9),[],1))
    for k in range(n): T.append(('sim_res',f,[(pa,1560),(pb,1680)],1))
    prev=f
REV1=P('THE GAME SAYS: AUSTRALIA BY 5 WICKETS',70); REV2=P('WHO WINS THE REAL ONE? COMMENT',62,WHITE)
r0=len(T)
for k in range(84): T.append(('sim_res',320,[(REV1,1080)]+([(REV2,1250)] if k>=20 else []),2))
t0=len(T); HIT=RES=None
if TAIL:
    fs,HIT,RES,sp=shot(TAIL,96,20,26); TP1=P('OR PLAY IT YOURSELF',84); TP2=P('FREE · PIXELCRICKETCLUB.COM',50,WHITE)
    for f in fs: T.append((TAIL,f,[(TP1,1300),(TP2,1420)],3))
N=len(T); CUTS=[90,r0]+([t0] if TAIL else []); TW=10
def base(n):
    c,f,ps,sc=T[n]; im=fr(c,int(f)).convert('RGB')
    first=min(q for q in range(N) if T[q][3]==sc and [id(p) for p,_ in T[q][2]][:1]==[id(p) for p,_ in ps][:1]) if ps else n
    for j,(p,y) in enumerate(ps):
        k=n-first-(20 if (sc==2 and j==1) else 0)
        pastec(im,p,540,y,[1.3,1.12,1.03,1][min(max(k,0),3)])
    return im
def draw(n):
    for c in CUTS:
        if c-TW//2<=n<c+TW//2: return wipe(base(min(n,c-1)),base(max(n,c)),(n-(c-TW//2)+1)/TW)
    return base(n)
def aud():
    m=music(N); ch=ld(G+'cheer.wav'); ck=ld(G+'bat.wav')
    for q in range(1,N):
        if T[q][2] and T[q-1][3]==1 and T[q][3]==1 and not T[q-1][2]: m.put(ck,q,.35)
    m.put(ld(G+'six.wav'),r0,.6); m.put(ch[:int(2.2*SR)],r0,.45,fout=.8)
    if TAIL: m.put(ck,t0+HIT,.85); m.put(ch[:int(1.2*SR)],t0+RES,.4,fout=.5)
    return m
if __name__=='__main__':
    print(N,N/30,CUTS)
    if sys.argv[1]=='test': sheet(N,draw,[5,45,88,92,120,142,150,200,255,300,r0-3,r0+2,r0+40,N-60,N-30,N-1],'/tmp/w3/sheet_sim.png')
    else: render('24_simmed_the_perth_test',N,draw,aud())
