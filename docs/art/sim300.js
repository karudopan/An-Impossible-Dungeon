// 300日までの自動プレイ：どこで負けるか
const fs=require('fs');const html=fs.readFileSync(process.argv[2],'utf8');
const E=new Function(html.split('// ENGINE START')[1].split('// ENGINE END')[0]+';return Engine;')();
const META=JSON.parse(process.argv[3]||'{}'), N=+(process.env.N||300), STONES=process.env.STONES!=='0';
function mul(seed){return function(){seed|=0;seed=seed+0x6D2B79F5|0;let t=Math.imul(seed^seed>>>15,1|seed);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};}
function power(it){ if(it.kind==='trap'){const d=E.trapDmg(it.type,it.lv);return E.TRAPS[it.type].target==='all'?d*2:d;} const st=E.itemStats(it); return st.hp*st.atk/10; }
function arrange(s){ for(const it of s.items) E.unplace(s,it.id);
  const traps=s.items.filter(i=>i.kind==='trap').sort((a,b)=>power(b)-power(a)), mons=s.items.filter(i=>i.kind==='mon').sort((a,b)=>power(b)-power(a));
  let k=0; s.rooms.forEach((r,i)=>{ if(!r.noMon && mons[k]) { E.place(s,mons[k].id,i); k++; } });
  for(const t of traps){ for(let i=0;i<s.rooms.length;i++){ if(E.place(s,t.id,i)) break; } } }
const sc=id=>{const R=E.ROOMS[id];return R.traps+(R.mon?2:0)+(R.trapTwice||R.monBuff||R.trapUp?1:0);};
function play(seed){
  const rng=mul(seed); const s=E.newGame(rng, META);
  for(let guard=0; guard<400; guard++){
    arrange(s);
    if(s.day===10){
      const res=E.battle(s,s.forecast.members,rng,true,{traits:s.forecast.traits||[]}); E.settle(s,res,true,rng);
      if(res.breached) return s.cycle;
      if(s.forecast.hero) s.storyClear=true; if(s.forecast.maou) s.clear200=true; if(s.forecast.ahero) { s.clear300=true; return 31; }
      s.bossesBeaten++;
      const picks=1+(E.metaLv(s,'twin')||0); let c=E.drawCards(rng,3+(E.metaLv(s,'planner')||0)); c.sort((a,b)=>sc(b)-sc(a));
      for(let p=0;p<picks;p++) E.expand(s,'room',c[p]);
      E.startNextCycle(s,rng); continue;
    }
    const inv=E.inventory(s);
    const freeMon=s.rooms.some(r=>r.mon==null&&!r.noMon), freeTrap=s.rooms.some(r=>r.traps.length<r.trapSlots);
    const placed=s.items.filter(i=>E.roomOf(s,i.id)>=0);
    const cheapest=Math.min(...placed.map(i=>E.upgradeCost(i.lv,s)));
    if(!inv.length && (freeMon||freeTrap) && (!STONES || E.useStone(s))){
      const opts=E.PLACES.filter(p=>E.isOpen(s,p));
      const p=opts[Math.floor(rng()*opts.length)]; const r=E.exploreRoll(s,p.id,rng);
      let best=0; r.cands.forEach((c,i)=>{ if((c.kind==='trap'?E.TRAPS:E.MONSTERS)[c.type].rank>(r.cands[best].kind==='trap'?E.TRAPS:E.MONSTERS)[r.cands[best].type].rank) best=i; });
      E.exploreTake(s,r,best);
    } else if(s.gold>=cheapest*2 || (s.day===9 && s.gold>=cheapest)){
      for(;;){ const c=placed.filter(i=>s.gold>=E.upgradeCost(i.lv,s)).sort((a,b)=>a.lv-b.lv)[0]; if(!c) break; E.upgrade(s,c.id);} 
    } else { const res=E.battle(s,E.makeDailyParty(s,rng),rng); E.settle(s,res,false,rng); }
    s.day++;
  }
  return -1;
}
const dist={}; for(let i=0;i<N;i++){const c=play(1000+i); dist[c]=(dist[c]||0)+1;}
let alive=N; const out=[]; for(const k of Object.keys(dist).map(Number).sort((a,b)=>a-b)){ alive-=dist[k]; if([10,15,20,25,30,31].includes(k)||k>=29) {} }
const reach=c=>Object.entries(dist).filter(([k])=>+k>c).reduce((a,[,v])=>a+v,0)/N*100;
console.log(`clear100 ${reach(10).toFixed(1)}%  reach150 ${reach(15).toFixed(1)}%  clear200 ${reach(20).toFixed(1)}%  reach250 ${reach(25).toFixed(1)}%  clear300 ${reach(30).toFixed(1)}%`);
console.log('lost at:', JSON.stringify(dist));
