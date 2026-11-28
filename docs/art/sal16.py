import json
from px import Canvas

def sal(f=0):
    c = Canvas(16, 16)
    # 後ろに巻き上がる尻尾
    c.poly([(1.2, 3.6), (3.2, 4.4), (3.4, 8.6), (5.6, 10.6), (4.2, 12.4), (1.4, 9.4)], 'red')
    # 体と頭
    c.ellipse(7.6, 11.4, 4.2, 1.9, 'red')
    c.ellipse(12.2, 9.8, 3.1, 2.3, 'red')
    c.poly([(13, 8.6), (16, 9.6), (16, 11.2), (12.5, 11.4)], 'red')
    # 外に張り出した脚
    if f == 0:
        legs = [(4, 13, 5, 13), (3, 14, 4, 14), (10, 13, 11, 13), (11, 14, 12, 14)]
    else:
        legs = [(5, 13, 6, 13), (5, 14, 6, 14), (9, 13, 10, 13), (9, 14, 10, 14)]
    for (x0, y0, x1, y1) in legs:
        c.rect(x0, y0, x1, y1, 'red')
    # 背中の小さな炎
    sw = 1 if f else 0
    c.poly([(5.2, 10), (5.6, 7.6), (6.4 + sw * .6, 5.8), (7.2, 7.6), (7.6, 10)], 'fire')
    c.poly([(8.4, 10), (8.8, 8), (9.5 - sw * .6, 6.6), (10.2, 8), (10.6, 10)], 'fire')
    c.flat.update({'red', 'fire'})
    rows = c.render(outline_pairs={('red', 'fire')})
    g = [list(r) for r in rows]
    # 上の縁を明るく、下の縁を暗く
    for y in range(16):
        for x in range(16):
            if g[y][x] == 'r':
                if y > 0 and g[y - 1][x] in '.#': g[y][x] = 'R'
                elif y < 15 and g[y + 1][x] in '.#': g[y][x] = 'q'
    # 腹
    for x in range(5, 11):
        if g[12][x] in 'rq': g[12][x] = 'y'
    # 炎の色
    for y in range(16):
        for x in range(16):
            if g[y][x] == '2':
                g[y][x] = '1' if (y >= 8 and g[y][x - 1] == '2' and g[y][x + 1] == '2') else '2'
    # 目（光の点つき）・口・鼻
    g[9][13] = '#'; g[10][13] = '#'; g[9][12] = 'R'
    g[11][13] = '#'; g[11][14] = '#'
    # 斑点
    for (x, y) in [(5, 11), (8, 11), (2, 7)]:
        if g[y][x] in 'rRq': g[y][x] = 'Y'
    return [''.join(r) for r in g]

S = json.load(open('w16c.json'))
out = {'salamander': sal(0), 'salamander1': sal(1), 'wolf': S['wolf'], 'wolf1': S['wolf1']}
json.dump(out, open('w16d.json', 'w'))
