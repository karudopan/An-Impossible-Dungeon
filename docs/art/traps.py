import json, sys, math
from px import Canvas

T = {}

def no_outline(rows):
    return [r.replace('#', '.') for r in rows]

# ---- トゲ床（引っ込んだ状態） 16x6 ----
c = Canvas(16, 6)
c.rect(0, 3, 15, 4, 'metal'); c.flat.add('metal')
for x in range(16):
    c.o(x, 3, 'm'); c.o(x, 4, 'n')
for sx in (3, 8, 13):
    c.o(sx - 1, 3, '#'); c.o(sx, 3, '#'); c.o(sx + 1, 3, '#')  # 穴
    c.o(sx, 2, 'M')  # 先端だけ見える
T['spike_d'] = c.render()

# ---- トゲ床（飛び出した状態） 16x14 ----
c = Canvas(16, 14)
c.rect(0, 11, 15, 12, 'metal')
for sx in (3, 8, 13):
    c.poly([(sx - 1.6, 11.5), (sx + .5, 0.5), (sx + 2.6, 11.5)], 'metal')
c.flat.add('metal')
for sx in (3, 8, 13):
    for y in range(1, 11):
        w = (y + 1) / 11 * 2
        c.o(sx, y, 'M')
        if y > 3: c.o(sx + 1, y, 'n')
    c.o(sx, 1, 'W')
for x in range(16):
    c.o(x, 11, 'm'); c.o(x, 12, 'n')
T['spike_u'] = c.render()

# ---- 落石（岩） 14x14 ----
c = Canvas(14, 14)
c.ellipse(7, 7.2, 6.6, 6.2, 'stone')
c.ostr(4, 3, 'MM'); c.o(3, 4, 'M'); c.ostr(5, 4, 'm')
c.ostr(8, 6, '#'); c.ostr(9, 7, '#'); c.ostr(9, 8, '#'); c.ostr(10, 9, '#')
c.ostr(4, 9, 'N'); c.ostr(5, 10, 'NN')
T['rock'] = c.render()

# ---- 縄 2x10 ----
T['rope'] = ['lT', 'Tl', 'lT', 'Tl', 'lT', 'Tl', 'lT', 'Tl', 'lT', 'Tl']

# ---- 呪いの魔法陣 20x6 ----
def rune(on):
    ring = 'P' if on else 'u'
    glyph = 'W' if on else 'p'
    rows = [list('.' * 20) for _ in range(6)]
    for x in range(4, 16): rows[0][x] = ring; rows[5][x] = ring
    for x in (2, 3, 16, 17): rows[1][x] = ring; rows[4][x] = ring
    for y in (2, 3): rows[y][0] = ring; rows[y][1] = ring if on else '.'; rows[y][19] = ring; rows[y][18] = ring if on else '.'
    for (x, y) in [(5, 2), (6, 3), (9, 2), (10, 2), (9, 3), (10, 3), (13, 3), (14, 2), (4, 1), (15, 4)]:
        rows[y][x] = glyph
    return [''.join(r) for r in rows]
T['rune'] = rune(False)
T['rune_on'] = rune(True)

# ---- 呪いの炎 7x10 ----
T['wisp'] = ['..#P#..', '.#PPp#.', '#PPppp#', '#P#p#p#', '#P#p#u#', '#ppppu#', '#pp#pu#', '.#ppu#.', '.#p#u#.', '..#.#..']

# ---- 火炎の格子 16x5 ----
c = Canvas(16, 5)
c.rect(1, 2, 14, 3, 'metal'); c.flat.add('metal')
for x in range(1, 15):
    c.o(x, 2, 'n' if x % 3 else 'm'); c.o(x, 3, 'N' if x % 3 else 'n')
for x in (3, 6, 9, 12):
    c.o(x, 2, '3'); c.o(x + 1, 2, '2')
T['vent'] = c.render()

# ---- 火柱 10x18（2コマ） ----
def flame(f):
    c = Canvas(10, 18)
    sw = 1 if f else -1
    c.ellipse(5, 13.2, 4.6, 4.8, 'f_out')
    c.poly([(0.8, 12), (3 + sw, 5), (4.6 + sw * 1.4, 0.2), (6.5, 4.5), (9.2, 12)], 'f_out')
    c.poly([(6.2, 9), (8.2, 3.5 - sw), (8.4, 10)], 'f_out')
    c.ellipse(5, 14, 3.2, 3.6, 'f_mid')
    c.poly([(2, 13), (4.6 + sw, 4.5), (8, 13)], 'f_mid')
    c.ellipse(5, 15, 1.8, 2.2, 'f_core')
    c.poly([(3.4, 14.5), (5 + sw * 0.6, 8.5), (6.6, 14.5)], 'f_core')
    for m in ('f_out', 'f_mid', 'f_core'): c.flat.add(m)
    rows = c.render()
    return [r.replace('#', '4') for r in rows]
T['flame'] = flame(0)
T['flame1'] = flame(1)

# ---- アイコン 16x16 ----
def icon_spike():
    c = Canvas(16, 16)
    c.rect(1, 12, 14, 13, 'metal')
    for sx in (3, 7, 11):
        c.poly([(sx - 1.5, 12.5), (sx + .5, 2.5), (sx + 2.5, 12.5)], 'metal')
    c.flat.add('metal')
    for sx in (3, 7, 11):
        for y in range(3, 12):
            c.o(sx, y, 'M')
            if y > 5: c.o(sx + 1, y, 'n')
        c.o(sx, 3, 'W')
    for x in range(1, 15):
        c.o(x, 12, 'm'); c.o(x, 13, 'n')
    return c.render()

def icon_rock():
    c = Canvas(16, 16)
    c.line(8, 0, 8, 3, 'wood', 1)
    c.ellipse(8, 9.5, 6.4, 5.8, 'stone')
    c.ostr(5, 6, 'MM'); c.o(4, 7, 'M')
    c.o(9, 8, '#'); c.o(10, 9, '#'); c.o(10, 10, '#'); c.o(11, 11, '#')
    return c.render()

def icon_curse():
    c = Canvas(16, 16)
    c.poly([(4.5, 14), (5, 7), (8, 2), (11, 7), (11.5, 14)], 'purple')
    c.ostr(6, 8, '#'); c.ostr(9, 8, '#'); c.ostr(6, 9, '#'); c.ostr(9, 9, '#'); c.ostr(7, 11, '##')
    c.o(8, 4, 'W'); c.o(7, 5, 'P')
    rows = c.render()
    rows = [list(r) for r in rows]
    for a in range(0, 360, 8):
        r = math.radians(a)
        x, y = round(7.5 + math.cos(r) * 7), round(14 + math.sin(r) * 1.5)
        if 0 <= y < 16 and rows[y][x] == '.':
            rows[y][x] = 'P'
    return [''.join(r) for r in rows]

def icon_fire():
    fl = flame(0)
    c = [['.'] * 16 for _ in range(16)]
    for y in range(13):
        for x in range(10):
            ch = fl[y + 5][x]
            if ch != '.': c[y][x + 3] = ch
    for x in range(1, 15):
        c[13][x] = 'n' if x % 3 else 'm'; c[14][x] = 'N'
        c[12][x] = c[12][x] if c[12][x] != '.' else '#'
    for x in range(0, 16):
        if x in (0, 15): c[13][x] = '#'; c[14][x] = '#'
        c[15][x] = '#' if 0 < x < 15 else '.'
    return [''.join(r) for r in c]

T['i_spike'] = icon_spike()
T['i_rock'] = icon_rock()
T['i_curse'] = icon_curse()
T['i_fire'] = icon_fire()

json.dump(T, open(sys.argv[1] if len(sys.argv) > 1 else 'traps.json', 'w'))
