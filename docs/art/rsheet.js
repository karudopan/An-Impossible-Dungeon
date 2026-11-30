// 名簿の順（探索先ごと・ランク順）にモンスターか罠を並べる。usage: node rsheet.js mon|trap out.png [place]
const { chromium } = require('playwright');
const fs = require('fs'), vm = require('vm');
const src = fs.readFileSync('/home/user/An-Impossible-Dungeon/prototype/index.html', 'utf8');
function grab(mark) { const i = src.indexOf(mark); let d = 0, j = src.indexOf('{', i);
  for (let k = j; k < src.length; k++) { if (src[k] === '{') d++; else if (src[k] === '}') { d--; if (d === 0) return vm.runInNewContext('(' + src.slice(j, k + 1) + ')'); } } }
const SP = grab('const SP_PAL = {'), PAL = grab('const PAL = {'), S16 = grab('const SPR16 = {'), IC = grab('const ICONS = {'), SPR = grab('Object.assign(SPR, {');
const kind = process.argv[2], D = grab(kind === 'mon' ? '  const MONSTERS = {' : '  const TRAPS = {');
const only = process.argv[4];
const VIS = { spike: 'spike_d', rock: 'rock', curse: 'rune', pit: 'pit', poison: 'poison', arrow: 'arrowtrap', ice: 'icetrap', bolt: 'boltrod', blade: 'blade', saw: 'saw', spikewall: 'spikewall', barrel: 'barrel', tchest: 'tchest', glue: 'glue', flower: 'flower', vine: 'vine', acid: 'acid', mirror: 'mirror', fire: 'vent' };
const items = Object.entries(D).filter(([k, d]) => !only || d.place === only).map(([k, d]) => {
  let key, pal = SP, rows;
  if (kind === 'mon') { rows = S16['m_' + k + '0'] || S16['m_slime0']; }
  else if (process.argv[5] === 'icon') { rows = IC['i_' + k] || S16['i_' + k] || IC['i_' + d.vis]; }
  else { rows = S16['t_' + k] || S16[VIS[d.vis]] || SPR[VIS[d.vis]]; if (!S16['t_' + k] && !S16[VIS[d.vis]]) pal = PAL; }
  return { k, name: d.name, rank: d.rank, place: d.place, rows, pal };
});
const html = `<body style="margin:0;background:#12141c"><canvas id=c></canvas><script>
const I=${JSON.stringify(items)}, sc=5, cols=9, cw=16*sc+14, ch=16*sc+40;
const c=document.getElementById('c'); c.width=cols*cw+8; c.height=Math.ceil(I.length/cols)*ch+8; const x=c.getContext('2d');
I.forEach((it,i)=>{ const ox=8+(i%cols)*cw, oy=8+Math.floor(i/cols)*ch; x.fillStyle='#2b2f5a'; x.fillRect(ox,oy,16*sc,16*sc);
  const w=it.rows[0].length,h=it.rows.length,dx=Math.floor((16-w)/2),dy=Math.max(0,16-h);
  it.rows.forEach((row,yy)=>[...row].forEach((chh,xx)=>{ const col=it.pal[chh]; if(chh!=='.'&&col){x.fillStyle=col;x.fillRect(ox+(xx+dx)*sc,oy+(yy+dy)*sc,sc,sc);} }));
  x.fillStyle=['','#ffcd75','#73eff7','#ff8ad8'][it.rank]; x.font='12px sans-serif'; x.fillText('★'.repeat(it.rank)+' '+it.place,ox,oy+16*sc+13);
  x.fillStyle='#ccc'; x.fillText(it.name,ox,oy+16*sc+28); });
</script></body>`;
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1400, height: 900 } }); await p.setContent(html); await (await p.$('#c')).screenshot({ path: process.argv[3] }); await b.close(); console.log(items.length); })();
