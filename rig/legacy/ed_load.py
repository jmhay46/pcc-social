from fx import *
ST5=sys.argv[2]
STG=[('BACKYARD','st1_cut',20,150,'st1_b4'),('CLUB CRICKET','st5_cut',30,200,ST5),('STATE','st12_cut',30,130,'st12_b3'),('AUSTRALIA','st22_cut',150,290,'st22_b0')]
T=[]; EV=[]; CUTS=[]
for si,(nm,cut,ft,fs,sh) in enumerate(STG):
    if si: CUTS.append(len(T))
    T+=[(si,cut,ft+k) for k in range(14)]+[(si,cut,fs+k) for k in range(20)]
    fr_,hit,res,sp=shot(sh,96,14,18); o=len(T); T+=[(si,sh,f) for f in fr_]; EV.append((o+hit,o+res)); print(nm,sh,round(sp,2))
EC=len(T); NE=66; N=EC+NE; CUTS.append(EC); TW=10
ENDC=Image.open('/tmp/work/trb/endc.png').convert('RGB'); ASK=pill('WHAT % ARE YOU AT?',84); HK=pill('0% TO 100%',96)
NAMES=[pill(s[0],84) for s in STG]; F2=ImageFont.truetype(PX,54)
def bar(im,pct):
    d=ImageDraw.Draw(im); x0,y0,x1,y1=90,1780,990,1870
    d.rectangle([x0+10,y0+10,x1+10,y1+10],fill=(20,18,28)); d.rectangle([x0,y0,x1,y1],fill=(20,18,28)); d.rectangle([x0,y0,x1,y1],outline=GOLD,width=6)
    n=20; w=(x1-x0-28)/n; on=int(round(pct/100*n))
    for k in range(n):
        c=GOLD if k<on else (60,58,72)
        d.rectangle([x0+14+k*w+3,y0+16,x0+14+(k+1)*w-3,y1-16],fill=c)
    t='CAREER LOADING  %d%%'%pct if pct<100 else 'CAREER LOADED  100%'
    tw=F2.getlength(t); d.rectangle([540-tw/2-18,y0+12,540+tw/2+18,y1-12],fill=(20,18,28)); d.text((540-tw/2,y0+14),t,font=F2,fill=WHITE)
def base(n):
    if n>=EC:
        im=ENDC.copy(); pastec(im,ASK,540,1640,[1.3,1.12,1.03,1][min(n-EC,3)]); return im
    si,c,f=T[n]; im=fr(c,int(f)).convert('RGB'); st=CUTS[si-1] if si else 0
    pastec(im,NAMES[si],540,1690,[1.3,1.12,1.03,1][min(n-st,3)])
    if n<45: pastec(im,HK,540,330,[1.3,1.12,1.03,1][min(n,3)])
    bar(im,min(100,int(n/(EV[-1][1])*100)))
    return im
def draw(n):
    for c in CUTS:
        if c-TW//2<=n<c+TW//2: return wipe(base(min(n,c-1)),base(max(n,c)),(n-(c-TW//2)+1)/TW)
    return base(n)
def aud():
    m=music(N); ch=ld(G+'cheer.wav'); bat=ld(G+'bat.wav')
    for hit,res in EV: m.put(bat,hit,.85); m.put(ch[:int(1.0*SR)],res,.32,fout=.5)
    m.put(ld(G+'six.wav'),EV[-1][1],.5); m.put(ch[:int(NE/30*SR)],EC,.35,fin=.05,fout=.8)
    return m
if __name__=='__main__':
    print(N,N/30,CUTS)
    if sys.argv[1]=='test': sheet(N,draw,[3,20,60,120,135,150,200,250,262,300,340,380,390,420,470,505,520,N-5],'/tmp/w3/sheet_load.png')
    else: render('25_zero_to_100_career',N,draw,aud())
