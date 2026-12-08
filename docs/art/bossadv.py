"""200日・300日の本番に出る冒険者（魔王・暗黒騎士・闇の魔導士・覚醒勇者）。既存の冒険者の色替え＋描き足し"""
import json, re, sys
h = open('/home/user/An-Impossible-Dungeon/prototype/index.html', encoding='utf8').read()
def get(key):
    m = re.search(r"\n  " + key + r": \[(.*?)\],\n", h); return json.loads('[' + m.group(1).replace("'", '"') + ']')
def recolor(rows, mp):
    return [''.join(mp.get(c, c) for c in r) for r in rows]
def put(rows, pts):
    g = [list(r) for r in rows]
    for x, y, c in pts: g[y][x] = c
    return [''.join(r) for r in g]
out = {}
hero = get('hero0')
# 覚醒勇者：金の髪と鎧、白いマント、光る剣
ah = recolor(hero, {'T': 'Y', 't': 'y', 'l': 'o', 'b': 'y', 'B': 'Y', 'v': 'o', 'r': 'W', 'q': 'x', 'W': 'C', 'w': 'c'})
ah = put(ah, [(12, 0, 'C'), (11, 1, 'c'), (13, 1, 'c')])
# 魔王：黒い兜に角、青白い顔、赤い目、紫のマント、赤い剣
mo = recolor(hero, {'T': 'N', 't': 'V', 'l': 'U', 'Y': 'r', 'y': 'q', 'B': 'p', 'b': 'u', 'v': 'U', 'S': 'w', 's': 'x', 'k': 'X', 'r': 'u', 'q': 'U', 'W': 'R', 'w': 'r'})
mo = put(mo, [(2, 2, '#'), (2, 3, 'E'), (3, 3, '#'), (10, 2, '#'), (10, 3, 'E'), (9, 2, '.')])
mo = [r.replace('K', 'R') if i in (7, 8) else r for i, r in enumerate(mo)]
pal = get('paladin0') if re.search(r"\n  paladin0: \[", h) else None
bk = recolor(pal, {'W': 'N', 'w': 'V', 'x': 'U', 'X': 'U', 'Y': 'r', 'y': 'q', 'B': 'R', 'b': 'q', 'M': 'n', 'm': 'N'})
bk = [r.replace('K', 'R').replace('S', 'V').replace('s', 'U').replace('k', 'U') if i in (7, 8, 9) else r for i, r in enumerate(bk)]
mage = get('mage0')
dm = recolor(mage, {'P': 'u', 'p': 'U', 'u': 'V', 'U': 'V', 'y': 'r', 'Y': 'R', 'o': 'q', 'c': 'R', 'C': 'r', 'W': 'R', 'S': 'w', 's': 'x', 'k': 'X'})
dm = [r.replace('K', 'R') if i in (7, 8) else r for i, r in enumerate(dm)]
for k, rows in {'ahero': ah, 'maou': mo, 'blackknight': bk, 'darkmage': dm}.items():
    assert all(len(r) == 16 for r in rows) and len(rows) == 16, k
    out[k + '0'] = rows
    out[k + '1'] = ['................'] + rows[:14] + ['...###########..']
json.dump(out, open(sys.argv[1], 'w'))
