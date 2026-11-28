import json, re, sys
from px import Canvas

S = {}
blank = '.' * 16

wolf = [
    '................',
    '...........#.#..',
    '..........#m#m#.',
    '.........#mmmM#.',
    '.##.....#mMm#mm#',
    '#mm#....#mmmmww#',
    '#mMm#..#nmmmww#.',
    '.#mMm###mmmww#..',
    '.#mmMMMmmmmww#..',
    '.#mmmmmmmmmww#..',
    '.#nmmmmmmmmwn#..',
    '..#nnnnnnnnnn#..',
    '..#nn#N#.#nn#N#.',
    '..#nn#N#.#nn#N#.',
    '..#ww#w#.#ww#w#.',
    '..######.######.',
]
S['wolf'] = wolf
S['wolf1'] = [blank] + wolf[0:12] + wolf[13:16]

newt = [
    '................',
    '................',
    '................',
    '................',
    '................',
    '................',
    '....1...1.......',
    '...121.121.####.',
    '...232#232#rRRr#',
    '..#########rr#r#',
    '.#rRRyRRrrrrr#r#',
    '#qrrrrrrrrrrrrr#',
    '#qqryrrrrrq####.',
    '.#qyyyyyyq#.....',
    '.#q#q#..#q#q#...',
    '.##.##..##.##...',
]
S['salamanderA'] = newt

# B: 溶岩サラマンダー（形はツールで、細部は手で）
def lava(f=0):
    c = Canvas(16, 16)
    c.poly([(4, 11), (0.4, 12.6), (0.6, 14), (5, 13.4)], 'red')
    c.ellipse(7.2, 11.8, 4.6, 2.4, 'red')
    c.ellipse(12.2, 10.6, 3.3, 2.7, 'red')
    legs = [(4, 13, 4, 14), (6, 13, 6, 14), (10, 13, 10, 14), (12, 12, 12, 14)] if f == 0 else \
           [(3, 13, 3, 14), (7, 13, 7, 14), (9, 13, 9, 14), (13, 12, 13, 14)]
    for (x0, y0, x1, y1) in legs:
        c.rect(x0, y0, x1, y1, 'red')
    c.flat.add('red')
    rows = c.render()
    # 体を暗い赤に塗り替え、上の縁だけ明るく
    g = [list(r) for r in rows]
    for y in range(16):
        for x in range(16):
            if g[y][x] == 'r':
                up = g[y - 1][x] if y > 0 else '.'
                g[y][x] = 'q' if up in '.#' else 'Q'
    # 光るひび（溶岩）
    for (x, y, ch) in [(4, 11, '3'), (5, 12, '2'), (6, 12, '3'), (8, 11, '3'), (9, 12, '2'), (7, 13, '3'), (1, 13, '3'), (2, 13, '3'), (11, 11, '3'), (12, 12, '3')]:
        if g[y][x] not in '.#': g[y][x] = ch
    # 目と口
    g[10][13] = 'Y'; g[10][14] = 'Y'; g[9][13] = '#'
    g[12][13] = '#'; g[12][14] = '#'
    # 頭のとさか（炎）
    sw = 1 if f else 0
    for (x, y, ch) in [(10, 7, '3'), (11, 6 + sw, '2'), (11, 7, '3'), (12, 7, '2'), (12, 6, '1' if not f else '2'), (13, 7 + sw, '3'), (9, 8, '3'), (10, 8, '2'), (11, 8, '2'), (12, 8, '3')]:
        g[y][x] = ch
    return [''.join(r) for r in g]

S['salamanderB'] = lava(0)
S['salamanderB1'] = lava(1)

src = open('final_all.js').read()
for m in re.finditer(r"  (\w+): \[\n((?:    '.*',\n)+)  \],", src):
    if m.group(1) in ('slime', 'goblin', 'skeleton', 'ghost'):
        S[m.group(1)] = re.findall(r"'(.*)'", m.group(2))
json.dump(S, open(sys.argv[1], 'w'))
