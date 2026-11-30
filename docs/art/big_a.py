"""★★モンスター（20×20）"""
import json, sys
from bigbase import *

# ---------- 共通の体（色を変えて使い回す） ----------
def ghost_body(f, mat='ghost', hair=None):
    c = C()
    y = -1 if f else 0
    c.ellipse(8.4, 6.4 + y, 4.9, 4.6, mat)
    wob = 1 if f else 0
    c.poly([(3.6, 8 + y), (13.2, 8 + y), (12, 11.4 + y), (9, 12.6 + y + wob), (6, 13.8 + y - wob), (2.4, 14 + y), (1.2, 12.6 + y), (3.4, 11.2 + y)], mat)
    c.poly([(12.4, 8.2 + y), (15.2, 9.4 + y), (12.6, 10.6 + y)], mat)
    if hair:
        c.poly([(4.2, 3.4 + y), (8, 1.6 + y), (6.4, 4.6 + y), (4.6, 9 + y), (2.0, 12.4 + y), (2.6, 7.4 + y)], hair)
    g = grid(c.render(sep={(hair, mat)} if hair else ()))
    D2(g, [(9, 5 + y), (12, 5 + y)], 'K')
    return g, y

def golem_body(f, body='metal', arm='steel', moss='green', eye='B', core=('B', 'b')):
    c = C()
    a = -1 if f else 0
    c.rect(5, 12, 6, 14, arm); c.rect(9, 12, 10, 14, arm)
    c.rect(4, 6, 11, 11, body)
    c.rect(1, 6 + a, 3, 11 + a, arm); c.rect(12, 6 + a, 14, 11 + a, arm)
    c.rect(5, 2, 10, 5, body)
    c.rect(5, 1, 10, 1, moss); c.rect(1, 5 + a, 3, 5 + a, moss); c.rect(12, 5 + a, 14, 5 + a, moss)
    g = grid(c.render(sep={(arm, body), (moss, body), (moss, arm), (body, arm)}))
    D(g, [(6, 4), (9, 4)], eye); D(g, [(6.5, 4), (9.5, 4)], eye)
    D(g, [(7.5, 7.6), (7.5, 9.4), (6.6, 8.5), (8.4, 8.5)], core[0]); D(g, [(7.5, 8.5)], core[1])
    for (x, y) in [(2, 8 + a), (13, 9 + a), (6, 10), (9, 7)]:
        D(g, [(x, y)], 'N', only='MmnN' if body == 'metal' else None)
    return g

def dragon_body(f, body='blue', wing='purple', belly='gold', horn='bone'):
    c = C()
    w = -2 if f else 0
    c.poly([(6.6, 8.6), (3.2, 3.4 + w), (5.6, 4.4 + w), (6.6, 2.4 + w), (8, 5 + w * .5), (8.8, 8.4)], wing)
    c.poly([(4.4, 11), (1.6, 12.6), (0.6, 11), (1.4, 9), (2.6, 10.2), (4.8, 9.6)], body)
    c.rect(5, 13, 6, 14, body); c.rect(9, 13, 10, 14, body)
    c.ellipse(7.6, 10.8, 3.8, 2.8, body)
    c.ellipse(8.6, 11.6, 2.1, 2, belly)
    c.poly([(8.6, 9), (10, 6.6), (12.2, 8), (10.8, 10.2)], body)
    c.ellipse(11.6, 6, 3, 2.6, body)
    c.poly([(12.6, 5.6), (15.8, 6.6), (15.8, 8.4), (12.4, 8.6)], body)
    c.poly([(10, 4.4), (9.2, 1.6), (11, 3.8)], horn)
    c.poly([(12, 4), (12.4, 1.4), (13.2, 4)], horn)
    g = grid(c.render(sep={(wing, body), (belly, body), (horn, body)}))
    D(g, [(12, 5)], 'W'); D2(g, [(12, 6)], 'K')
    D(g, [(15, 7)], R4[body][2] if body in R4 else 'v')
    D(g, [(13, 8), (14, 8)], R4[body][2] if body in R4 else 'v')
    D(g, [(14, 9)], 'W')
    for (x, yy) in [(5, 4 + w), (6, 5 + w), (7, 6)]:
        D(g, [(x, yy)], R4[wing][0] if wing in R4 else 'P', only=R4.get(wing, 'PpuU'))
    return g

def zombie_body(f, skin='zom', cloth='blue', pants='wood'):
    c = C()
    y = 1 if f else 0
    if f == 0:
        c.rect(6, 12, 6, 14, pants); c.rect(9, 12, 9, 14, pants)
    else:
        c.rect(5, 12, 5, 14, pants); c.rect(9, 12, 10, 13, pants); c.rect(10, 14, 10, 14, pants)
    c.rect(5, 8, 10, 11, cloth)
    c.rect(10, 8 + y, 14, 9 + y, skin)
    c.ellipse(8.2, 4.8, 3.3, 3.1, skin)
    g = grid(c.render(sep={(cloth, skin), (pants, cloth)}))
    return g

def orc_body(f, skin='green', armor='brown', blade='steel'):
    c = C()
    y = 1 if f else 0
    c.rect(13, 3 + y, 13, 12, 'wood')
    c.poly([(13.4, 2.6 + y), (15.8, 1.6 + y), (15.8, 7 + y), (13.4, 6 + y)], blade)
    if f == 0:
        c.rect(5, 13, 6, 14, 'wood'); c.rect(9, 13, 10, 14, 'wood')
    else:
        c.rect(4, 13, 5, 14, 'wood'); c.rect(10, 13, 11, 14, 'wood')
    c.ellipse(7.6, 10.8, 4.2, 2.9, armor)
    c.ellipse(4, 8.8, 1.8, 1.5, 'steel')
    c.rect(11, 9, 12, 11, skin)
    c.ellipse(7.8, 5.2, 3.6, 3.3, skin)
    c.rect(5, 6, 11, 8, skin)
    c.poly([(4.6, 4.4), (2.6, 3.2), (4.6, 6.4)], skin)
    g = grid(c.render(sep={(armor, skin), ('steel', armor), ('wood', armor), ('steel', skin), (blade, 'wood')}))
    dk = R4[skin][3]
    D(g, [(7, 0), (6, 1), (7, 1), (8, 1)], 'K')
    D2(g, [(8, 5), (10, 5)], 'r')
    D(g, [(8, 4), (9, 4), (10, 4)], dk)
    for x in range(7, 11):
        D(g, [(x, 7)], dk)
    D(g, [(7, 6), (10, 6)], 'E')
    for x in range(4, 12):
        D(g, [(x, 11)], 'O', only=R4[armor])
    D(g, [(7, 11)], 'Y')
    return g

# ---------- ★★ 個別 ----------
def mandrake(f=0):
    c = C()
    a = -1 if f else 0
    c.ellipse(8, 10.6, 3.6, 3.6, 'brown')
    c.poly([(6, 13), (4.6, 15), (6.6, 14.2)], 'brown'); c.poly([(10, 13), (11.4, 15), (9.4, 14.2)], 'brown')
    c.poly([(4.6, 9.6), (1.6, 7.6 + a * 2), (2.2, 9.6 + a), (4.8, 11)], 'brown'); c.poly([(11.4, 9.6), (14.4, 7.6 + a * 2), (13.8, 9.6 + a), (11.2, 11)], 'brown')
    c.poly([(7.6, 7.4), (3.0, 3.6), (1.0, 4.6), (4.4, 7.2)], 'green'); c.poly([(8.4, 7.4), (13, 3.6), (15, 4.6), (11.6, 7.2)], 'green')
    c.rect(7, 4, 8, 7, 'green')
    c.ellipse(8, 2.6, 2.4, 1.8, 'purple')
    g = grid(c.render(sep={('green', 'brown'), ('purple', 'green')}))
    D(g, [(8, 2)], 'Y'); D(g, [(7, 2)], 'P', only='pu')
    D2(g, [(6.6, 10), (9.4, 10)], 'K')
    D(g, [(7.4, 12), (8.6, 12)], 'r'); D(g, [(8, 12.6)], 'Q')
    D(g, [(5, 11), (11, 11)], 'R', only='Ttl')
    for (x, y) in [(3, 5), (12, 5)]:
        D(g, [(x, y)], 'H', only='Ggh')
    return finish(g, False)

def grizzly(f=0):
    c = C()
    c.ellipse(7.2, 10.8, 4.6, 3.8, 'brown')
    c.ellipse(8.6, 5.4, 3.2, 2.9, 'brown')
    c.ellipse(6.6, 2.6, 1.3, 1.2, 'brown'); c.ellipse(10.2, 2.4, 1.3, 1.2, 'brown')
    c.ellipse(11.8, 6.6, 1.9, 1.3, 'bone')
    c.ellipse(7.6, 11.6, 2.4, 2.4, 'bone')
    c.rect(4, 14, 6, 14, 'brown'); c.rect(8, 14, 10, 14, 'brown')
    if f == 0:
        c.poly([(10.0, 9.0), (13.6, 8.0), (14.8, 9.4), (11.2, 11.4)], 'brown')
        c.poly([(4.2, 8.6), (1.4, 6.0), (2.8, 5.0), (5.6, 7.4)], 'brown')
    else:
        c.poly([(10.0, 9.4), (14.6, 10.8), (14.2, 12.4), (10.4, 12.0)], 'brown')
        c.poly([(4.2, 9.0), (1.4, 10.6), (2.0, 12.2), (5.0, 11.2)], 'brown')
    g = grid(c.render(sep={('bone', 'brown')}))
    D2(g, [(10, 4.4)], 'K'); D(g, [(10, 4)], 'W'); D(g, [(13.2, 6.2)], 'K')
    D(g, [(11, 7.2), (12, 7.2)], 'l', only='Eef')
    D(g, [(6.6, 2.6), (10.2, 2.4)], 'L', only='Ttl')
    claws = [(14, 8.2), (14.8, 9.2), (1.4, 5.6), (2.4, 5.0)] if f == 0 else [(14.8, 11), (14.2, 12.2), (1.4, 11), (1.6, 12)]
    D(g, claws, 'W', only='Ttl')
    return finish(g, False)

def hornet(f=0):
    c = C()
    wy = 1 if f else 0
    c.ellipse(5.4, 9.0, 3.8, 2.6, 'gold')
    c.poly([(1.2, 10.4), (2.6, 9.0), (2.6, 11.0)], 'steel')
    c.ellipse(9.8, 8.0, 1.8, 1.9, 'brown')
    c.ellipse(12.6, 7.6, 2.2, 2.1, 'gold')
    c.ellipse(7.6, 4.4 + wy, 1.8, 2.4, 'white'); c.ellipse(10.4, 4.6 + wy, 1.5, 2.0, 'white')
    g = grid(c.render(sep={('brown', 'gold'), ('white', 'gold'), ('white', 'brown')}))
    for x in (4, 6):
        for y in range(6, 12):
            D(g, [(x, y)], 'L', only='Yyo')
    D(g, [(13, 7), (14, 7), (13, 8), (14, 8)], 'K', only='Yyo')
    D(g, [(13, 7)], 'W')
    return finish(g, True)

def minerghost(f=0):
    g, y = ghost_body(f)
    n = N()
    D(g, [(9, 8 + y), (10, 8 + y), (11, 8 + y)], 'J')
    top = min(yy for yy in range(n) if any(ch not in '.#' for ch in g[yy]))
    c = C()
    c.ellipse(8.4, 2.6 + y, 4.6, 2.0, 'gold', clip=lambda xx, yy: yy <= 3 + y)
    c.rect(3, 3 + y, 14, 3 + y, 'gold')
    hg = grid(c.render())
    for yy in range(n):
        for xx in range(n):
            if hg[yy][xx] != '.': g[yy][xx] = hg[yy][xx]
    D(g, [(13, 2 + y)], 'W'); D(g, [(14, 2 + y)], 'W')
    D(g, [(9, 5.8 + y), (12, 5.8 + y)], 'K', only='CcjJ')
    return finish(g, True)

def cartmimic(f=0):
    c = C()
    op = 1 if f else 0
    c.poly([(1.2, 5.4 - op), (14.8, 5.4 - op), (13.4, 8.2 - op * .5), (2.6, 8.2 - op * .5)], 'brown')
    c.poly([(2.6, 8.6), (13.4, 8.6), (12.6, 12.4), (3.4, 12.4)], 'brown')
    c.ellipse(5, 13.2, 1.6, 1.6, 'steel'); c.ellipse(11, 13.2, 1.6, 1.6, 'steel')
    g = grid(c.render(sep={('steel', 'brown')}))
    R(g, 3, 8 - op, 12, 8, 'Q')
    for x in range(3, 13, 2):
        D(g, [(x, 8 - op)], 'E'); D(g, [(x + 1, 8)], 'E')
    D(g, [(7, 9), (8, 9)], 'r')
    for yy in (6 - op, 10):
        R(g, 2, yy, 13, yy, 'n', only='Ttl')
    D(g, [(5, 6 - op), (10, 6 - op)], 'Y')
    D2(g, [(6, 4.6 - op), (9, 4.6 - op)], 'Y', only='TtlL')
    return finish(g, True)

def rockworm(f=0):
    c = C()
    c.ellipse(8, 14.8, 6.8, 1.8, 'brown', clip=lambda x, y: y <= 14)
    ph = 0.9 if f else 0
    rings = []
    for i, y in enumerate([13.0, 11.4, 9.8, 8.2]):
        x = 7.4 + 1.6 * math.sin(i * 0.9 + ph)
        c.ellipse(x, y, 3.0, 1.6, 'gray', clip=lambda xx, yy: yy <= 13)
        rings.append((x, y))
    hx = 7.6 + 1.6 * math.sin(4 * 0.9 + ph)
    c.ellipse(hx, 4.6, 3.8, 3.4, 'gray')
    g = grid(c.render(sep={('gray', 'brown')}))
    for (x, y) in rings:
        for xx in range(int(x - 2.4), int(x + 3)):
            D(g, [(xx, y + 1)], 'V', only='mnN')
    cx = hx
    for (dx, dy) in [(-1, -1), (0, -1), (1, -1), (-1, 0), (0, 0), (1, 0), (-1, 1), (0, 1), (1, 1)]:
        D(g, [(cx + dx, 5 + dy)], 'Q')
    D(g, [(cx, 5)], 'r')
    for (dx, dy) in [(-2, 0), (2, 0), (0, -2), (0, 2), (-2, -1), (2, 1), (-1, -2), (1, 2)]:
        D(g, [(cx + dx, 5 + dy)], 'W')
    return finish(g, True)

def orc(f=0):
    return finish(orc_body(f), False)

def troll(f=0):
    return finish(orc_body(f, skin='zom', armor='brown', blade='wood'), False)

def eye(f=0):
    c = C()
    y = -1 if f else 0
    wl = [(4.2, 6.4 + y), (0.4, 3.6 + y + (-1 if f else 1)), (0.6, 7.4 + y), (1.6, 6.8 + y), (2, 9.4 + y), (3.4, 8.6 + y), (4.6, 10 + y)]
    c.poly(wl, 'purple'); c.poly([(16 - x, yy) for (x, yy) in wl], 'purple')
    c.ellipse(8, 7.4 + y, 5, 4.6, 'white')
    c.ellipse(8.8, 7.4 + y, 2.6, 2.6, 'red')
    c.flat.add('red')
    g = grid(c.render(sep={('purple', 'white')}))
    n = N()
    for ry in range(n):
        for x in range(n):
            if g[ry][x] == 'r' and any(0 <= x + dx < n and 0 <= ry + dy < n and g[ry + dy][x + dx] in 'Wwx' for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                g[ry][x] = 'q'
    R(g, 8, 7 + y, 9, 8 + y, 'K')
    D(g, [(8, 6.4 + y)], 'W')
    D(g, [(4, 6 + y), (4, 8 + y), (5, 9 + y), (12, 9 + y), (11.6, 5.4 + y)], 'R', only='Wwx')
    return finish(g, False)

def croc(f=0):
    c = C()
    op = 1 if f else 0
    c.poly([(0.2, 11.6), (3, 9.6), (9, 8.6), (10.4, 9.4), (10.4, 13.6), (1.6, 13.4)], 'green')
    c.poly([(9.4, 8.8), (15.8, 9.8 - op * 2), (15.8, 11.4 - op), (10, 11.4)], 'green')
    c.poly([(9.8, 11.6), (15.4, 11.8 + op), (15.2, 13.2 + op), (9.8, 13.4)], 'green')
    c.ellipse(10.2, 8.2, 1.6, 1.4, 'green')
    c.rect(3, 13, 4, 14, 'green'); c.rect(7, 13, 8, 14, 'green')
    g = grid(c.render())
    D(g, [(10, 7.4)], 'Y'); D(g, [(10.8, 7.4)], 'K')
    for x in range(11, 16):
        D(g, [(x, 11.2)], 'Q' if op else 'H', only='GghH')
    for x in range(11, 16, 2):
        D(g, [(x, 10.4 - op)], 'W', only='GghH'); D(g, [(x + .6, 12 + op)], 'W', only='GghHQ')
    for (x, y) in [(2, 10.4), (4, 9.6), (6, 9.2), (8, 9)]:
        D(g, [(x, y)], 'H', only='GghH')
    D(g, [(3, 14), (7, 14)], 'W', only='GghH')
    return finish(g, True)

def wisp(f=0):
    c = C()
    if f == 0:
        pts = [(8, 1.2), (10.6, 5), (12, 9), (11, 12.6), (8, 14), (5, 12.6), (4, 9), (5.6, 6), (6.6, 7.6)]
    else:
        pts = [(9.4, 1.6), (11, 5.4), (12, 9.4), (10.8, 12.8), (8, 14), (5.2, 12.6), (4.2, 9), (6, 4.6), (7, 7)]
    c.poly(pts, 'ghost')
    c.ellipse(8, 10.2, 2.6, 2.8, 'white')
    c.flat.add('white')
    g = grid(c.render(sep={('white', 'ghost')}))
    D2(g, [(7, 9.6), (9, 9.6)], 'B'); D(g, [(8, 11.8)], 'b')
    return finish(g, False)

def swampsnake(f=0):
    c = C()
    up = -1 if f else 0
    c.ellipse(6.4, 12.4, 5.4, 2.4, 'green')
    c.poly([(8, 12), (10, 8 + up), (12.4, 7 + up), (12.6, 10), (10.6, 12.6)], 'green')
    c.ellipse(12.4, 6 + up, 2.4, 1.9, 'green')
    c.poly([(13, 5.2 + up), (15.6, 6 + up), (15.4, 7.4 + up), (13, 7.2 + up)], 'green')
    g = grid(c.render())
    D(g, [(13, 5.4 + up)], 'Y'); D(g, [(13.8, 5.4 + up)], 'K')
    if f == 0: D(g, [(15.6, 7.8)], 'r')
    for (x, y) in [(3, 13), (5, 14), (7, 13), (9, 14), (11, 10)]:
        D(g, [(x, y)], 'y', only='GghH')
    for (x, y) in [(2, 11), (5, 11), (8, 11), (11, 8 + up)]:
        D(g, [(x, y)], 'H', only='Ggh')
    return finish(g, True)

def vampire(f=0):
    c = C()
    w = 1 if f else 0
    c.poly([(5.6, 4), (0.6, 1.4 + w), (0.4, 12.6), (3.4, 11.4), (5.6, 13.6)], 'red')
    c.poly([(10.4, 4), (15.4, 1.4 + w), (15.6, 12.6), (12.6, 11.4), (10.4, 13.6)], 'red')
    c.rect(6, 9, 9, 14, 'dark')
    c.ellipse(8, 5.6, 2.8, 3.0, 'white')
    c.poly([(5.0, 4.4), (8, 0.8), (11, 4.4), (8, 3.2)], 'dark')
    c.poly([(5, 8.6), (11, 8.6), (9.8, 10.4), (6.2, 10.4)], 'gold')
    g = grid(c.render(sep={('dark', 'red'), ('white', 'red'), ('gold', 'dark'), ('dark', 'white'), ('white', 'dark')}))
    for x in range(1, 5):
        D(g, [(x + 1.4, 4 + x * 2)], 'Q', only='RrqQ')
        D(g, [(15 - x - 1.4, 4 + x * 2)], 'Q', only='RrqQ')
    D2(g, [(6.8, 5.6), (9.2, 5.6)], 'r')
    D(g, [(7.4, 7.6), (8.6, 7.6)], 'W'); D(g, [(8, 7.2)], 'x')
    D(g, [(8, 9.4)], 'r')
    return finish(g, False)

def mummy(f=0):
    g = zombie_body(f, skin='bone', cloth='bone', pants='bone')
    n = N()
    for y in range(n):
        for x in range(n):
            if g[y][x] in 'Eef' and (x + 2 * y) % 5 == 0: g[y][x] = 'F'
    D2(g, [(8, 4.4)], 'K'); D2(g, [(10, 4.4)], 'Y')
    D(g, [(9, 6.4), (10, 6.4)], 'F')
    return finish(g, False)

def banshee(f=0):
    g, y = ghost_body(f, 'white', 'purple')
    R(g, 10, 7.6 + y, 11, 8.6 + y, 'K')
    D(g, [(7, 7 + y)], 'q')
    return finish(g, False)

def mimic(f=0):
    c = C()
    op = 1 if f else 0
    c.rect(1, 4 - op, 14, 6 - op, 'brown')
    c.rect(1, 11, 14, 14, 'brown')
    c.rect(7, 4 - op, 8, 6 - op, 'gold'); c.rect(7, 12, 8, 14, 'gold')
    c.rect(1, 7 - op, 14, 7 - op, 'gold'); c.rect(1, 10, 14, 10, 'gold')
    c.rect(1, 8 - op, 14, 9, 'red')
    g = grid(c.render(sep={('gold', 'brown'), ('red', 'gold'), ('brown', 'gold')}))
    R(g, 2, 8 - op, 13, 9, 'Q')
    for x in range(2, 14, 2):
        D(g, [(x, 8 - op)], 'E'); D(g, [(x + 1, 9)], 'E')
    if op:
        D(g, [(6, 8.4), (7, 8.4), (8, 8.6), (9, 8.6)], 'r')
    else:
        D(g, [(6, 8.6), (7, 8.6)], 'r')
    D2(g, [(3.4, 8.4 - op), (11.6, 8.4 - op)], 'Y', only='Q')
    D(g, [(7.5, 13)], 'O')
    return finish(g, False)

def golem(f=0):
    return finish(golem_body(f), False)

def gargoyle(f=0):
    c = C()
    w = -1 if f else 0
    c.poly([(5.6, 8), (0.4, 2.4 + w), (0.8, 6 + w), (0.4, 9.6), (2.6, 9), (3.6, 10.6), (5.4, 10.4)], 'steel')
    c.poly([(10.4, 8), (15.6, 2.4 + w), (15.2, 6 + w), (15.6, 9.6), (13.4, 9), (12.4, 10.6), (10.6, 10.4)], 'steel')
    c.rect(5, 12, 6, 14, 'gray'); c.rect(9, 12, 10, 14, 'gray')
    c.ellipse(8, 10.4, 3.4, 2.8, 'gray')
    c.ellipse(8, 5.6, 2.9, 2.5, 'gray')
    c.poly([(5.8, 4.4), (4.4, 1.4), (6.8, 3.6)], 'bone')
    c.poly([(10.2, 4.4), (11.6, 1.4), (9.2, 3.6)], 'bone')
    g = grid(c.render(sep={('steel', 'gray'), ('bone', 'gray')}))
    D2(g, [(6.6, 5.2), (9.4, 5.2)], 'B')
    D(g, [(7.4, 7.2), (8.6, 7.2)], 'W')
    for x in (5, 6, 9, 10):
        D(g, [(x, 14)], 'f' if x in (5, 9) else 'e')
    for (x, yy) in [(2, 4 + w), (13, 4 + w), (3, 6), (12, 6)]:
        D(g, [(x, yy)], 'm', only='mnNV')
    D(g, [(7, 10), (8, 11)], 'N')
    return finish(g, False)

def ifrit(f=0):
    c = C()
    sw = 1 if f else 0
    c.poly([(5, 10), (11, 10), (10, 12.6), (7 + sw, 14.8), (5.6 - sw, 13.6), (6.4, 12.4)], 'fire')
    c.ellipse(8, 8.4, 3.6, 2.6, 'red')
    c.ellipse(8.4, 4.4, 2.4, 2.3, 'red')
    c.ellipse(3.6, 7.6, 1.4, 1.8, 'red'); c.ellipse(12.6, 7.6, 1.4, 1.8, 'red')
    c.poly([(6.6, 3), (5, 0.4), (7.6, 2.2)], 'bone'); c.poly([(10.2, 3), (11.8, 0.4), (9.2, 2.2)], 'bone')
    c.rect(2, 9, 3, 10, 'red'); c.rect(13, 9, 14, 10, 'red')
    c.flat.add('fire')
    g = grid(c.render(sep={('fire', 'red'), ('bone', 'red')}))
    D2(g, [(7.6, 4), (9.6, 4)], 'Y'); D(g, [(8.4, 5.8), (9.4, 5.8)], 'Q', only='RrqQ'); D(g, [(8.8, 5.8)], 'W')
    D(g, [(7, 8), (9, 8)], 'q', only='Rr')
    D(g, [(2, 10), (3, 10), (13, 10), (14, 10)], 'Y', only='RrqQ')
    for (x, y) in [(7, 12), (8, 13)]:
        D(g, [(x, y)], '1', only='234')
    return finish(g, False)

def lavagolem(f=0):
    g = golem_body(f, body='brown', arm='wood', moss='fire', eye='1', core=('1', '2'))
    n = N()
    for y in range(n):
        for x in range(n):
            if g[y][x] in 'TtlL' and (x * 5 + y * 3) % 7 == 0: g[y][x] = '2'
    return finish(g, False)

def firedrake(f=0):
    return finish(dragon_body(f, 'red', 'gold', 'bone', 'bone'), False)

def witch(f=0):
    c = C()
    y = 1 if f else 0
    c.rect(13, 3 - y, 13, 14, 'wood')
    c.ellipse(13.5, 1.8 - y, 1.6, 1.6, 'slime')
    c.poly([(3.4, 11), (11, 11), (12.4, 14.9), (2.2, 14.9)], 'purple')
    c.rect(3, 11, 11, 12, 'purple')
    c.rect(11, 10 - y, 12, 11 - y, 'purple')
    c.ellipse(3.6, 9, 1.8, 2.8, 'orange')
    c.rect(4, 7, 10, 10, 'gob')
    c.poly([(10, 8.4), (12.6, 9.2), (10, 10)], 'gob')
    c.poly([(1.6, 6.8), (10.8, 6.8), (10.8, 7.4), (1.6, 7.4)], 'purple')
    c.poly([(3.6, 6.6), (5.4, 1.2), (3.2, 0.6), (6.8, 0.4), (8.6, 6.6)], 'purple')
    c.rect(3, 5, 8, 5, 'gold')
    c.flat.add('slime')
    g = grid(c.render(sep={('gob', 'purple'), ('orange', 'gob'), ('orange', 'purple'), ('wood', 'purple'), ('purple', 'gob'), ('gold', 'purple'), ('purple', 'gold')}))
    D(g, [(4, 7), (5, 7), (6, 7), (7, 7), (8, 7), (9, 7)], 'z', only='DdzZ')
    D2(g, [(7.6, 8)], 'K')
    D(g, [(7, 10.4), (8, 10.4)], 'Z', only='DdzZ'); D(g, [(7.6, 10.4)], 'W', only='DdzZ')
    D(g, [(12.6, 9.6 - y), (13.4, 9.6 - y)], 'd')
    D(g, [(13, 1.2 - y)], 'A')
    for x in range(3, 12):
        D(g, [(x, 14.4)], 'U', only='Ppu')
    return finish(g, True)

def shadow(f=0):
    c = C()
    y = -1 if f else 0
    c.poly([(8, 0.4 + y), (11.8, 4.6 + y), (12, 7.6 + y), (4, 7.6 + y), (4.2, 4.6 + y)], 'dark')
    tail = [(4.2, 6.6 + y), (11.8, 6.6 + y), (12.4, 10 + y), (11.2, 13.8 + y), (9.8, 12 + y), (8, 14.8 + y), (6.2, 12 + y), (4.8, 13.8 + y), (3.6, 10 + y)]
    if f:
        tail = [(4.2, 6.6 + y), (11.8, 6.6 + y), (12.4, 10 + y), (10.4, 14 + y), (9.2, 12.2 + y), (7.2, 14.8 + y), (5.8, 12.4 + y), (4, 13.4 + y), (3.6, 10 + y)]
    c.poly(tail, 'dark')
    c.poly([(4.6, 7.6 + y), (1.8, 10.6 + y), (2.4, 12.4 + y), (3.6, 11.2 + y), (5.2, 9.6 + y)], 'dark')
    c.poly([(11.4, 7.6 + y), (14.2, 10.6 + y), (13.6, 12.4 + y), (12.4, 11.2 + y), (10.8, 9.6 + y)], 'dark')
    c.ellipse(8, 5.4 + y, 2.6, 1.6, 'red')
    g = grid(c.render())
    n = N()
    for yy in range(n):
        for xx in range(n):
            if g[yy][xx] in 'RrqQ': g[yy][xx] = 'K'
    D2(g, [(6.6, 5 + y)], 'Y'); D2(g, [(9.4, 5 + y)], 'Y')
    D(g, [(7.2, 5 + y), (8.8, 5 + y)], '2')
    D(g, [(2, 12 + y), (13.6, 12 + y)], 'x')
    return finish(g, False)

def dryad(f=0):
    c = C()
    y = 1 if f else 0
    c.poly([(5, 8.4), (10.4, 8.4), (12, 14.9), (3.2, 14.9)], 'brown')
    c.ellipse(5.8, 6.4, 3.4, 3.8, 'green')
    c.ellipse(8.6, 5.6, 2.4, 2.3, 'skin')
    c.ellipse(7.0, 2.8, 3.6, 2.0, 'green')
    c.rect(11, 9 + y, 12, 10 + y, 'skin')
    g = grid(c.render(sep={('skin', 'brown'), ('green', 'skin'), ('green', 'brown'), ('skin', 'green')}))
    D2(g, [(9.2, 5.2)], 'K'); D(g, [(10, 7)], 'q', only='Ssk')
    for (x, yy) in [(4, 3), (9, 2), (3, 6), (6, 1.6)]:
        D(g, [(x, yy)], 'R')
    D(g, [(5, 3)], 'W')
    for (x, yy) in [(6, 10), (8, 12), (5, 13), (9, 10)]:
        D(g, [(x, yy)], 'g', only='TtlL')
    return finish(g, False)

def sphinx(f=0):
    c = C()
    t = 1 if f else 0
    c.poly([(0.6, 12), (2, 9.6), (9, 9.2), (11, 11), (11.6, 14.6), (1, 14.6)], 'gold')
    c.rect(11, 13, 14, 14, 'gold')
    c.poly([(8.6, 2.4), (13.4, 2.4), (14.4, 9.6), (7.6, 9.6)], 'blue')
    c.ellipse(11.4, 5.8, 2.2, 2.6, 'skin')
    c.poly([(1.4, 10.4), (0.2, 7 - t), (1.2, 6.4 - t), (2.4, 9.6)], 'gold')
    g = grid(c.render(sep={('skin', 'blue'), ('blue', 'gold')}))
    n = N()
    for yy in range(n):
        if (yy // max(1, round(Size.s))) % 2 == 0:
            for xx in range(n):
                if g[yy][xx] in 'BbvV' and xx >= pt(7, 0)[0]: g[yy][xx] = 'Y'
    D2(g, [(12, 5)], 'K'); D(g, [(11.4, 7)], 'q', only='Ssk')
    D(g, [(13, 14), (14, 14)], 'o', only='Yy')
    return finish(g, True)

def ancientweapon(f=0):
    c = C()
    a = -1 if f else 0
    c.rect(3, 4, 11, 11, 'steel')
    c.poly([(11, 6 + a), (15.6, 5.4 + a), (15.6, 8.4 + a), (11, 8 + a)], 'steel')
    c.rect(2, 12, 12, 14, 'dark')
    c.rect(5, 2, 9, 3, 'gold')
    g = grid(c.render(sep={('dark', 'steel'), ('gold', 'steel')}))
    R(g, 6, 7, 7, 8, 'B'); D(g, [(6, 7)], 'W')
    for x in range(3, 12, 2):
        D(g, [(x, 13)], 'n', only='puUV')
    D(g, [(4, 5), (10, 5), (4, 10), (10, 10)], 'Y', only='mnNV')
    if f: D(g, [(15.4, 6 + a), (15.4, 7 + a)], 'r')
    return finish(g, False)

def pharaoh(f=0):
    g, y = ghost_body(f, 'gold')
    n = N()
    top = min(yy for yy in range(n) if any(ch not in '.#' for ch in g[yy]))
    for yy in range(top, top + int(5 * Size.s)):
        if ((yy - top) // max(1, round(Size.s))) % 2 == 1:
            for xx in range(n):
                if g[yy][xx] in 'YyoO': g[yy][xx] = 'b'
    for yy in range(n):
        for xx in range(n):
            if g[yy][xx] == 'K': g[yy][xx] = 'B'
    D(g, [(10, 8 + y), (11, 8 + y)], 'O')
    return finish(g, False)

def wyvern(f=0):
    c = C()
    c.ellipse(7, 9.6, 3.6, 2.2, 'green')
    c.poly([(3.6, 9.4), (0.2, 12.4), (1.6, 13), (4.4, 11)], 'green')
    c.poly([(0, 13.2), (1.6, 12.4), (1.2, 14.4)], 'red')
    c.poly([(9.6, 9), (11.6, 5.6), (13, 6.2), (11.2, 10.4)], 'green')
    c.ellipse(13, 5.2, 1.8, 1.5, 'green')
    c.poly([(13.6, 4.6), (15.8, 5.4), (15.6, 6.6), (13.6, 6.2)], 'green')
    if f == 0:
        c.poly([(6, 8.4), (2.6, 1.4), (6.4, 3.4), (8, 0.8), (9.6, 7.8)], 'teal')
    else:
        c.poly([(6, 9.2), (1.2, 6.4), (4.8, 6.0), (5.4, 3.8), (9.4, 8.8)], 'teal')
    c.rect(6, 12, 6, 13, 'green'); c.rect(9, 12, 9, 13, 'green')
    g = grid(c.render(sep={('teal', 'green'), ('red', 'green')}))
    D(g, [(13, 4.4)], 'Y'); D(g, [(13.8, 4.4)], 'K')
    D(g, [(6, 11), (7, 11), (8, 11)], 'y', only='GghH')
    return finish(g, True)

def earthdragon(f=0):
    g = dragon_body(f, 'brown', 'green', 'gold', 'bone')
    n = N()
    for x in range(pt(3, 0)[0], pt(9, 0)[0]):
        for y in range(n):
            if g[y][x] in 'TtlL':
                if y - 1 >= 0 and g[y - 1][x] == '#' and x % 2 == 1:
                    g[y - 1][x] = 'n'
                break
    return finish(g, True)

def dragonzombie(f=0):
    g = dragon_body(f, 'zom', 'bone', 'bone', 'bone')
    n = N()
    for y in range(pt(0, 9)[1], n):
        for x in range(n):
            if g[y][x] in 'EefF': g[y][x] = 'F' if x % 2 else 'e'
    for y in range(n):
        for x in range(n):
            if g[y][x] == 'W': g[y][x] = 'R'
    for (x, y) in [(5, 5), (6, 4)]:
        X, Y = pt(x, y)
        if g[Y][X] in 'EefF': g[Y][X] = '.'
    return finish(g, True)

ALL = [('mandrake', mandrake), ('grizzly', grizzly), ('hornet', hornet), ('minerghost', minerghost), ('cartmimic', cartmimic),
       ('rockworm', rockworm), ('orc', orc), ('eye', eye), ('troll', troll), ('croc', croc), ('wisp', wisp), ('swampsnake', swampsnake),
       ('vampire', vampire), ('mummy', mummy), ('banshee', banshee), ('mimic', mimic), ('golem', golem), ('gargoyle', gargoyle),
       ('ifrit', ifrit), ('lavagolem', lavagolem), ('firedrake', firedrake), ('witch', witch), ('shadow', shadow), ('dryad', dryad),
       ('sphinx', sphinx), ('ancientweapon', ancientweapon), ('pharaoh', pharaoh), ('wyvern', wyvern), ('earthdragon', earthdragon),
       ('dragonzombie', dragonzombie)]

if __name__ == '__main__':
    set_size(20)
    S = {}
    for name, fn in ALL:
        S['m_' + name + '0'] = fn(0); S['m_' + name + '1'] = fn(1)
    for k, v in S.items():
        assert len(v) == 20 and all(len(r) == 20 for r in v), k
    json.dump(S, open(sys.argv[1], 'w'))
    print(len(S))
