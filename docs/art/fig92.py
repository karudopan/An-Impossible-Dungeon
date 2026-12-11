# ch92 図：本番の日の強化忘れ防止（↑の角の点・確認シート）と、同じ種類の引き継ぎが重ならなくなったこと
# python3 fig92.py <変更前の index.html> <変更後の index.html> <ch92_test.js の SHOT フォルダ> <out.png>
import sys, json, subprocess
from PIL import Image, ImageDraw, ImageFont
FP = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
T = ImageFont.truetype(FP, 30); F = ImageFont.truetype(FP, 22); S = ImageFont.truetype(FP, 18)
PRE, POST, SHOT, OUT = sys.argv[1:5]
JS = r"""
const fs = require('fs'); const html = fs.readFileSync(process.argv[1], 'utf8');
const E = new Function(html.split('// ENGINE START')[1].split('// ENGINE END')[0] + ';return Engine;')();
let s = 5; const r = () => { s = (s * 16807) % 2147483647; return s / 2147483647; };
const g = E.newGame(r, { heirLv: 2 }, [{ id: 1, kind: 'mon', type: 'goblin', book: 'brawn' }, { id: 2, kind: 'mon', type: 'goblin', book: 'stout' }, { id: 3, kind: 'trap', type: 'spike' }, { id: 4, kind: 'trap', type: 'spike' }]);
console.log(JSON.stringify(g.items.filter(i => i.heir).map(i => ({ type: i.type, lv: i.lv, book: i.book || '' }))));
"""
heirs = [json.loads(subprocess.check_output(['node', '-e', JS, p]).decode()) for p in (PRE, POST)]
NAME = {'goblin': 'ゴブリン', 'spike': 'トゲ床'}
home = Image.open(f'{SHOT}/home_dot.png').convert('RGB'); chk = Image.open(f'{SHOT}/boss_check.png').convert('RGB')
top = home.crop((0, 0, 780, 240)); zoom = home.crop((460, 0, 580, 100)).resize((300, 250), Image.NEAREST)
sheet = chk.crop((0, 955, 780, 1688))
pad = 24; W = pad * 3 + 780 + 360; H = 80 + 240 + 30 + 733 + 40 + 260 + pad
img = Image.new('RGB', (W, H), (18, 20, 32)); d = ImageDraw.Draw(img)
d.text((pad, 22), '本番の日に強化を忘れない・同じ種類の引き継ぎが重ならない', font=T, fill=(240, 240, 248))
y = 80
img.paste(top, (pad, y)); img.paste(zoom, (pad * 2 + 780, y))
d.text((pad * 2 + 780, y + 256), '↑の角に小さな点', font=S, fill=(255, 214, 120)); d.text((pad * 2 + 780, y + 282), '（本番の日に強化できるときだけ）', font=S, fill=(255, 214, 120))
y += 240 + 30
img.paste(sheet, (pad, y))
x2 = pad * 2 + 780
for i, line in enumerate(['「本番を迎え撃つ」を押すと、', 'お金が残っていれば確認が出る：', '・あと何回強化できるか', '・まとめて強化してから迎え撃つ', '・強化画面で選ぶ', '・このまま迎え撃つ（今まで通り）', '', '強化できないとき・ふつうの日は', '何も出ない（じゃまをしない）']):
    d.text((x2, y + 70 + i * 34), line, font=S, fill=(220, 224, 236))
y += 733 + 40
d.text((pad, y), '引き継ぎ：ゴブリン2体（才能の書 怪力/頑丈）＋トゲ床2つ、引き継ぎLv+2', font=F, fill=(240, 240, 248))
for k, (lab, hs, col) in enumerate([('変更前', heirs[0], (230, 120, 120)), ('変更後', heirs[1], (140, 230, 140))]):
    yy = y + 44 + k * 100
    d.text((pad, yy), lab + f'（{len(hs)}つ）', font=F, fill=col)
    for j, h in enumerate(hs):
        bx = pad + 170 + j * 240
        d.rectangle([bx, yy - 6, bx + 225, yy + 70], outline=col, width=2)
        d.text((bx + 10, yy), f"{NAME.get(h['type'], h['type'])} Lv{h['lv']}", font=F, fill=(240, 240, 248))
        d.text((bx + 10, yy + 34), ('書：' + h['book']) if h['book'] else '　', font=S, fill=(200, 204, 220))
img.save(OUT); print(OUT, img.size, [len(h) for h in heirs])
