"""魔女：手描きのレイヤーを重ねてから外周だけ黒縁を自動で付ける"""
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

HAT = [
    '................',
    '...Pp...........',
    '....Pp..........',
    '....Ppp.........',
    '...PPppu........',
    '...Yyyyo........',
    '.PPpppppuu......',
]
BODY = [
    '..oozzzzzz......',   # 7  つばの下の影
    '..yoDddKdd......',   # 8  目
    '..oOddddddDz....',   # 9  かぎ鼻
    '..oOddZWdz......',   # 10 口（牙）・あご
    '..OPpppppppp....',   # 11 肩と袖
    '..Pppppppuu.....',   # 12
    '.Ppppppppuu.....',   # 13
    '.UUUUUUUUUUU....',   # 14 すその縁
]
HEM1 = [
    '..Pppppppuu.....',
    '.PpppppppuuU....',
    '..UUUUUUUUUU....',
]

def staff(raise_=0, glow=False):
    rows = [
        'Aaa',
        'aai',
        '.i.',
    ] + ['.l.'] * 11
    rows = [r for r in rows]
    if glow:
        rows[0] = 'WAa'
    return rows

def witch(f=0):
    if f == 0:
        layers = [(HAT, 0, 0), (BODY, 0, 7), (staff(), 12, 1), (['dd'], 11, 11)]
    else:
        body = BODY[:5] + HEM1
        layers = [(HAT, 0, 0), (body, 0, 7), (staff(glow=True)[:-1], 12, 0), (['pdd'], 10, 10)]
    g = [list(r) for r in compose(layers)]
    return [''.join(r) for r in g]

S = {'witch': witch(0), 'witch1': witch(1)}
for k, v in S.items():
    assert len(v) == 16 and all(len(r) == 16 for r in v), k
json.dump(S, open(sys.argv[1], 'w'))
if __name__ == '__main__':
    print('\n'.join(S['witch'])); print(); print('\n'.join(S['witch1']))
