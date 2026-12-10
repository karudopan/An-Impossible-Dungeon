// 罠の「足したときの効き目」：ふつうの罠で埋めたダンジョンの1部屋（2枠）を、調べる罠に入れ替えて、削れた割合の増え方を見る
const fs=require('fs');const html=fs.readFileSync(process.argv[2]||'/home/user/An-Impossible-Dungeon/prototype/index.html','utf8');
const E=new Function(html.split('// ENGINE START')[1].split('// ENGINE END')[0]+';return Engine;')();
function mul(seed){return function(){seed|=0;seed=seed+0x6D2B79F5|0;let t=Math.imul(seed^seed>>>15,1|seed);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};}
const CASES=[[2,4,3],[5,7,6],[10,10,10],[20,13,16],[30,16,22]];
const BASE=process.env.BASE||'blade';
const rk=+(process.env.RANK||0);
const types=(process.env.TYPES?process.env.TYPES.split(','):Object.keys(E.TRAPS).filter(k=>rk?E.TRAPS[k].rank===rk:E.TRAPS[k].rank>=2));
const build=(cyc,nr,lv,t)=>{const rng=mul(1); const s=E.newGame(rng,{}); s.cycle=cyc;
  for(const it of [...s.items]) E.unplace(s,it.id); s.items=[];
  while(s.rooms.length<nr) s.rooms.push(JSON.parse(JSON.stringify(s.rooms[0])));
  s.rooms.forEach(r=>{r.traps=[];r.mon=null;r.trapSlots=2;});
  for(let i=0;i<nr*2;i++){const ty=(t&&i>=2&&i<4)?t:BASE; const r=E.acquire(s,'trap',ty,rng,false); r.item.lv=lv; E.place(s,r.item.id,Math.floor(i/2));}
  return s;};
const out={};
for(const [cyc,nr,lv] of CASES){
  const fcs=[1,2,3].map(k=>{const s0=E.newGame(mul(9),{}); s0.cycle=cyc-1; E.startNextCycle(s0,mul(cyc*7+k)); return s0.forecast;});
  const sim=s=>fcs.reduce((a,fc)=>a+E.simulate(s,fc.members,80,3,fc.traits||[]).dmg,0)/fcs.length;
  const b=sim(build(cyc,nr,lv,null));
  out._base=(out._base||[]).concat(Math.round(b*100));
  for(const t of types){ (out[t]=out[t]||[]).push(Math.round((sim(build(cyc,nr,lv,t))-b)*1000)/10); }
}
console.log('trap'.padEnd(13),'rk %  ',CASES.map(c=>('d'+c[0]*10).padStart(6)).join(''));
console.log('(base '+BASE+')'.padEnd(6),'      ',out._base.map(x=>String(x).padStart(6)).join('')); delete out._base;
const rows=Object.entries(out).sort((a,b)=>b[1].slice(2).reduce((x,y)=>x+y)-a[1].slice(2).reduce((x,y)=>x+y));
for(const [t,v] of rows) console.log(t.padEnd(13),E.TRAPS[t].rank,E.TRAPS[t].percent?'%':' ','  ',v.map(x=>String(x).padStart(6)).join(''));
