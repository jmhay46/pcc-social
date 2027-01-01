import re
from playwright.sync_api import sync_playwright
L='/home/claude/pcc-social/rig/lets-play/ep1/'; O='/home/claude/ep6/'
def sub(s,a,b):
    assert s.count(a)==1,(a,s.count(a)); return s.replace(a,b)
c=open(L+'cover.html').read()
c=sub(c,'EPISODE 1<','EPISODE 6<')
e=open(L+'end.html').read()
e=sub(e,'YOUR TURN<','THANKS FOR WATCHING<'); e=sub(e,'text-align: center; font-size: 135px','text-align: center; font-size: 108px')
e=sub(e,'CAN YOU<',"NOW IT'S<"); e=sub(e,'DO BETTER?<','YOUR TURN<'); e=sub(e,'START YOUR OWN LEAGUE','TRY IT NOW')
e=sub(e,'top: 1085px; width: 1080px; text-align: center; font-size: 108px','top: 1060px; width: 1080px; text-align: center; font-size: 135px')
e=sub(e,'left: 900px; top: 420px','left: 900px; top: 484px'); e=sub(e,'left: 864px; top: 456px','left: 864px; top: 520px'); e=sub(e,'text-align: center; font-size: 108px; line-height: 1; color: #16141c','text-align: center; font-size: 102px; line-height: 1; color: #16141c')
open(O+'cover.html','w').write(c); open(O+'end.html','w').write(e)
# plain sky and grass behind the framed result panel
bg=re.sub(r'<div style="position: absolute; left: 0; top: 330px.*?(?=<div aria-hidden="true" style="position: absolute; left: 0; top: 1500px)','',e,flags=re.S)
open(O+'bg.html','w').write(bg)
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1080,'height':1920})
    for n in('cover','end','bg'):
        g.goto('file://'+O+n+'.html'); g.evaluate('document.fonts.ready'); g.wait_for_timeout(300); g.screenshot(path=O+n+'.png')
