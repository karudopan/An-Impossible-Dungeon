import json, sys

# クモ：手描き。左半分の脚を2通り（A/B）描き、左右で組み合わせて歩きの2コマにする
A = [
    '........',
    '......##',
    '.....#pp',
    '..#.#puu',
    '.#m##uRr',
    '#n#n#uuq',
    '#n#n#urr',
    '#n##n#UU',
    '#n#.#nVV',
    '.#..##ur',
    '..#nnnRu',
    '.#n###uU',
    '.#n##n#W',
    '.#n#n#.#',
    '..##n#..',
    '....#...',
]
B = [
    '........',
    '......##',
    '.....#pp',
    '....#puu',
    '..#.#uRr',
    '.#m##uuq',
    '#n#n#urr',
    '#n##n#UU',
    '#n#.#nVV',
    '#n#.##ur',
    '.#.#nnRu',
    '..#n##uU',
    '..#n#n#W',
    '..#n#n##',
    '...##n#.',
    '.....#..',
]
for half in (A, B):
    assert len(half) == 16 and all(len(r) == 8 for r in half)

RIGHT = str.maketrans({'p': 'u', 'm': 'n', 'n': 'N'})

def join(left, right):
    rows = []
    for l, r in zip(left, right):
        rr = r[::-1].translate(RIGHT)
        rows.append(l + rr)
    # 頭の右下・腹の右端は影色
    g = [list(x) for x in rows]
    for y in range(16):
        for x in range(8, 16):
            if g[y][x] == 'u' and (x + 1 < 16 and g[y][x + 1] == '#'):
                g[y][x] = 'U'
    return [''.join(x) for x in g]

S = {'spider': join(A, B), 'spider1': join(B, A)}
for k, v in S.items():
    assert len(v) == 16 and all(len(r) == 16 for r in v), k
json.dump(S, open(sys.argv[1], 'w'))
