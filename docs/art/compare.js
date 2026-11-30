// usage: node compare.js old.html new.html out.png
// 2つの版のスプライト表を取り出し、変わったもの（1コマ目）を「前→後」で並べる
const { chromium } = require('playwright');
const fs = require('fs'), vm = require('vm');

function grab(src, name, mark) {
  const i = src.indexOf(mark || `const ${name} = {`);
  if (i < 0) return {};
  let d = 0, j = src.indexOf('{', i);
  for (let k = j; k < src.length; k++) {
    if (src[k] === '{') d++;
    else if (src[k] === '}') { d--; if (d === 0) return vm.runInNewContext('(' + src.slice(j, k + 1) + ')'); }
  }
}
function eff(src) {
  const PAL = grab(src, 'PAL'), SP = grab(src, 'SP_PAL'), S16 = grab(src, 'SPR16'), S = Object.assign(grab(src, 'SPR'), grab(src, '', 'Object.assign(SPR, {'));
  const out = {};
  for (const [k, v] of Object.entries(S16)) out[k] = { rows: v, pal: SP };
  for (const [k, v] of Object.entries(S)) out[k] = { rows: v, pal: PAL }; // SPR が後から上書き
  return out;
}
const A = eff(fs.readFileSync(process.argv[2], 'utf8')), B = eff(fs.readFileSync(process.argv[3], 'utf8'));
const keys = Object.keys(B).filter(k => A[k] && !/1$/.test(k) && JSON.stringify(A[k].rows) !== JSON.stringify(B[k].rows));
const items = keys.map(k => ({ k, a: A[k], b: B[k] }));
const html = `<body style="margin:0;background:#12141c"><canvas id=c></canvas><script>
const I=${JSON.stringify(items)}, sc=5, cols=4, cw=2*16*sc+60, ch=16*sc+28;
const c=document.getElementById('c'); c.width=cols*cw+8; c.height=Math.ceil(I.length/cols)*ch+8;
const x=c.getContext('2d');
function draw(s, ox, oy){ x.fillStyle='#232a44'; x.fillRect(ox,oy,16*sc,16*sc);
  const w=s.rows[0].length, h=s.rows.length, dx=Math.floor((16-w)/2), dy=16-h;
  s.rows.forEach((row,yy)=>[...row].forEach((ch,xx)=>{ const col=s.pal[ch]; if(ch!=='.'&&col){x.fillStyle=col;x.fillRect(ox+(xx+dx)*sc,oy+(yy+dy)*sc,sc,sc);} })); }
I.forEach((it,i)=>{ const ox=8+(i%cols)*cw, oy=8+Math.floor(i/cols)*ch;
  draw(it.a, ox, oy); x.fillStyle='#ffcd75'; x.font='bold 16px monospace'; x.fillText('→', ox+16*sc+6, oy+8*sc+5); draw(it.b, ox+16*sc+28, oy);
  x.fillStyle='#bbb'; x.font='12px monospace'; x.fillText(it.k, ox, oy+16*sc+14); });
</script></body>`;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1400, height: 900 } });
  await p.setContent(html); await (await p.$('#c')).screenshot({ path: process.argv[4] }); await b.close();
  console.log(keys.length, 'changed:', keys.join(' '));
})();
