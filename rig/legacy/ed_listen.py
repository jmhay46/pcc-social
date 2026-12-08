import sys; sys.path.insert(0,'/tmp/work')
from vids import *
from PIL import ImageFilter
import random
PX='/home/claude/pcc-dev/public/jersey15.woff2'
G='/tmp/work/gaud/'
def load(p): return np.frombuffer(subprocess.check_output(['ffmpeg','-loglevel','error','-i',p,'-f','f32le','-ac','1','-ar',str(SR),'-']),np.float32).copy()
def nrm(x): return x/max(1e-6,np.abs(x).max())
U='/tmp/w3/blur/'
# stacking order: the ones Beta 2.1 answers land last, on top
ORDER=['6bbd2669','9524d076','9fba4e68','0e619453','e6e06627','d820c7d9','1ba049d4','a592c54e','21343cee','e153d5fb']
def card(fn):
    im=Image.open(U+fn+'-image.jpg').convert('RGB'); w=1000; im=im.resize((w,int(im.height*w/im.width)),Image.LANCZOS)
    pad=26; c=Image.new('RGBA',(im.width+2*pad,im.height+2*pad),(0,0,0,0)); m=Image.new('L',c.size,0)
    ImageDraw.Draw(m).rounded_rectangle([0,0,c.width-1,c.height-1],radius=34,fill=255)
    bgc=Image.new('RGBA',c.size,(255,255,255,255)); c.paste(bgc,(0,0),m); c.paste(im,(pad,pad))
    sh=Image.new('RGBA',(c.width+80,c.height+80),(0,0,0,0)); ms=Image.new('L',sh.size,0)
    ImageDraw.Draw(ms).rounded_rectangle([40,52,40+c.width,52+c.height],radius=34,fill=170); sh.putalpha(ms.filter(ImageFilter.GaussianBlur(18)))
    sh.paste(c,(40,40),c); return sh
CARDS=[card(f) for f in ORDER]
random.seed(4)
# land times (frames from the start of the stack), accelerating
T0=10; gaps=[12,11,10,9,8,7,7,6,6,5]; LAND=[]; t=T0
for g in gaps: LAND.append(t); t+=g
POS=[]
SLOTS=[180,1740,520,1400,860,1100,320]   # first eight spread top to bottom
for k,cd in enumerate(CARDS):
    cy=SLOTS[k]+random.randint(-40,40) if k<7 else [640,960,1280][k-7]
    POS.append((540+random.randint(-50,50), cy, random.uniform(-7,7) if k<7 else [-2.5,2,-1.5][k-7]))
STACK_END=LAND[-1]+34
# title-screen background, darkened and blurred
BG=Image.open('clips/ui_ex/f0000.jpg').convert('RGB').filter(ImageFilter.GaussianBlur(14)); BG=ImageEnhance.Brightness(BG).enhance(.32)
def ptxt(t,size,fill=(255,255,255),sh=10):
    f=ImageFont.truetype(PX,size); bb=f.getbbox(t); w,h=bb[2]-bb[0],bb[3]-bb[1]
    im=Image.new('RGBA',(w+sh+20,h+sh+20),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.text((10-bb[0]+sh,10-bb[1]+sh),t,font=f,fill=(20,18,28,255)); d.text((10-bb[0],10-bb[1]),t,font=f,fill=fill); return im
WE=ptxt('WE',230); LI=ptxt('LISTENED.',230,(242,205,85))
def pastec(im,o,cx,cy,s=1.0):
    if s!=1: o=o.resize((max(1,int(o.width*s)),max(1,int(o.height*s))),Image.BICUBIC)
    im.paste(o,(int(cx-o.width/2),int(cy-o.height/2)),o); return im
def pill(text,size=84,maxw=1000):
    f=ImageFont.truetype(PX,size); words=text.split(); lines=[]; cur=''
    for w in words:
        t=(cur+' '+w).strip()
        if f.getlength(t)+60>maxw and cur: lines.append(cur); cur=w
        else: cur=t
    lines.append(cur); pad=30; lh=int(size*1.05)
    bw=int(max(f.getlength(l) for l in lines)+2*pad); bh=lh*len(lines)+int(size*.45)
    im=Image.new('RGBA',(bw+12,bh+12),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rectangle([12,12,bw+11,bh+11],fill=(20,18,28,255)); d.rectangle([0,0,bw-1,bh-1],fill=(242,205,85,255)); d.rectangle([0,0,bw-1,bh-1],outline=(20,18,28,255),width=6)
    for i,l in enumerate(lines): d.text(((bw-f.getlength(l))/2,int(size*.12)+i*lh),l,font=f,fill=(20,18,28))
    return im
P_EX=pill('EXHIBITION MODE'); P_ED=pill('EDIT PLAYER NAMES'); P_6=pill('EASIER TO HIT BOUNDARIES'); P_V=pill('BETA 2.1 OUT NOW',58)
ENDC=Image.open('/tmp/work/trb/endc.png').convert('RGB')
# ---- timeline (frames)
INTRO=40                         # WE / LISTENED.
S_STACK=INTRO; N_STACK=STACK_END
S_V=S_STACK+N_STACK; N_V=22       # BETA 2.1 slam
# gameplay segments: (clip, a, b, speed, pill)
SEG=[('ui_ex',0,119,1.0,P_EX),('ui_ed',20,117,1.0,P_ED),('ui_ed',117,117.9,0.03,P_ED),('dM3x1_d0',3,3.97,0.022,P_6),('dM3x1_d0',4,8,1.0,P_6),('dM3x1_d0',62,98,1.0,P_6),('dM3x1_d0',98,187,1.15,P_6),('dM3x1_d0',187,230,1.0,P_6)]
GF=[]
for c,a,b,s,p in SEG:
    n=int((b-a)/s); GF+=[(c,a+k*s,p,len(GF)) for k in range(n)]
S_G=S_V+N_V; N_G=len(GF)
S_E=S_G+N_G; N_E=80
N=S_E+N_E
def stack_frame(k):
    im=BG.copy()
    for j,(cd,(cx,cy,rot)) in enumerate(zip(CARDS,POS)):
        dt=k-LAND[j]
        if dt<-5: break
        s=1.35-0.35*ease((dt+5)/5) if dt<0 else (1-0.03*math.sin(min(dt,6)/6*math.pi))
        o=cd.rotate(rot,resample=Image.BICUBIC,expand=True)
        a=min(1,(dt+6)/4)
        if a<1: o=o.copy(); o.putalpha(o.getchannel('A').point(lambda v:int(v*a)))
        pastec(im,o,cx,cy,s)
    if k>LAND[-1]+8: im=ImageEnhance.Brightness(im).enhance(1+0.6*ease((k-LAND[-1]-8)/26))
    return im
def draw(n):
    if n<INTRO:
        im=BG.copy(); pastec(im,WE,540,800,[1.5,1.2,1.05,1][min(n,3)])
        if n>=14: pastec(im,LI,540,1030,[1.5,1.2,1.05,1][min(n-14,3)])
        return im
    if n<S_V: return stack_frame(n-S_STACK)
    if n<S_G:
        k=n-S_V; im=Image.new('RGB',(W,H),(20,18,28)); pastec(im,ptxt('BETA 2.1',250,(242,205,85)),540,900,[1.6,1.25,1.06,1][min(k,3)])
        if k<3: im=Image.blend(im,Image.new('RGB',(W,H),'white'),.85*(1-k/3))
        return im
    if n<S_E:
        c,i,p,_=GF[n-S_G]; im=fr(c,int(i))
        k=n-S_G; first=[j for j,g in enumerate(GF) if g[2] is p][0]
        if p is not None: pastec(im,p,540,1620 if c.startswith('ui') else (1500 if i>=98 else 400),[1.25,1.08,1][min(k-first,2)])
        if k-first<3 and (k==0 or GF[k-1][0]!=c): im=Image.blend(im,Image.new('RGB',(W,H),'white'),.6*(1-(k-first)/3))
        return im
    k=n-S_E; im=ENDC.copy(); pastec(im,P_V,540,300,[1.3,1.1,1][min(k,2)])
    if k<3: im=Image.blend(im,Image.new('RGB',(W,H),'white'),.7*(1-k/3))
    return im
def gidx(c,i):  # output frame where clip c frame i is shown
    for k,g in enumerate(GF):
        if g[0]==c and g[1]>=i: return S_G+k
def aud():
    m=Mix(N); mus=nrm(load(G+'mus9.wav'))
    m.put(mus[:int((N-S_V)/30*SR)],S_V,.55,fin=.005,fout=.8)          # the drop on BETA 2.1
    m.put(mus[int(20*SR):int(20*SR)+int(S_V/30*SR)],0,.18,fin=.3,fout=.05)  # quiet bed under the comments
    th=nrm(load(G+'bat.wav'))
    for j,t in enumerate(LAND): m.put(th,S_STACK+t,.55+.03*j)
    for j in (0,14): m.put(th,j,.8)
    m.put(nrm(load(G+'stumps.wav')),S_V,.7)
    for c,i in [('dM3x1_d0',98)]:
        f=gidx(c,i)
        if f: m.put(th,f,.9)
    cheer=nrm(load(G+'cheer.wav')); six=nrm(load(G+'six.wav'))
    for c,i in [('dM3x1_d0',187)]:
        f=gidx(c,i); m.put(six,f,.8); m.put(cheer[:int(2.2*SR)],f,.5,fout=.6)
    m.put(nrm(load(G+'applause.wav'))[:int(N_E/30*SR)],S_E,.35,fin=.05,fout=.5)
    return m
if __name__=='__main__':
    print('N',N,N/30,'stack',S_STACK,S_V,'game',S_G,S_E)
    if sys.argv[1]=='test': sheet(N,draw,[10,30,S_STACK+40,S_STACK+90,S_STACK+120,S_STACK+N_STACK-5,S_V+6,S_G+30,S_G+90,S_G+150,gidx('dM3x1_d0',3)+10,gidx('dM3x1_d0',80),gidx('dM3x1_d0',150),gidx('dM3x1_d0',220),S_E+20,N-1],'sheet_l.png')
    else: render('20_we_listened_beta21_v4',N,draw,aud())
