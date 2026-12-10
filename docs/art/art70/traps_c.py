# ch70 罠アイコンの描き直し（後半）
from lib70 import *
from traps_a import grid, tri_fill, ln
import math
NEW = {}
NOOUT = set()
g = grid()
for x in range(2, 5):
    for y in range(3, 15): g[y][x] = 'l' if x == 4 else ('T' if x == 2 else 't')
g[2][3] = 't'; g[2][2] = 'T'
for y in range(16):
    for x in range(16):
        d = ((x - 10) / 4.6) ** 2 + ((y - 11.5) / 2.6) ** 2
        if 0.62 <= d <= 1.25: g[y][x] = 'T' if (x + y) % 2 else 't'
ln(g, 5, 4, 7, 9, 'T'); ln(g, 6, 4, 8, 9, 't')
for (x, y, c) in [(1, 14, 'g'), (0, 14, 'g'), (13, 14, 'g'), (14, 14, 'G'), (8, 14, 'g'), (6, 14, 'G'), (11, 8, 'g'), (12, 8, 'G'), (15, 12, 'g')]: g[y][x] = c
NEW['i_snare'] = [''.join(r) for r in g]
NEW['i_torchtrap'] = [
'........3.......',
'.......323......',
'......32123..3..',
'......31112.....',
'......32112.....',
'.......3223.....',
'NN....nmmmn.....',
'mn....nmnnN.....',
'Nn.....tlt......',
'nmnnnnntlt......',
'NNNNNNNtlt......',
'mn.....tlt......',
'Nn.....tll......',
'mn.....3........',
'Nn....3.3.2.....',
'mn...2..3.3.....']
g = grid()
for y in range(16):
    for x in range(16):
        d = math.hypot(x - 7.5, y - 7.5)
        if d <= 7.4: g[y][x] = 'U'
        if 6.2 <= d <= 7.4: g[y][x] = 'P'
pts = [(7.5 + 5.2 * math.cos(math.pi / 2 + k * math.pi / 3), 7.5 - 5.2 * math.sin(math.pi / 2 + k * math.pi / 3)) for k in range(6)]
for a in (0, 1):
    p = pts[a::2]
    for i in range(3):
        (x0, y0), (x1, y1) = p[i], p[(i + 1) % 3]
        ln(g, round(x0), round(y0), round(x1), round(y1), 'Y')
for (x, y) in [(7, 7), (8, 7), (7, 8), (8, 8)]: g[y][x] = 'P'
for (x, y) in [(7, 1), (8, 1), (1, 7), (14, 8)]: g[y][x] = '9'
NEW['i_magiccircle'] = [''.join(r) for r in g]
NEW['i_spearwall'] = [
'NnnN............',
'nmmn...........',
'NnnN.........m..',
'mnNn.........MM.',
'nmmntttttttttMMm',
'NnnN.........MM.',
'nNmn.........m..',
'NnnN............',
'nmmn.........m..',
'NnnN.........MM.',
'mnNntttttttttMMm',
'nmmN.........MM.',
'NnnN.........m..',
'nNmn............',
'NnnN............',
'nmmn............']
NEW['i_spearwall'] = [r.ljust(16, '.') for r in NEW['i_spearwall']]
NEW['i_lavapool'] = [
'................',
'.....w....w.....',
'......w..w......',
'...........2....',
'....1.....212...',
'...212.....2....',
'..NNN2NNNNNNNN..',
'.NNn33333333nNN.',
'Nn3322222222333N',
'N332211112122233',
'N322111221112223',
'N332212222222233',
'Nn3333232233333N',
'.Nnn33333333nnN.',
'..NNNNNNNNNNNN..',
'................']
NEW['i_roar'] = [
'................',
'..H.............',
'..Hh..........w.',
'..hgh....w.....w',
'.hgGGgh...w....w',
'hgGGKYgg...w...w',
'hgGgggggGg..w..w',
'hgggggWgWgW.w..w',
'hggggrrrrrr.w..w',
'hgggggWgWgW.w..w',
'.hggggggggg.w..w',
'..hhhgggg..w...w',
'....hhhh..w....w',
'..............w.',
'................',
'................']
NEW['i_bladecorridor'] = [
'.nnnnnnnnnnnnnn.',
'nmmmmmmmmmmmmmmN',
'nmKKKKKKKKKKKKnN',
'nMMMMMMKKKKKKKnN',
'nMMMMMMMWKKKKKnN',
'nxxxxxxKKKKKKKnN',
'nmKKKKKKKKKKKKnN',
'nmKKKKKKKMMMMMMN',
'nmKKKKKWMMMMMMMN',
'nmKKKKKKKxxxxxxN',
'nmKKKKKKKKKKKKnN',
'nMMMMMMKKKKKKKnN',
'nMMMMMMMWKKKKKnN',
'nxxxxxxKKKKrKKnN',
'nmKKKKKKKKrrKKnN',
'NNNNNNNNNNNNNNNN']
