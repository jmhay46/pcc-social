import sys, json; sys.path.insert(0,'/tmp/work')
from vids import *
PX='/home/claude/pcc-dev/public/jersey15.woff2'
src=open('/tmp/w3/ed_listen.py').read(); exec(src[src.index("def ptxt"):src.index("WE=ptxt")]); exec(src[src.index("def pastec"):src.index("P_EX=")]); exec(src[src.index("def pill("):src.index("P_EX=")])
G='/tmp/work/gaud/'; GOLD=(242,205,85); BLUE=(110,210,255)
# (clip, frames for the shot, pitch lead-in, result hold, caption, popup)
SH=[('bat','cC_b1',90,18,22,'WATCH THIS','+6'),
    ('raw','story12',[22+k for k in range(22)]+[122+k*1.0 for k in range(68)],'LIVE THE STORY',None),
    ('raw','kit1',[24+k*2.5 for k in range(66)]+[236+k for k in range(24)],'UNLOCK KIT',None),
    ('bat','cB_b1',90,16,18,'HIT IT 360°','+4'),
    ('raw','bowlA_0',[6+k for k in range(90)],'THEN BOWL',None),
    ('bat','dM3x1_d4',90,18,24,'CLEAR THE ROPE','+6')]
F=[];ST=[];EV=[];XS=[]
for si,sh in enumerate(SH):
    ST.append(len(F)); o=len(F)
    if sh[0]=='raw':
        F+=[(si,sh[1],i,1) for i in sh[2]]; EV.append((None,None,None,si)); XS.append((sh[1],o)); continue
    _,c,n,lead,hold,cap,pop=sh
    m=json.load(open(f'clips/{c}/meta.json'))
    f0=[i for i,x in enumerate(m) if x and x[0]=='field'][0]; r=[i for i,x in enumerate(m) if x and x[1]][0]
    hold=min(hold,len(m)-1-r); fl=n-lead-hold; sp=(r-f0)/fl
    F+=[(si,c,f0-lead+k,1) for k in range(lead)]+[(si,c,f0+k*sp,1) for k in range(fl)]+[(si,c,r+k,1) for k in range(hold)]
    EV.append((o+lead,o+lead+fl,pop,si)); print(c,'speed',round(sp,2))
EC=len(F); N=600
CAPS=[pill(x[-2],84) for x in SH]
POP={'+6':ptxt('+6',260,GOLD,16),'+4':ptxt('+4',260,BLUE,16)}
ENDC=Image.open('/tmp/work/trb/endc.png').convert('RGB')
def Zm(im,z,cx=540,cy=880):
    if z<=1.001: return im
    w,h=W/z,H/z; x=min(max(cx-w/2,0),W-w); y=min(max(cy-h/2,0),H-h)
    return im.resize((W,H),Image.BICUBIC,box=(x,y,x+w,y+h))
def base(n):
    if n>=EC: return ENDC.copy()
    si,c,i,z=F[n]; im=Zm(fr(c,int(i)).convert('RGB'),z); k=n-ST[si]
    pastec(im,CAPS[si],540,{1:1650,2:1600}.get(si,1390),[1.3,1.12,1.03,1][min(k,3)])
    hit,res,pop,_=EV[si]
    if pop and 0<=n-res<26: d=n-res; pastec(im,POP[pop],540,1130-int(d*2.5),[1.7,1.35,1.12,1.0][min(d,3)])
    return im
# pixel-block wipe: 90px blocks flip from the old shot to the new one along a diagonal
BS=90; GX=W//BS; GY=H//BS+1; rng=np.random.default_rng(3)
ORD=np.array([[ (x+y)/(GX+GY-2)*0.75+rng.uniform(0,.25) for x in range(GX)] for y in range(GY)])
TW=10
def draw(n):
    cuts=ST[1:]+[EC]
    for c in cuts:
        if c-TW//2<=n<c+TW//2:
            t=(n-(c-TW//2)+1)/TW; A=base(min(n,c-1)); Bm=base(max(n,c)); d=ImageDraw.Draw(A)
            for y in range(GY):
                for x in range(GX):
                    o=ORD[y][x]
                    if o<t: A.paste(Bm.crop((x*BS,y*BS,x*BS+BS,y*BS+BS)),(x*BS,y*BS))
                    elif o<t+.12: d.rectangle([x*BS,y*BS,x*BS+BS-1,y*BS+BS-1],fill=GOLD if (x+y)%2 else (201,60,50))
            return A
    return base(n)
def ld(p): x=np.frombuffer(subprocess.check_output(['ffmpeg','-loglevel','error','-i',p,'-f','f32le','-ac','1','-ar',str(SR),'-']),np.float32).copy(); return x/np.abs(x).max()
def aud():
    m=Mix(N); mus=ld('/tmp/mus/chip160.wav')[:int(N/30*SR)]; mus[-int(.6*SR):]*=np.linspace(1,0,int(.6*SR))
    m.put(mus,0,.62,fin=.002,fout=.01)
    bat=ld(G+'bat.wav'); six=ld(G+'six.wav'); ch=ld(G+'cheer.wav'); ooh=ld(G+'ooh.wav')
    m.put(ch[:int(1.0*SR)],ST[2]+66,.4,fout=.5); m.put(six,ST[2]+66,.4)
    m.put(ld(G+'stumps.wav'),ST[4]+58,.6)
    for hit,res,pop,si in EV:
        if hit is None: continue
        m.put(bat,hit,.85)
        if pop=='+6': m.put(six,res,.6); m.put(ch[:int(1.3*SR)],res,.4,fout=.5)
        elif pop=='+4': m.put(ch[:int(1.0*SR)],res,.3,fout=.5)
        else: m.put(ooh[:int(1.2*SR)],res,.5,fout=.4)
    m.put(ch[:int((N-EC)/30*SR)],EC,.35,fin=.05,fout=.8)
    return m
if __name__=='__main__':
    print(EC,ST)
    if sys.argv[1]=='test': sheet(N,draw,[5,60,92,100,130,178,185,230,262,275,330,362,400,440,455,500,541,580],'/tmp/w3/sheet_tr5.png')
    else: render('23_trailer_pixel_v2',N,draw,aud())
