import sys; sys.path.insert(0,'/tmp/work')
from vids import *
from PIL import ImageFilter
SRC='/tmp/cen/src.mp4'; PX='/home/claude/pcc-dev/public/jersey15.woff2'
def frames(t0,t1,step):
    """source frames (cropped to the game, 1080x1918) from t0 to t1, one every `step` seconds of source"""
    n=int(round((t1-t0)/step)); fps=1/step
    p=subprocess.Popen(['ffmpeg','-v','error','-ss',str(t0),'-t',str(t1-t0+.2),'-i',SRC,'-vf',f'fps={fps},crop=1180:2096:0:170','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    out=[]
    for k in range(n):
        b=p.stdout.read(1180*2096*3)
        if len(b)<1180*2096*3: break
        out.append((t0+k*step,Image.frombytes('RGB',(1180,2096),b)))
    p.kill(); return out
NEWNAME='P. Legend'
NF=ImageFont.truetype(PX,54)
def hide(t,im):
    a=np.asarray(im).astype(int)
    r=a[212:276]
    yel=(r[:,:,0]>150)&(r[:,:,1]>110)&(r[:,:,2]<120)
    cols=np.where(yel[3:60].any(0))[0]
    if len(cols)>20:
        gaps=[(cols[i],cols[i+1]) for i in range(len(cols)-1) if cols[i+1]-cols[i]>6]
        left=cols[0]<300
        if left and gaps: x0=gaps[0][1]; gaps=gaps[1:]
        else: x0=cols[0]
        big=[g for g in gaps if g[0]>x0+95 and g[1]-g[0]>=14]
        if big:
            ne,ds=big[0]                         # name end, digits start
            ys=np.where(yel.any(1))[0]; ytop=212+ys.min()
            px=a[212:276][yel]; col=tuple(int(v) for v in np.median(px[px[:,0]>200],0)) if (px[:,0]>200).any() else (242,205,85)
            bg=tuple(int(v) for v in a[214, ne+4])
            nw=NF.getlength(NEWNAME); bb=NF.getbbox(NEWNAME)
            d=ImageDraw.Draw(im)
            if left:
                shift=int(x0+nw+(ds-ne)-ds)
                blk=im.crop((ds,212,ds+300,276))
                d.rectangle([x0-2,212,ds+300+max(shift,0),275],fill=bg)
                im.paste(blk,(ds+shift,212))
                d.text((x0,ytop-bb[1]),NEWNAME,font=NF,fill=col)
            else:
                d.rectangle([x0-2,212,ne+2,275],fill=bg)
                d.text((ne-nw+8,ytop-bb[1]),NEWNAME,font=NF,fill=col)
    if 254.5<=t<=262:
        a=np.asarray(im).copy(); r=a[405:476,290:890].astype(int); lum=r.mean(2)
        m=(lum<150); r[m]=[26,25,38]; a[405:476,290:890]=r.astype(np.uint8); im=Image.fromarray(a)
    return im
def fit(im):
    im=im.resize((1080,1918),Image.LANCZOS); c=Image.new('RGB',(W,H),(23,22,33)); c.paste(im,(0,1)); return c
def pill(text,size=78,maxw=1000,fg=(20,18,28),bg=(242,205,85)):
    f=ImageFont.truetype(PX,size); words=text.split(); lines=[]; cur=''
    for w in words:
        t=(cur+' '+w).strip()
        if f.getlength(t)+60>maxw and cur: lines.append(cur); cur=w
        else: cur=t
    lines.append(cur); pad=30; lh=int(size*1.05)
    bw=int(max(f.getlength(l) for l in lines)+2*pad); bh=lh*len(lines)+int(size*.45)
    im=Image.new('RGBA',(bw+12,bh+12),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rectangle([12,12,bw+11,bh+11],fill=(20,18,28,255)); d.rectangle([0,0,bw-1,bh-1],fill=bg+(255,)); d.rectangle([0,0,bw-1,bh-1],outline=(20,18,28,255),width=6)
    for i,l in enumerate(lines): d.text(((bw-f.getlength(l))/2,int(size*.12)+i*lh),l,font=f,fill=fg)
    return im
def pastec(im,o,cx,cy,s=1.0):
    if s!=1: o=o.resize((max(1,int(o.width*s)),max(1,int(o.height*s))),Image.BICUBIC)
    im.paste(o,(int(cx-o.width/2),int(cy-o.height/2)),o); return im
SHOTS=[17.0,60.0,102.25,136.5,177.5,221.25]
SEGS=[('hook',255.6,258.6,1/30)]+[('m%d'%i,t-3.2,t+0.6,2/30) for i,t in enumerate(SHOTS)]+[('last',252.0,259.0,1/30)]
CAP1=pill('100 OFF 30 BALLS',96); CAP2=pill('CAN YOU SCORE A CENTURY FASTER?',70)
END1=pill('CAN YOU DO BETTER?',96); END2=pill('COMMENT YOUR FASTEST 100',62,bg=(255,255,255))
F=[]; os.makedirs('/tmp/cen/fr',exist_ok=True)
import pickle
if os.path.exists('/tmp/cen/fr/F.pkl'): F=pickle.load(open('/tmp/cen/fr/F.pkl','rb'))
else:
    for nm,a,b,st in SEGS:
        n=int(round((b-a)/st)); p=subprocess.Popen(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a+.2),'-i',SRC,'-vf',f'fps={1/st},crop=1180:2096:0:170','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
        for k in range(n):
            bb=p.stdout.read(1180*2096*3)
            if len(bb)<1180*2096*3: break
            t=a+k*st; path=f'/tmp/cen/fr/{len(F):05d}.jpg'
            fit(hide(t,Image.frombytes('RGB',(1180,2096),bb))).save(path,quality=92); F.append((nm,t,path))
        p.kill()
    pickle.dump(F,open('/tmp/cen/fr/F.pkl','wb'))
NE=80; N=len(F)+NE
starts={}
for k,(nm,t,_) in enumerate(F): starts.setdefault(nm,k)
print('frames',len(F),starts,N/30)
LASTIM=None
def draw(n):
    global LASTIM
    if n>=len(F):
        k=n-len(F); im=Image.open(F[-1][2]).convert('RGB')
        im=ImageEnhance.Brightness(im).enhance(1-.45*ease(k/12))
        if k>=6: pastec(im,END1,540,1150,[1.5,1.2,1.05,1][min(k-6,3)])
        if k>=22: pastec(im,END2,540,1340,[1.4,1.15,1.03,1][min(k-22,3)])
        return im
    nm,t,path=F[n]; im=Image.open(path).convert('RGB'); k=n-starts[nm]
    if nm=='hook':
        pastec(im,CAP1,540,1180,[1.4,1.15,1.03,1][min(k,3)])
        if k>=8: pastec(im,CAP2,540,1380,[1.4,1.15,1.03,1][min(k-8,3)])
    elif k<2: im=Image.blend(im,Image.new('RGB',(W,H),'white'),.45*(1-k/2))
    return im
def aud():
    m=Mix(N)
    src=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',SRC,'-f','f32le','-ac','1','-ar',str(SR),'-']),np.float32).copy()
    def sl(a,b): return src[int(a*SR):int(b*SR)]
    m.put(sl(255.6,258.6),0,.8,fin=.01,fout=.05)
    mus=np.frombuffer(subprocess.check_output(['ffmpeg','-loglevel','error','-i','/tmp/work/gaud/mus9.wav','-f','f32le','-ac','1','-ar',str(SR),'-']),np.float32).copy(); mus/=np.abs(mus).max()
    s1=starts['last']; L=int(N/30*SR); mm=np.resize(mus,L).copy()
    env=np.full(L,.55); a1=int(s1/30*SR); b1=int(len(F)/30*SR); r=int(.4*SR)
    env[a1:b1]=.32; env[a1:a1+r]=np.linspace(.55,.32,r); env[b1:b1+r]=np.linspace(.32,.6,r); env[b1+r:]=.6
    env[-int(1.2*SR):]*=np.linspace(1,0,int(1.2*SR))
    m.put(mm*env/.55,0,.55,fin=.005,fout=.01)
    for i,t in enumerate(SHOTS): m.put(sl(t-3.2,t+.6)[::2].copy(),starts['m%d'%i],.6,fin=.01,fout=.03)
    m.put(sl(252.0,259.0),s1,1.0,fin=.05,fout=.05)
    m.put(sl(258.0,260.6),len(F),.6,fin=.02,fout=.6)
    return m
if __name__=='__main__':
    if sys.argv[1]=='test':
        L=len(F); sheet(N,draw,[5,40,starts['m0']+5,starts['m0']+40,starts['m2']+30,starts['m5']+50,starts['last']+40,starts['last']+120,starts['last']+200,L+10,N-1],'/tmp/cen/sheet.png')
    else: render('21_century_off_30_balls_v2',N,draw,aud())
