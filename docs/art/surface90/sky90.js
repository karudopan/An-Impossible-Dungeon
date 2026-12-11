// ch90 ゲームの skyOf()（日ごとの空の色・太陽の位置）を JSON にして、Python の地上の絵に渡す
// node sky90.js <index.html> > sky90.json
const fs = require('fs');
const s = fs.readFileSync(process.argv[2] || __dirname + '/../../../prototype/index.html', 'utf8');
const a = s.indexOf('const hexMix'), b = s.indexOf('function drawWorld(');
const f = new Function('const GROUND = 82;\n' + s.slice(a, b) + '\nreturn skyOf;')();
const out = {};
for (const t of [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 'calm']) out[t] = f(t);
console.log(JSON.stringify(out, null, 1));
