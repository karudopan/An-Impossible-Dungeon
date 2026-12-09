const {run}=require('./syn_smoke.js');
const avg=(rooms)=>{let s=0;const P=[['warrior','thief','mage','priest'],['warrior','mage','priest'],['hero','priest'],['warrior','warrior','mage','priest','thief']];for(let i=0;i<200;i++)s+=run(rooms,P[i%4],i+1);return (s/200*100).toFixed(1)+'%';};
const cases=[
 ['毒→毒の相手1.8倍', [{traps:['swampgas'],mon:'slime'},{traps:['acorn'],mon:'croc'}], [{traps:['spike'],mon:'slime'},{traps:['acorn'],mon:'croc'}], [{traps:['swampgas'],mon:'slime'},{traps:['rock'],mon:'mole'}]],
 ['出血→連続攻撃', [{traps:['thorn'],mon:'slime'},{traps:['arrow'],mon:'bat'}], [{traps:['spike'],mon:'slime'},{traps:['arrow'],mon:'bat'}], [{traps:['thorn'],mon:'slime'},{traps:['rock'],mon:'mole'}]],
 ['凍え×2→氷砕き', [{type:'ice',traps:['ice'],mon:'cavefrog'},{traps:['icicle'],mon:'skeleton'}], [{traps:['spike'],mon:'slime'},{traps:['icicle'],mon:'skeleton'}], [{type:'ice',traps:['ice'],mon:'cavefrog'},{traps:['rock'],mon:'skeleton'}]],
 ['やけど→引火', [{traps:['fire'],mon:'salamander'},{traps:['barrel'],mon:'lavagolem'}], [{traps:['spike'],mon:'slime'},{traps:['barrel'],mon:'lavagolem'}], [{traps:['fire'],mon:'salamander'},{traps:['saw'],mon:'golem'}]],
];
for(const [n,a,b,c] of cases) console.log(n,'コンボ',avg(a),'活かす側だけ',avg(b),'かける側だけ',avg(c));
