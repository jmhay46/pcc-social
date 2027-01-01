// A whole Test, ball by ball, with the game's own odds (simBallCodeCore), declarations (oiDeclare) and follow-on rule.
// node simtest.js [boland|starc]  Likely XIs; no rain; toss is a coin flip, winner bats. Fixed seed, first 100 games counted, no picking.
global.window=global;const fs=require('fs'),src=fs.readFileSync('/home/claude/pcc-dev/src/shared/core.js','utf8'),D6=__dirname+'/../2026-12-29-six/';
let s=20270104;const R0=()=>{s=(s+0x6D2B79F5)|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};Math.random=R0;
const clamp=(v,l,h)=>Math.max(l,Math.min(h,v)),wpick=a=>{let t=a.reduce((x,y)=>x+y[1],0)*Math.random();for(const[k,w]of a){t-=w;if(t<=0)return k}return a[a.length-1][0]};
const pick=a=>a[Math.floor(Math.random()*a.length)],posPen=()=>0,ZONE_KEYS=['a'],zoneCovered=()=>0;let game=null,LEFT=0;const maxDay=()=>5,dayB=()=>540,dayLeft=()=>LEFT;
const grab=(a,b)=>src.slice(src.indexOf(a),src.indexOf(b));
const core=eval(grab('const BASE = {','// simBallCode: see').replace('const BASE','var BASE')+grab('const CHASE_W','function simBallCodeCore').replace('const CHASE_W','var CHASE_W')+';('+grab('function simBallCodeCore','function simCtx')+')');
const DB=JSON.parse(fs.readFileSync(D6+'sq.json')),T=JSON.parse(fs.readFileSync(D6+'teams.json')),mode=process.argv[2]||'starc';
const A=T.AUS.slice(),N=T.NZ.slice();
if(mode==='starc'){A[1]={n:'Matt Renshaw',db:null,bat:77,bw:0,bowl:0};A[10]={n:'Mitchell Starc',db:'Micky Starkey',bw:1};A.splice(8,3,A[10],A[8],A[9])}
const mk=t=>t.map(p=>{const r=p.db?DB[p.db]:null,bat=r?r.bat:p.bat;return{name:p.n,bat,bowl:p.bw?(r?r.bowl:p.bowl):0,sk:r?r.sk:{timing:bat,power:bat-8,defence:bat,running:78}}});
function inn(X,Y0,left,o){LEFT=left;const Y=Y0.filter(p=>p.bowl),bt=X.map(p=>({pl:p,runs:0,balls:0}));let r=0,w=0,b=0,nx=2,si=0,last=-1,end='time';const on=[bt[0],bt[1]],sp=Y.map(()=>0),L=[],fig=Y.map(()=>[0,0,0]);
 const dT=520+140*Math.random(),dL=300+80*Math.random();
 while(LEFT>0){ if(b%6===0&&(L.length===0||L[L.length-1].b!==b)){ const day=5-Math.floor((LEFT-1)/540);
   if(!o.target&&b>=240&&LEFT>=300&&(o.first?r>=dT:o.third?(o.lead+r>=dL||(o.lead+r>=240&&day>=4&&LEFT<2.2*540)):false)){end='dec';break}
   const ws=Y.map((p,i)=>i===last?0:Math.pow(Math.max(4,p.bowl-55),1.3)/(1+sp[i]*.35));let t=ws.reduce((x,y)=>x+y,0)*Math.random(),k=0;for(;k<ws.length-1;k++){t-=ws[k];if(t<=0)break}last=k;sp.forEach((_,i)=>sp[i]=Math.max(0,sp[i]-.45));sp[k]+=1;if(L.length)si^=1 }
  const p=on[si],wear=clamp((2700-LEFT)/2700*.85,0,1);
  const q=core(p,{test:true,fmt:'TEST',over:Math.floor(b/6),balls:b,wkts:w,runs:r,target:o.target||0,maxBalls:1e9,bowl:Y[last].bowl,cond:{wick:WK*(1+.35*wear),run:1-.12*wear},noField:true});
  game={test:{day:5}};L.push({b,r,w,n:p.pl.name,pr:p.runs,pb:p.balls,on:on[1-si].pl.name,or:on[1-si].runs,ob:on[1-si].balls,bw:Y[last].name,bf:fig[last].slice(),q,left:LEFT});
  if(q==='wd'||q==='nb'){r++;fig[last][1]++;L[L.length-1].b=-1;continue} b++;LEFT--;p.balls++;fig[last][0]++;if(q==='W'){w++;fig[last][2]++;if(w>=10){end='out';break}on[si]=bt[nx++];continue}
  r+=+q;p.runs+=+q;fig[last][1]+=+q;if(+q&1)si^=1;if(o.target&&r>=o.target){end='won';break}}
 return{r,w,b,end,L,left:LEFT,top:bt.filter(x=>x.balls).map(x=>[x.pl.name,x.runs,x.balls])}}
const WK=1;const XA=mk(A),XN=mk(N);
function play(){const af=Math.random()<.5,F=af?['AUS','NZ']:['NZ','AUS'],X={AUS:XA,NZ:XN};let left=2700,I=[];const go=(t,o)=>{const u=t==='AUS'?'NZ':'AUS',q=inn(X[t],X[u],left,o);q.t=t;I.push(q);left=q.left-12;return q};const fin=res=>({res,I,bat1:F[0]});
 game={test:{day:1}};const a=go(F[0],{first:1});if(left<=0)return fin('DRAW');const b=go(F[1],{});if(left<=0)return fin('DRAW');const d=a.r-b.r;
 if(d>=200&&Math.random()<clamp(.2+(d-200)/350,.2,.85)){const c=go(F[1],{});if(c.end==='time'||left<=0)return fin('DRAW');if(c.r<d)return fin(F[0]);const e=go(F[0],{target:c.r-d+1});return fin(e.end==='won'?F[0]:e.end==='out'?F[1]:'DRAW')}
 const c=go(F[0],{third:1,lead:d});if(c.end==='time'||left<=0)return fin('DRAW');if(d+c.r<0)return fin(F[1]);const e=go(F[1],{target:d+c.r+1});return fin(e.end==='won'?F[1]:e.end==='out'?(e.r===d+c.r?'TIE':F[0]):'DRAW')}
const cnt=g=>g.reduce((o,x)=>(o[x.res]=(o[x.res]||0)+1,o),{}),G=Array.from({length:100},play),C=cnt(G);console.log(mode,'first 100',C);
const big=Array.from({length:3000},play);console.log('3000 %',Object.fromEntries(Object.entries(cnt(big)).map(([k,v])=>[k,(v/30).toFixed(1)])),'inns avg',(big.flatMap(g=>g.I.slice(0,2)).reduce((x,i)=>x+i.r,0)/6000).toFixed(0));
const maj=Object.keys(C).sort((x,y)=>C[y]-C[x])[0],med=v=>[...v].sort((x,y)=>x-y)[v.length>>1],H=G.map((g,i)=>[i,g]).filter(x=>x[1].res===maj);
console.log('H',maj);H.slice(0,100).forEach(([i,g])=>console.log(i+1,g.I.map(q=>q.t+' '+q.r+'/'+q.w+(q.end==='dec'?'d':'')+' '+(q.b/6).toFixed(0)).join(' | '),'left',g.I[g.I.length-1].left));
fs.writeFileSync(__dirname+'/sim-'+mode+'.json',JSON.stringify({C,maj,G}));
