// The game's own quick sim (Tournament, TN.simMatch) played 100 times with tonight's probable XIs. Fixed seed, no picking.
const PITCH='slow'; // Cuttack: previews call it two-paced after Rajkot's flat road
const fs=require('fs');const src=fs.readFileSync('/home/claude/pcc-dev/src/shared/modes/tournament/010-engine.js','utf8');
const a=src.indexOf('const PMULT'),b=src.indexOf('TN.simMatch'),e=src.indexOf('// a few hours lost to rain',b);
let s=20261224;Math.random=()=>{s=(s+0x6D2B79F5)|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const BALLS={T20:120,ODI:300,T5:30},cl=(v,l,h)=>Math.max(l,Math.min(h,v)),pick=a=>a[Math.floor(Math.random()*a.length)],rnd=(a,b)=>a+Math.random()*(b-a),pickW=(a,w)=>{let t=a.reduce((x,p)=>x+w(p),0)*Math.random();for(const p of a){t-=w(p);if(t<=0)return p}return a[a.length-1]};
const TN={};let LOG=[];eval(src.slice(a,b).replace('let res;','LOG.push([runs,wk,balls,st.p.name,st.r,st.b,bt[ni].p.name,bt[ni].r,bt[ni].b,cur.name,B.b,B.r,B.w]);let res;').replace('balls++;','LOG[LOG.length-1].push(res);balls++;')+src.slice(b,e)+';}');
const P=(name,bat,bowl,k,own)=>({name,bat,bowl,bowls:!!k,spin:k==='s',own:!!own}); // own = our rating, he isn't in the game
const IND={k:'IND',name:'India',xi:[P('Abhishek Sharma',71,14),P('Vaibhav Sooryavanshi',78,10,'',1),P('Ishan Kishan',80,10,'',1),P('Shreyas Iyer',85,13),P('Tilak Varma',81,21),P('Shivam Dube',64,71,'p'),P('Naman Dhir',68,62,'s',1),P('Axar Patel',60,71,'s'),P('Arshdeep Singh',38,83,'p'),P('Prince Yadav',24,74,'p',1),P('Varun Chakaravarthy',31,85,'s')]};
const SL={k:'SL',name:'Sri Lanka',xi:[P('Pathum Nissanka',84,14),P('Lahiru Udara',72,8,'',1),P('Kusal Mendis',84,12),P('Kamindu Mendis',84,62,'s'),P('Dasun Shanaka',63,73,'p'),P('Janith Liyanage',82,15),P('Chamindu Wickramasinghe',58,66,'p',1),P('Tharindu Ratnayake',48,68,'s',1),P('Maheesh Theekshana',41,74,'s'),P('Eshan Malinga',22,74,'p',1),P('Nuwan Thushara',23,87,'p')]};
const run=n=>Array.from({length:n},()=>{LOG=[];const g=TN.simMatch(IND,SL,'T20',{pitch:PITCH});if(n<1000)g.log=LOG;return g});
const G=run(100),W=G.filter(g=>g.win==='IND');const med=(a)=>[...a].sort((x,y)=>x-y)[a.length>>1];
const mi=med(G.map(g=>g.s.IND.runs)),ms=med(G.map(g=>g.s.SL.runs));console.log('India',W.length,'SL',100-W.length,'ties',G.filter(g=>g.tie).length,'median',mi,ms);
const big=run(20000);console.log('20000:',big.filter(g=>g.win==='IND').length/200);
const maj=W.length>=50?'IND':'SL';const C=G.map((g,i)=>[i,g]).filter(([i,g])=>g.win===maj&&!g.tie).sort((x,y)=>(Math.abs(x[1].s.IND.runs-mi)+Math.abs(x[1].s.SL.runs-ms))-(Math.abs(y[1].s.IND.runs-mi)+Math.abs(y[1].s.SL.runs-ms)));
const [i,g]=C[0];console.log('typical game',i+1,g.text);for(const c of g.cards){console.log(c.n,c.r+'/'+c.w,c.b,'x',c.x);console.log(c.bt.map(x=>x.join(' ')).join('\n'));console.log(c.bw.map(x=>x.join(' ')).join(' | '))}
const top={};G.forEach(g=>g.cards.forEach(c=>{const t=c.bt.filter(x=>x.length>1).sort((a,b)=>b[2]-a[2])[0];top[t[0]]=(top[t[0]]||0)+1}));console.log(top);
fs.writeFileSync('sim.json',JSON.stringify({ind:W.length,game:i+1,g},null,1));
