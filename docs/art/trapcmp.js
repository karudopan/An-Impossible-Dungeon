// 罠の強さ比べ：部屋をすべて同じ罠（同じLv）で埋めて、本番の冒険者にどれだけ削れるか
const fs=require('fs');const html=fs.readFileSync(process.argv[2]||'/home/user/An-Impossible-Dungeon/prototype/index.html','utf8');
const E=new Function(html.split('// ENGINE START')[1].split('// ENGINE END')[0]+';return Engine;')();
function mul(seed){return function(){seed|=0;seed=seed+0x6D2B79F5|0;let t=Math.imul(seed^seed>>>15,1|seed);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};}
const CASES=[[2,4,3],[5,7,6],[10,10,10],[20,13,16],[30,16,22]]; // [周, 部屋数, Lv]
const rk=+(process.env.RANK||0);
const types=Object.keys(E.TRAPS).filter(k=>rk?E.TRAPS[k].rank===rk:E.TRAPS[k].rank>=2);
const out={};
for(const [cyc,nr,lv] of CASES){
  const s0=E.newGame(mul(9),{}); s0.cycle=cyc-1; E.startNextCycle(s0,mul(cyc*7)); const fc=s0.forecast;
  for(const t of types){
    const rng=mul(1); const s=E.newGame(rng,{}); s.cycle=cyc;
    for(const it of [...s.items]) E.unplace(s,it.id); s.items=[];
    while(s.rooms.length<nr) s.rooms.push(JSON.parse(JSON.stringify(s.rooms[0])));
    s.rooms.forEach(r=>{r.traps=[];r.mon=null;r.trapSlots=2;});
    for(let i=0;i<nr*2;i++){const r=E.acquire(s,'trap',t,rng,false); r.item.lv=lv; E.place(s,r.item.id,Math.floor(i/2));}
    const r=E.simulate(s,fc.members,60,3,fc.traits||[]);
    (out[t]=out[t]||[]).push(Math.round(r.dmg*100));
  }
}
const rows=Object.entries(out).sort((a,b)=>b[1].reduce((x,y)=>x+y)-a[1].reduce((x,y)=>x+y));
console.log('trap'.padEnd(12),'rk %  ',CASES.map(c=>('d'+c[0]*10).padStart(5)).join(''));
for(const [t,v] of rows) console.log(t.padEnd(12),E.TRAPS[t].rank,E.TRAPS[t].percent?'%':' ','  ',v.map(x=>String(x).padStart(5)).join(''));
