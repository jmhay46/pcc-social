// The rest of a real Test, played with the game's own ball by ball odds (BASE and simBallCodeCore in core.js) and its own declaration rule.
// node sim.js <state.json> : ratings are the game's where he's in it (own:0), ours where he isn't (own:1). Fixed seed, no picking.
const fs=require('fs'),src=fs.readFileSync('/home/claude/pcc-dev/src/shared/core.js','utf8'),S=JSON.parse(fs.readFileSync(process.argv[2]));
let s=20261229;const R0=()=>{s=(s+0x6D2B79F5)|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};Math.random=R0;
const clamp=(v,l,h)=>Math.max(l,Math.min(h,v)),wpick=a=>{let t=a.reduce((x,y)=>x+y[1],0)*Math.random();for(const[k,w]of a){t-=w;if(t<=0)return k}return a[a.length-1][0]};
const pick=a=>a[Math.floor(Math.random()*a.length)],posPen=()=>0,ZONE_KEYS=['a'],zoneCovered=()=>0;let game=null,LEFT=0;const maxDay=()=>5,dayB=()=>540,dayLeft=()=>LEFT;
const a=src.indexOf('const BASE = {'),b=src.indexOf('// simBallCode: see'),c=src.indexOf('function simBallCodeCore'),d=src.indexOf('function simCtx');
const simBallCodeCore=eval(src.slice(a,b).replace('const BASE','var BASE')+';('+src.slice(c,d)+')');
const sk=(p,r)=>r?r.sk:{timing:p.bat,power:p.bat-8,defence:p.bat,running:78},DB=JSON.parse(fs.readFileSync(__dirname+'/sq.json'));
const mk=t=>t.map(p=>{const r=p.db?DB[p.db]:null;return{name:p.n,bat:r?r.bat:p.bat,bowl:p.bw?(r?r.bowl:p.bowl):0,sk:sk({bat:r?r.bat:p.bat},r)}});
function inn(T,B,st,left,o){ // st: runs,wkts,balls,xi index of the two in, with their scores
  const X=mk(T),Y=mk(B).filter(p=>p.bowl),bt=X.map((p,i)=>({pl:p,runs:0,balls:0,i}));let {r=0,w=0,balls=0}=st;const L=[];let on=st.in?st.in.map(q=>Object.assign(bt[q.i],{runs:q.r,balls:q.b})):[bt[0],bt[1]],nx=Math.max(on[0].i,on[1].i)+1;
  const spell=Y.map(()=>0);let last=-1,si=0,end='';const decl=300+80*Math.random();LEFT=left;
  while(LEFT>0){ if(balls%6===0||last<0){ if(!o.target&&LEFT>=300&&o.lead+r>=240&&o.may){end='dec';break} const ws=Y.map((p,i)=>i===last?0:Math.pow(Math.max(4,p.bowl-55),1.3)/(1+spell[i]*.35));let t=ws.reduce((x,y)=>x+y,0)*Math.random(),k=0;for(;k<ws.length-1;k++){t-=ws[k];if(t<=0)break}last=k;spell.forEach((_,i)=>spell[i]=Math.max(0,spell[i]-.45));spell[k]+=1;if(balls%6===0&&L.length)si^=1}
    const p=on[si];game={test:{day:5}};const q=simBallCodeCore(p,{test:true,fmt:'TEST',over:Math.floor(balls/6),balls,wkts:w,runs:r,target:o.target||0,maxBalls:1e9,bowl:Y[last].bowl,cond:{wick:S.wick||1,run:S.run||1},noField:true});
    const e={o:Math.floor(balls/6)+'.'+balls%6,r0:r,w0:w,n:p.pl.name,pr:p.runs,pb:p.balls,on:on[1-si].pl.name,or:on[1-si].runs,ob:on[1-si].balls,bw:Y[last].name,q,left:LEFT};L.push(e);
    if(q==='wd'||q==='nb'){r++;continue} balls++;LEFT--;p.balls++; if(q==='W'){w++;if(w>=10){end='out';break}on[si]=bt[nx++];continue} r+=+q;p.runs+=+q;if(+q&1)si^=1; if(o.target&&r>=o.target){end='won';break}}
  return{r,w,balls,end:end||'time',L,top:bt.filter(x=>x.balls).map(x=>[x.pl.name,x.runs,x.balls]),left:LEFT}}
function play(){ if(S.kind==='day5'){const A=inn(S.bat,S.bowl,S.st,S.left,{lead:S.lead0,may:1});let res='draw',B=null;const tgt=S.lead0+A.r+1;if(A.end!=='time'){const l=A.left-Math.min(A.left,12);if(tgt<=0)res='bowl';else{B=inn(S.bowl,S.bat,{},l,{target:tgt});res=B.end==='won'?'bowl':B.end==='out'?(B.r===tgt-1?'tie':'bat'):'draw'}}return{res,A,B,tgt}}
  const B=inn(S.bat,S.bowl,{},S.left,{target:S.target});return{res:B.end==='won'?'bat':B.end==='out'?'bowl':'draw',B,tgt:S.target}}
const N=100,G=Array.from({length:N},play),cnt=g=>g.reduce((o,x)=>(o[x.res]=(o[x.res]||0)+1,o),{});console.log('first 100',cnt(G));const big=Array.from({length:5000},play);console.log('5000',Object.fromEntries(Object.entries(cnt(big)).map(([k,v])=>[k,v/50])));
const C=cnt(G),maj=Object.keys(C).sort((x,y)=>C[y]-C[x])[0],med=v=>[...v].sort((x,y)=>x-y)[v.length>>1],key=g=>S.kind==='day5'?g.A.r:g.B.r,H=G.map((g,i)=>[i,g]).filter(x=>x[1].res===maj),m=med(H.map(x=>key(x[1])));
H.sort((x,y)=>Math.abs(key(x[1])-m)-Math.abs(key(y[1])-m));const[i,g]=H[0];console.log('typical: game',i+1,maj,'target',g.tgt);
for(const[k,I]of[['A',g.A],['B',g.B]])if(I){console.log(k,I.r+'/'+I.w,(I.balls/6).toFixed(1),I.end);console.log(I.top.map(x=>x.join(' ')).join(', '));console.log(I.L.filter(e=>e.q==='W').map(e=>`${e.o} ${e.n} ${e.pr}(${e.pb}) b ${e.bw} ${e.r0}/${e.w0+1}`).join('\n'))}
fs.writeFileSync(process.argv[2].replace('.json','-out.json'),JSON.stringify({C,maj,game:i+1,g}));
