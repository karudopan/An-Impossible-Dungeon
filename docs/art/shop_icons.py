"""商人まわりのアイコン（16×16、SP_PAL）。塗りだけ描いて外周の黒縁は自動"""
import json, sys

def compose(layers, w=16, h=16):
    g = [['.'] * w for _ in range(h)]
    for rows, ox, oy in layers:
        for y, row in enumerate(rows):
            for x, ch in enumerate(row):
                if ch not in '. ' and 0 <= x + ox < w and 0 <= y + oy < h:
                    g[y + oy][x + ox] = ch
    out = [r[:] for r in g]
    for y in range(h):
        for x in range(w):
            if g[y][x] == '.' and any(0 <= x + dx < w and 0 <= y + dy < h and g[y + dy][x + dx] not in '.#'
                                      for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                out[y][x] = '#'
    return [''.join(r) for r in out]

I = {}
# 屋台：赤白の日よけ・暗い店の奥・柱・品物・カウンター
I['i_shop'] = compose([
    ([
        '.RRWWRRWWRRWWRR.',
        '.rrwwrrwwrrwwrr.',
        '.qqxxqqxxqqxxqq.',
        '.qq..qq..qq..qq.',
    ], 0, 1),
    ([
        '.KKKKKKKKKKKKKK.',
        '.KlKKKKKKKKKKlK.',
        '.KlKKKKKKKlKKlK.',
        '.KlKYYKKKbBbKlK.',
        '.KlKyoKKKbbvKlK.',
    ], 0, 4),
    ([
        'TTTTTTTTTTTTTTTT',
        '.tttttttttttttl.',
        '.tlttttttltttll.',
        '.llllllllllllll.',
    ], 0, 9),
])
# 4行目は日よけのすそ（タブの間は店の奥が見える）
g = [list(r) for r in I['i_shop']]
for x in range(1, 15):
    if g[4][x] == '.': g[4][x] = 'K'
g[6][10] = 'n'  # 薬びんのコルク
I['i_shop'] = [''.join(r) for r in g]

# 地図：3つ折りの羊皮紙、点線の道と赤い×印
I['i_map'] = compose([
    ([
        'eeee.....EEEE',
        'eeeeEEEEEeeee',
        'eqeeEEEEEeeee',
        'eeqeEgEEEeeee',
        'eeqqEggEEeeee',
        'eeeeqggEEeeee',
        'eeeeEqEqEqeee',
        'eggeEEEEEeeee',
        'egggEEEEEeeee',
        'eeeeEEEEEeeee',
        'ffffEEEEEffff',
        '....fffff....',
    ], 1, 2),
])
g = [list(r) for r in I['i_map']]
# 折り目の影
for y in range(3, 13):
    if g[y][5] == 'E': g[y][5] = 'e'
    if g[y][10] == 'e': g[y][10] = 'f'
for (x, y) in [(11, 4), (13, 4), (12, 5), (11, 6), (13, 6)]: g[y][x] = 'q'  # ×印
I['i_map'] = [''.join(r) for r in g]

# 手紙：白い封筒と赤い封ろう
I['i_letter'] = compose([
    ([
        'WWWWWWWWWWWWWW',
        'wxwwwwwwwwwwxw',
        'wwxwwwwwwwwxww',
        'wwwxwwwwwwxwww',
        'wwwwxwwwwxwwww',
        'wwwwwxRRxwwwww',
        'wwwwwRRRrwwwww',
        'wwwwwwrrwwwwww',
        'xxxxxxxxxxxxxx',
    ], 1, 4),
])
# 工具：金づちとくぎ
def tools():
    return compose([
        ([
            'MMMMMMWMMm',
            'mmmmmmmmmn',
            'nnnnnnnnnN',
        ], 2, 2),
        (['tl'] * 8 + ['ll'], 6, 5),
        ([
            'MMm',
            '.n.',
            '.n.',
            '.n.',
            '.N.',
        ], 12, 9),
    ])
I['i_tools'] = tools()
# お守り：四つ葉のクローバー
I['i_charm'] = compose([
    ([
        '..GG...GG..',
        '.GGgg.GGgg.',
        '.Gggghgggh.',
        '..gghhhgh..',
        '...hh.hh...',
        '..GGgh.Gg..',
        '.GGggghggh.',
        '.Gggghgggh.',
        '..ghh.hhh..',
    ], 2, 1),
    ([
        '.h',
        '.h',
        'h.',
        'h.',
    ], 6, 10),
])
g = [list(r) for r in I['i_charm']]
g[6][7] = 'Y'; g[6][8] = 'Y'  # 中心の光
I['i_charm'] = [''.join(r) for r in g]

for k, v in I.items():
    assert len(v) == 16 and all(len(r) == 16 for r in v), k
json.dump(I, open(sys.argv[1], 'w'))
for k, v in I.items():
    print(k); print('\n'.join(v))
