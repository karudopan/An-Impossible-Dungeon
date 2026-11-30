// 現在のモンスター・冒険者・罠（1コマ目）を、ゲームの壁色に近い背景で一覧
const { chromium } = require('playwright');
const fs = require('fs'), vm = require('vm');
const src = fs.readFileSync('/home/user/An-Impossible-Dungeon/prototype/index.html', 'utf8');
function grab(name, mark) {
  const i = src.indexOf(mark || `const ${name} = {`); let d = 0, j = src.indexOf('{', i);
  for (let k = j; k < src.length; k++) { if (src[k] === '{') d++; else if (src[k] === '}') { d--; if (d === 0) return vm.runInNewContext('(' + src.slice(j, k + 1) + ')'); } }
}
const SP = grab('SP_PAL'), S16 = grab('SPR16');
const pick = process.argv[2] || '^m_.*0$';
const re = new RegExp(pick);
const items = Object.keys(S16).filter(k => re.test(k)).map(k => ({ k, rows: S16[k] }));
const html = `<body style="margin:0;background:#12141c"><canvas id=c></canvas><script>
const I=${JSON.stringify(items)}, P=${JSON.stringify(SP)}, sc=${+(process.argv[4]||5)}, cols=7, cw=16*sc+12, ch=16*sc+26;
const c=document.getElementById('c'); c.width=cols*cw+8; c.height=Math.ceil(I.length/cols)*ch+8; const x=c.getContext('2d');
I.forEach((it,i)=>{ const ox=8+(i%cols)*cw, oy=8+Math.floor(i/cols)*ch; x.fillStyle='#2b2f5a'; x.fillRect(ox,oy,16*sc,16*sc);
  x.fillStyle='#3a3f6e'; for(let yy=0;yy<16;yy+=4) x.fillRect(ox,oy+yy*sc,16*sc,sc*0.5);
  const w=it.rows[0].length,h=it.rows.length,dx=Math.floor((16-w)/2),dy=16-h;
  it.rows.forEach((row,yy)=>[...row].forEach((chh,xx)=>{ if(chh!=='.'&&P[chh]){x.fillStyle=P[chh];x.fillRect(ox+(xx+dx)*sc,oy+(yy+dy)*sc,sc,sc);} }));
  x.fillStyle='#bbb'; x.font='12px monospace'; x.fillText(it.k,ox,oy+16*sc+14); });
</script></body>`;
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1400, height: 900 } }); await p.setContent(html); await (await p.$('#c')).screenshot({ path: process.argv[3] || 'allmon.png' }); await b.close(); console.log(items.length); })();
