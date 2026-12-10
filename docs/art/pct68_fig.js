// ch68 の図：割合の罠のダメージ（前/後）と、ふつうの罠の「最大HPの何%か」の目安
const { chromium } = require('playwright'); const fs = require('fs');
const load = f => { const h = fs.readFileSync(f, 'utf8'); return new Function(h.split('// ENGINE START')[1].split('// ENGINE END')[0] + ';return Engine;')(); };
const O = load('pre68_keep.html'), N = load('/home/user/An-Impossible-Dungeon/prototype/index.html');
const W = 640, H = 420, L = 46, R = 20, T = 50, B = 60, X = lv => L + (lv - 1) / 24 * (W - L - R), Y = v => T + (1 - Math.min(v, 160) / 160) * (H - T - B);
const line = (E, k, c, dash) => `<polyline fill="none" stroke="${c}" stroke-width="3" ${dash ? 'stroke-dasharray="7 6"' : ''} points="${[...Array(25)].map((_, i) => X(i + 1) + ',' + Y(E.trapDmg(k, i + 1))).join(' ')}"/>`;
// ふつうの罠（全員・★2の平均）を、その時期の冒険者の最大HPで割った目安
const ref = [[3, 22.8], [6, 15.4], [10, 10.5], [16, 3.4], [22, 2.5]];
const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" font-family="sans-serif">
<rect width="100%" height="100%" fill="#1a1c2c"/>
<text x="${L}" y="28" fill="#f4f4f4" font-size="18">割合の罠：Lvごとのダメージ（最大HPの%）</text>
${[0, 40, 80, 120, 160].map(v => `<line x1="${L}" x2="${W - R}" y1="${Y(v)}" y2="${Y(v)}" stroke="#333c57"/><text x="${L - 8}" y="${Y(v) + 5}" fill="#94b0c2" font-size="13" text-anchor="end">${v}%</text>`).join('')}
${[1, 5, 10, 15, 20, 25].map(l => `<text x="${X(l)}" y="${H - B + 22}" fill="#94b0c2" font-size="13" text-anchor="middle">Lv${l}</text>`).join('')}
${line(O, 'laser', '#ef7d57', 1)}${line(O, 'mirror', '#41a6f6', 1)}${line(N, 'laser', '#ef7d57')}${line(N, 'mirror', '#41a6f6')}
<polyline fill="none" stroke="#a7f070" stroke-width="2" points="${ref.map(([l, v]) => X(l) + ',' + Y(v)).join(' ')}"/>${ref.map(([l, v]) => `<circle cx="${X(l)}" cy="${Y(v)}" r="4" fill="#a7f070"/>`).join('')}
<g font-size="13" fill="#f4f4f4">
<line x1="${L}" x2="${L + 26}" y1="${H - 18}" y2="${H - 18}" stroke="#41a6f6" stroke-width="3"/><text x="${L + 32}" y="${H - 13}">呪いの鏡（全員）</text>
<line x1="${L + 130}" x2="${L + 156}" y1="${H - 18}" y2="${H - 18}" stroke="#ef7d57" stroke-width="3"/><text x="${L + 162}" y="${H - 13}">光線の罠（1人）</text>
<text x="${L + 268}" y="${H - 13}">点線＝前　実線＝今回</text>
<circle cx="${L + 420}" cy="${H - 18}" r="4" fill="#a7f070"/><text x="${L + 430}" y="${H - 13}">ふつうの罠の目安</text></g>
</svg>`;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: W, height: H } });
  const img = fs.readFileSync('tour/pct68_ja_detail.png').toString('base64');
  await p.setViewportSize({ width: W + 12 + 390, height: 844 });
  await p.setContent(`<body style="margin:0;background:#07081a;display:flex;gap:12px;align-items:center">${svg}<img src="data:image/png;base64,${img}" width="390" height="844"></body>`);
  await p.screenshot({ path: '/home/user/An-Impossible-Dungeon/docs/art/pct68.png' }); await b.close();
})();
