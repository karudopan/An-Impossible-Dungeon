"""罠の絵から16×16のアイコンを作る（床か天井の石板の上に置く）"""
import json, re, sys
T = {}; T.update(json.load(open('t1.json'))); T.update(json.load(open('t2.json')))
src = open('/home/user/An-Impossible-Dungeon/prototype/index.html', encoding='utf8').read()
traps = dict(re.findall(r'^    (\w+): \{"name": "[^"]+", "ch": "[^"]+", "desc": "[^"]*", "rank": \d, "place": "\w+", "target": "\w+", "vis": "(\w+)"', src, re.M))
CEIL = {'rock', 'bolt', 'blade', 'acid'}
def trim(rows):
    ys = [y for y, r in enumerate(rows) if r.strip('.')]
    xs = [x for x in range(len(rows[0])) if any(r[x] != '.' for r in rows)]
    return [r[xs[0]:xs[-1] + 1] for r in rows[ys[0]:ys[-1] + 1]]
I = {}
for tid, vis in traps.items():
    key = 't_' + tid
    if key not in T: continue
    rows = T.get(key + '_on') if vis in ('spike', 'curse') and key + '_on' in T else T[key]
    rows = trim(rows)
    h, w = len(rows), len(rows[0])
    if w > 16:
        o = (w - 16) // 2; rows = [r[o:o + 16] for r in rows]; w = 16
    g = [['.'] * 16 for _ in range(16)]
    ceil = vis in CEIL
    slab = ['NNNNNNNNNNNNNNNN', 'nmnnmnnmnnmnnmnn'] if ceil else ['mnnmnnmnnmnnmnnm', 'NNNNNNNNNNNNNNNN']
    room = 14
    if h > room: rows = rows[:room] if ceil else rows[h - room:]; h = room
    ox = (16 - w) // 2
    oy = 2 if ceil else 14 - h
    for y, r in enumerate(rows):
        for x, ch in enumerate(r):
            if ch != '.': g[oy + y][ox + x] = ch
    for i, r in enumerate(slab):
        y = i if ceil else 14 + i
        for x, ch in enumerate(r):
            if g[y][x] == '.': g[y][x] = ch
    I['i_' + tid] = [''.join(r) for r in g]
json.dump(I, open(sys.argv[1], 'w'))
print('icons', len(I), 'of', len(traps))
