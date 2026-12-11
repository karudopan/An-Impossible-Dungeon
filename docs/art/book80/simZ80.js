// 300日までの自動プレイ：どこで負けるか
const fs=require('fs');const html=fs.readFileSync(process.argv[2],'utf8');
const E=new Function(html.split('// ENGINE START')[1].split('// ENGINE END')[0]+';return Engine;')();
const META=JSON.parse(process.argv[3]||'{}'), N=+(process.env.N||300), STONES=process.env.STONES!=='0', EV=process.env.EV==='1', HEIR=+(process.env.HEIR||0);
function mul(seed){return function(){seed|=0;seed=seed+0x6D2B79F5|0;let t=Math.imul(seed^seed>>>15,1|seed);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};}
function power(it){ if(it.kind==='trap'){const d=E.trapDmg(it.type,it.lv);return E.TRAPS[it.type].target==='all'?d*2:d;} const st=E.itemStats(it); return st.hp*st.atk/10; }
function arrange(s){ for(const it of s.items) E.unplace(s,it.id);
  const traps=s.items.filter(i=>i.kind==='trap').sort((a,b)=>power(b)-power(a)), mons=s.items.filter(i=>i.kind==='mon').sort((a,b)=>power(b)-power(a));
  let k=0; s.rooms.forEach((r,i)=>{ if(!r.noMon && mons[k]) { E.place(s,mons[k].id,i); k++; } });
  for(const t of traps){ for(let i=0;i<s.rooms.length;i++){ if(E.place(s,t.id,i)) break; } } }
const sc=id=>{const R=E.ROOMS[id];return R.traps+(R.mon?2:0)+(R.trapTwice||R.monBuff||R.trapUp?1:0);};
// 今日の出来事（UIのEVENTSを自動プレイ用に要約：無難な選択をする）
function evPool(s,kind,rank,rng){const o=[];for(const p of E.PLACES)if(E.isOpen(s,p))for(const [k,t] of p.table)if(k===kind&&(kind==='mon'?E.MONSTERS:E.TRAPS)[t].rank===rank)o.push(t);return o.length?o[Math.floor(rng()*o.length)]:(kind==='mon'?'slime':'spike');}
function evTrain(s,r,monOnly){const l=s.items.filter(it=>E.roomOf(s,it.id)>=0&&(!monOnly||it.kind==='mon'));if(!l.length)return;const a=Math.max(1,Math.round(r*8*(10+5*E.raidSpec(s).hi)/l.length));for(const it of l)E.gainExp(it,a);}
function doEvent(s,rng,used){
  if(s.day<2||s.day>=10||rng()>=EVRATE) return;
  const pool=['lostkid','chest','cart','star','wild','sweets','spy','bard','spring','oldmap','wizard'].filter(x=>(x!=='oldmap'||E.nextMap(s,rng))&&(x!=='wizard'||E.spellCount(s)<E.SPELL_CAP)&&!used.has(x)&&!(process.env.EVOFF||'').split(',').includes(x)&&(!process.env.EVONLY||process.env.EVONLY===x)); if(!pool.length) return;
  const id=pool[Math.floor(rng()*pool.length)]; used.add(id); const U=E.raidReward(s.cycle)*2, g=k=>Math.round(U*k/5)*5;
  const stone=n=>{const r=E.addStones(s,n); if(!r.got) s.gold+=g(0.15*n);};
  if(id==='lostkid') s.gold+=g(0.6);
  if(id==='chest'){const r=rng(); if(r<0.45) s.gold+=g(1); else if(r<0.65) E.acquire(s,'mon','mimic',rng); else stone(1);}
  if(id==='cart'&&s.gold>=g(2)){s.gold-=g(2);const k=rng()<0.5?'mon':'trap';E.acquire(s,k,evPool(s,k,2,rng),rng);}
  if(id==='star') evTrain(s,4);
  if(id==='wild') E.acquire(s,'mon',evPool(s,'mon',rng()<0.2?2:1,rng),rng);
  if(id==='sweets'){ if(s.gold>=g(0.5)){s.gold-=g(0.5);evTrain(s,5);} else (rng()<0.5?evTrain(s,5):evTrain(s,1.5,true)); }
  if(id==='spy'){ if(!s.curse) s.curse=0.05; else s.gold+=g(0.6); }
  if(id==='bard') evTrain(s,2,true);
  if(id==='oldmap'){const m=E.nextMap(s,rng); if(m){E.openMap(s,m); MSTAT.evmap=(MSTAT.evmap||0)+1;}}
  if(id==='wizard'&&CAST){E.addSpell(s,E.randSpell(rng)); MSTAT.spEv=(MSTAT.spEv||0)+1;}
  if(id==='spring'){ if(rng()<0.6) s.rooms[Math.floor(rng()*s.rooms.length)].trapSlots++; else s.gold-=Math.min(s.gold,g(0.4)); }
}
const MERCH=+(process.env.MERCH??0.2), BOONPRI=(process.env.BOONPRI||'tools,curse,elixir,egg,purse,travel').split(','), BSTAT={}, MSTAT={map:0};
const CAST=process.env.CAST==='1';
const TAL=process.env.TAL!=='0', TALK=process.env.TALK||'', TALONLY=process.env.TALONLY||'', TALBAN=(process.env.TALBAN||'').split(',');
function autoTal(s,r){ for(const it of s.items){ if(TALK&&it.kind!==TALK) continue; while(E.talPending(it)){ if(process.env.TALFORCE){ const f=process.env.TALFORCE; if(E.talentPool(it).includes(f)) it.tal=[...(it.tal||[]),f]; else it.tal=[...(it.tal||[]),null]; continue; } const o=E.talentOffer(it,r); let ids=o.ids.filter(k=>!TALBAN.includes(k)); if(process.env.TALPOL==='safe'){ const D=k=>{const t=E.talentDef(it,k).add; return (t.dmgUp||0)+(t.atk||0)+0.5*(t.hp||0)-(t.spotUp||0);}; ids.sort((x,y)=>D(y)-D(x)); } if(TALONLY) ids=ids.filter(k=>k===TALONLY); if(!ids.length){ it.tal=[...(it.tal||[]),null]; delete it.offer; break;} E.chooseTalent(it,ids[0]); TSTAT[ids[0]]=(TSTAT[ids[0]]||0)+1; } } }
const TSTAT={}, BSTAT2={n:0,own:0,heirB:0};
if(process.env.DROP){ const [a,b]=process.env.DROP.split(',').map(Number); E.BOOK_DROP.raid=a; E.BOOK_DROP.boss=b; } // ch78: 才能を自動で選ぶ（候補の先頭＝ランダム）
const EVRATE=+(process.env.EVRATE||0.2);
function play(seed){
  const rng=mul(seed), erng=mul(seed*7+3), trng=mul(seed*13+5); Math.random=mul(seed*31+7); const s=E.newGame(rng, META, HEIRS, CARRY); let used=new Set(), uc=1; play.last=s;
  for(let guard=0; guard<400; guard++){
    if(MERCH&&s.day<10&&rng()<MERCH){ const type=E.MERCHANT_KINDS[Math.floor(rng()*E.MERCHANT_KINDS.length)]; s.shop={wares:E.makeShop(s,rng,type)}; if(!Array.isArray(s.shop.wares)) s.shop=s.shop.wares;
      s.shop.wares.forEach((w,i)=>{ if(w.kind==='map'&&s.gold>=w.price){ E.buy(s,i); MSTAT.map++; } if(CAST&&w.kind==='spell'&&s.gold>=w.price*2&&E.buy(s,i)) MSTAT.spBuy=(MSTAT.spBuy||0)+1; }); s.shop=null; }
    if(process.env.BOOKFORCE){ for(const it of s.items) if(!it.book&&E.bookFits(it,process.env.BOOKFORCE)) it.book=process.env.BOOKFORCE; } else if(TAL) { BSTAT2.n+=E.autoBooks(s,trng); } BSTAT2.own=Math.max(BSTAT2.own,E.bookCount(s));
    arrange(s);
    if(EV){ if(uc!==s.cycle){used=new Set();uc=s.cycle;} doEvent(s,erng,used); arrange(s); for(const it of E.inventory(s)) if(!it.sleep) E.sell(s,it.id); }
    if(E.bossDay?E.bossDay(s):s.day===10){
      const casts=[]; if(CAST){ let h=1; for(const [id,n] of Object.entries(E.spellsOf(s))) for(let k=0;k<n;k++){ casts.push({id,hook:h++}); E.useSpell(s,id); } MSTAT.cast=(MSTAT.cast||0)+casts.length; }
      const res=E.battle(s,s.forecast.members,rng,true,{traits:s.forecast.traits||[],casts}); E.settle(s,res,true,rng);
      if(res.breached) return s.cycle;
      if(s.forecast.hero) s.storyClear=true; if(s.forecast.maou) s.clear200=true; if(s.forecast.ahero) { s.clear300=true; return 31; }
      s.bossesBeaten++;
      const picks=1+(E.metaLv(s,'twin')||0);
      const rt=!E.roomTurn||E.roomTurn(s);
      if(rt){ let c=E.drawCards(rng,3+(E.metaLv(s,'planner')||0)); c.sort((a,b)=>sc(b)-sc(a));
        for(let p=0;p<picks;p++) E.expand(s,'room',c[p]); }
      if(!rt||E.bossDay) { const b=E.drawBoons(s,rng,3+(E.metaLv(s,'planner')||0)); const pick=BOONPRI.find(x=>b.includes(x))||b[0];
        let arg=null; if(pick==='tools'){ arg=s.rooms.map((r,i)=>[i,r.trapSlots]).filter(([i])=>!E.canWiden||E.canWiden(s.rooms[i])).sort((a,b)=>b[1]-a[1])[0][0]; }
        E.applyBoon(s,pick,arg,rng); BSTAT[pick]=(BSTAT[pick]||0)+1; }
      E.startNextCycle(s,rng); continue;
    }
    const inv=E.inventory(s).filter(i=>!i.sleep);
    const freeMon=s.rooms.some(r=>r.mon==null&&!r.noMon), freeTrap=s.rooms.some(r=>r.traps.length<r.trapSlots);
    const placed=s.items.filter(i=>E.roomOf(s,i.id)>=0);
    const cheapest=Math.min(...placed.map(i=>E.upgradeCost(i.lv,s,E.itemRank(i))));
    if(!inv.length && (freeMon||freeTrap) && (!STONES || E.useStone(s))){
      const opts=E.PLACES.filter(p=>E.isOpen(s,p));
      const p=opts[Math.floor(rng()*opts.length)]; const r=E.exploreRoll(s,p.id,rng);
      let best=0; r.cands.forEach((c,i)=>{ if((c.kind==='trap'?E.TRAPS:E.MONSTERS)[c.type].rank>(r.cands[best].kind==='trap'?E.TRAPS:E.MONSTERS)[r.cands[best].type].rank) best=i; });
      E.exploreTake(s,r,best);
    } else if(s.gold>=cheapest*2 || (s.day===9 && s.gold>=cheapest)){
      for(;;){ const c=placed.filter(i=>s.gold>=E.upgradeCost(i.lv,s,E.itemRank(i))).sort((a,b)=>a.lv-b.lv)[0]; if(!c) break; E.upgrade(s,c.id);} 
    } else { const res=E.battle(s,E.makeDailyParty(s,rng),rng); E.settle(s,res,false,rng); }
    s.day++;
    if(E.isBossCycle&&!E.isBossCycle(s)&&s.day>10) E.startNextCycle(s,rng);
  }
  return -1;
}
let HEIRS=[], CARRY={};
const RKSLOT=process.env.RKSLOT==='1', RKC=(process.env.RKC||'1,2,3').split(',').map(Number);
const rk=i=>(i.kind==='trap'?E.TRAPS:E.MONSTERS)[i.type].rank;
const pickHeirs=s=>{const o=[];for(const k of ['mon','trap']){let left=HEIR;for(const i of s.items.filter(i=>i.kind===k).sort((a,b)=>rk(b)-rk(a)||b.lv-a.lv)){const c=RKSLOT?RKC[rk(i)-1]:1;if(c<=left){left-=c;o.push({id:i.id,kind:i.kind,type:i.type,trait:i.trait||null,book:i.book||null});}}}return o;};
const dist={}; for(let i=0;i<N;i++){const c=play(1000+i+(+process.env.SEEDOFF||0)); dist[c]=(dist[c]||0)+1; if(HEIR) HEIRS=pickHeirs(play.last); if(TAL&&process.env.CARRY!=='0') CARRY=Object.assign({},play.last.books||{}); BSTAT2.heirB+=HEIRS.filter(h=>h.book).length;}
let alive=N; const out=[]; for(const k of Object.keys(dist).map(Number).sort((a,b)=>a-b)){ alive-=dist[k]; if([10,15,20,25,30,31].includes(k)||k>=29) {} }
const reach=c=>Object.entries(dist).filter(([k])=>+k>c).reduce((a,[,v])=>a+v,0)/N*100;
console.log(`clear100 ${reach(10).toFixed(1)}%  reach150 ${reach(15).toFixed(1)}%  clear200 ${reach(20).toFixed(1)}%  reach250 ${reach(25).toFixed(1)}%  clear300 ${reach(30).toFixed(1)}%`);
console.log('heir books/run', (BSTAT2.heirB/N).toFixed(2)); console.log('books used/run', (BSTAT2.n/N).toFixed(1));
console.log('lost at:', JSON.stringify(dist));
console.log('boons',JSON.stringify(BSTAT),'maps',MSTAT.map/N,'spells',JSON.stringify({buy:MSTAT.spBuy,ev:MSTAT.spEv,cast:MSTAT.cast}));
