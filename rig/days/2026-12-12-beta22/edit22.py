import sys, json, os, math
sys.path.insert(0,'/home/claude/jmhay46/pcc-social/rig')
from pcc_rig import edit as E, style as ST, music as MU
from pcc_rig.endcard import EndCard
from PIL import Image, ImageDraw
W,H=E.W,E.H; S=2.5
FIELD=json.load(open('field.json')) if os.path.exists('field.json') else None
def J(c): return json.load(open(f'/tmp/rig/clips/{c}/meta.json'))
tj=J('ui_jri7'); tt=J('ui_tour')
# ---- timeline: list of sections, each = dict(frames=[(clip,i)...], texts=[(k0,k1,overlay,cy)], taps=[(k,(x,y))], zoom=fn)
def P(t,size=92,bg=E.GOLD): return E.pill(t,size,bg=bg)
CREAM=(250,246,232)
secs=[]
# A hook: the six
a=ST.ramp('g_six',167,279,84)
secs.append(dict(name='hook',fr=a,tx=[(0,84,P('BETA 2.2 IS HERE',104),1250),(8,84,E.caption('The Summer Update',60),1400)]))
# B tour
b1=E.seq('ui_tour',14,34); b2=E.seq('ui_tour',38,102,1.6); b3=E.seq('ui_tour',104,156,1.15); b4=E.seq('ui_tour',158,210,1.05)
n1,n2,n3=len(b1),len(b1)+len(b2),len(b1)+len(b2)+len(b3); nb=n3+len(b4)
secs.append(dict(name='tour',fr=b1+b2+b3+b4,
  tx=[(0,n1,P('NEW: TOUR MODE',100),1200),(n1,n2,P('AUSTRALIA V NEW ZEALAND',76),560),
      (n2,n3,P('15 DAILY MISSIONS',92),1150),(n3,nb,P('WIN TOUR ONLY KIT',92),1262)],
  taps=[(tt['tap_tour'][0]-14,tt['tap_tour'][1])]))
# C jump right in
c1=E.seq('ui_jri7',8,20); c2=E.seq('ui_jri7',24,92,1.5); c3=E.seq('ui_jri7',93,140,1.5); c4=ST.ramp('ui_jri7_b1',52,178,66)
m1,m2,m3=len(c1),len(c1)+len(c2),len(c1)+len(c2)+len(c3); nc=m3+len(c4)
secs.append(dict(name='jri',fr=c1+c2+c3+c4,
  tx=[(0,m3,P('JUMP RIGHT IN',104),1130),(m1,m2,E.caption('Got 5 minutes?',60),1285),(m2,m3,E.caption('Straight into a run chase',58),1285),
      (m3,nc,P('JUMP RIGHT IN',104),1250),(m3,nc,E.caption('Chase it down',60),1400)],
  taps=[(tj['tap_jri'][0]-8,tj['tap_jri'][1])]))
# D fielding
d1=ST.ramp('g_slide',186,312,62); d2=ST.ramp('g_catch',186,268,64)
secs.append(dict(name='slide',fr=d1,zoom=lambda k:(1+0.45*E.ease(k/14),708,955),
  tx=[(0,len(d1),P('FIELDING OVERHAUL',92),300),(6,len(d1),E.caption('Sliding saves on the rope',56),1410)]))
secs.append(dict(name='catch',fr=d2,zoom=lambda k:(1.45,708,955),
  tx=[(0,len(d2),P('FIELDING OVERHAUL',92),300),(0,len(d2),E.caption('Fielders call for the catch',56),1410)]))
# E quick flashes
e1=E.seq('ui_stats',4,49); e2=E.seq('ui_fld',22,64)
secs.append(dict(name='stats',fr=e1,tx=[(0,len(e1),P('YOUR STATS',104),1400)]))
secs.append(dict(name='fld',fr=e2,tx=[(0,len(e2),P('CUSTOM FIELDS',104),1040)]))
END=84
card=EndCard(cta='The Summer Tour starts 13 December')
# ---- flatten
TR=8
starts=[];n=0
for s in secs: starts.append(n); n+=len(s['fr'])
N=n+END
def ring(im,x,y,k):
    d=ImageDraw.Draw(im,'RGBA'); r=36+k*7
    d.ellipse([x-r,y-r,x+r,y+r],outline=(255,255,255,max(0,230-k*40)),width=10)
    d.ellipse([x-22,y-22,x+22,y+22],fill=(255,255,255,200))
    return im
def sec_frame(si,k):
    s=secs[si]; k=max(0,min(k,len(s['fr'])-1)); c,i=s['fr'][k]
    im=E.fr(c,i)
    if s.get('zoom'):
        z,cx,cy=s['zoom'](k); im=E.zoom(im,z,cx,cy)
    for tk,(tx,ty) in s.get('taps',[]):
        if tk-5<=k<=tk+3: ring(im,tx*S,ty*S,max(0,k-tk+2))
    for k0,k1,ov,cy in s.get('tx',[]):
        if k0<=k<k1: E.paste(im,ov,W/2,cy,E.pop(k-k0))
    return im
def draw(i):
    if i>=n:
        k=i-n; im=card.frame(k)
        if k<TR: im=ST.pixel(sec_frame(len(secs)-1,len(secs[-1]['fr'])-1),im,(k+1)/TR)
        return im
    si=max(j for j in range(len(secs)) if starts[j]<=i); k=i-starts[si]
    im=sec_frame(si,k)
    if si>0 and k<TR and secs[si]['name'] not in ():
        prev=sec_frame(si-1,len(secs[si-1]['fr'])-1)
        im=ST.pixel(prev,im,(k+1)/TR)
    return im
if __name__=='__main__':
    print('N',N,N/30,[ (s['name'],st,len(s['fr'])) for s,st in zip(secs,starts)])
    if sys.argv[1]=='sheet':
        picks=[]
        for s,st in zip(secs,starts):
            L=len(s['fr']); picks+= [st+2, st+L//3, st+2*L//3, st+L-2]
        picks+= [n+10,n+40,n+80]
        E.sheet(N,draw,picks[:18],'out/sheetA.png'); E.sheet(N,draw,picks[18:],'out/sheetB.png')
    else:
        mix=E.Mix(N)
        tr=json.load(open('track.json')) if os.path.exists('track.json') else None
        if not tr:
            path,info=MU.pick('beta-2-2-showcase','fast'); tr={'path':path,'info':info}; json.dump(tr,open('track.json','w'))
        E.music_bed(mix,tr['path'],N,vol=0.6)
        def sf(nm,at,g):
            p=MU.sfx(nm)
            if os.path.exists(p): mix.put(E.load_wav(p),at,g)
        hk=next(k for k,(c,i) in enumerate(secs[0]['fr']) if i>=175); sf('bat',hk,0.5)
        six=next(k for k,(c,i) in enumerate(secs[0]['fr']) if i>=259); sf('six',six,0.3); sf('cheer',six,0.3)
        jb=starts[2]+m3+next(k for k,(c,i) in enumerate(c4) if i>=79); sf('bat',jb,0.5)
        j6=starts[2]+m3+next(k for k,(c,i) in enumerate(c4) if i>=160); sf('six',j6,0.25); sf('cheer',j6,0.25)
        sf('applause',starts[3]+40,0.3); sf('cheer',starts[4]+next(k for k,(c,i) in enumerate(d2) if i>=248),0.3)
        sf('cheer',n+2,0.28)
        E.render('out/PCC Beta 2.2 showcase.mp4',N,draw,mix)
