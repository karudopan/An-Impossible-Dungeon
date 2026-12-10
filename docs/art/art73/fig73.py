# ch73 図：探索先ごとの新しい★★★（モンスター2コマ／罠のアイコン・部屋の絵・光る絵）
import re, sys, json
sys.path.insert(0, '.')
from lib70 import img, old
from data73 import TR, MO
from PIL import Image, ImageDraw, ImageFont
AREA = {'forest':'森','mine':'廃坑','cave':'洞窟','swamp':'沼地','grave':'墓地','castle':'古城','volcano':'火山',
        'witchwood':'魔女の森','ruins':'遺跡','dragonnest':'竜の巣','abyssgate':'魔界の門','demoncastle':'魔王城','skytemple':'天空の神殿'}
src = open('/home/user/An-Impossible-Dungeon/prototype/index.html', encoding='utf8').read()
for m in re.finditer(r'"id": "(\w+)", "name": \(EN \? "[^"]*" : "([^"]*)"\)', src[src.index('const PLACES = ['):]):
    if m.group(1) in AREA: AREA[m.group(1)] = m.group(2)
F = ImageFont.truetype('/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf', 18)
FS = ImageFont.truetype('/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf', 15)
K = 5; RH = 24 * K + 40
mon = {m[1]: m for m in MO}; trp = {t[1]: t for t in TR}
areas = [m[1] for m in MO]
W = 1500; H = 50 + RH * len(areas)
out = Image.new('RGB', (W, H), '#1a1c2c'); d = ImageDraw.Draw(out)
d.text((16, 14), '新しい★★★（各探索先にモンスター1・罠1）', font=F, fill='#ffcd75')
for i, a in enumerate(areas):
    y = 50 + i * RH
    d.rectangle([8, y, W - 8, y + RH - 6], fill='#262b44' if i % 2 else '#2c3352')
    d.text((18, y + RH // 2 - 14), AREA[a], font=F, fill='#f4f4f4')
    m = mon[a]; x = 150
    for f in '01':
        out.paste(img(old('m_' + m[0] + f), K), (x, y + 8)); x += 24 * K + 8
    d.text((150, y + RH - 30), m[2] + '（' + m[3] + '）', font=FS, fill='#a7f070')
    t = trp[a]; x = 820
    ic = old('i_' + t[0]); out.paste(img(ic, K), (x, y + 8 + (24 - len(ic)) * K // 2)); x += len(ic[0]) * K + 16
    for key in ['t_' + t[0], 't_' + t[0] + '_on', 'p_' + t[0]]:
        r = old(key)
        if r: out.paste(img(r, K), (x, y + 8)); x += len(r[0]) * K + 8
    d.text((820, y + RH - 30), t[2] + '（' + t[3] + '）', font=FS, fill='#ff8a6a')
d.text((150, 34), 'モンスター（待機2コマ）', font=FS, fill='#b4c4d8'); d.text((820, 34), '罠（アイコン・部屋の絵・発動中／弾）', font=FS, fill='#b4c4d8')
out.save(sys.argv[1] if len(sys.argv) > 1 else 'fig73.png'); print(out.size)
