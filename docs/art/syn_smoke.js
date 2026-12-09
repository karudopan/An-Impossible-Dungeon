const E=require('./load.js');
function mul(seed){return function(){seed|=0;seed=seed+0x6D2B79F5|0;let t=Math.imul(seed^seed>>>15,1|seed);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};}
function run(rooms, party, seed=1, show){
  const s={cycle:1,day:10,gold:0,nextId:1,items:[],rooms:[],meta:{}};
  for(const r of rooms){const room={traps:[],trapSlots:3,mon:null,type:r.type||'basic'};
    for(const t of r.traps||[]){const it={id:s.nextId++,kind:'trap',type:t,lv:5,exp:0};s.items.push(it);room.traps.push(it.id);}
    if(r.mon){const it={id:s.nextId++,kind:'mon',type:r.mon,lv:5,exp:0,trait:r.trait||null};s.items.push(it);room.mon=it.id;}
    s.rooms.push(room);}
  const res=E.battle(s,party.map(c=>({cls:c,lv:12})),mul(seed),false);
  if(show) res.events.forEach(e=>console.log(e.type,e.st.join('|'),e.text));
  const tot=res.party.reduce((a,p)=>a+p.maxhp,0), d=res.party.reduce((a,p)=>a+p.maxhp-Math.max(0,p.hp),0);
  if (process.env.WIN) return res.breached ? 0 : 1;
  return d/tot;
}
module.exports={run};
if(require.main===module){
  run([{traps:['swampgas','beehive']},{traps:['toxicfog'],mon:'swampsnake'},{type:'ice',traps:['ice'],mon:'crystalgolem'},{type:'lava',traps:['fire'],mon:'lavagolem'},{traps:['thorn','arrow'],mon:'bat'},{type:'garden',traps:['flower'],mon:'owl'}],['warrior','thief','mage','priest'],3,true);
}
