# ch73 ★★★ の絵を描くための道具：図形（楕円・四角・線）を部品ごとに描き、部品ごとに光（左上）と影（右下）を付ける
from lib70 import outline, img, old, PAL
from PIL import Image, ImageDraw, ImageFont
class C:
    def __init__(s, w=24, h=24): s.w, s.h = w, h; s.g = [['.'] * w for _ in range(h)]
    def ok(s, x, y): return 0 <= x < s.w and 0 <= y < s.h
    def px(s, x, y, c):
        if s.ok(x, y): s.g[y][x] = c
    def pts(s, c, *ps):
        for x, y in ps: s.px(x, y, c)
    def get(s, x, y): return s.g[y][x] if s.ok(x, y) else '.'
    def rect(s, x0, y0, x1, y1, c):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1): s.px(x, y, c)
    def ell(s, cx, cy, rx, ry, c):
        for y in range(s.h):
            for x in range(s.w):
                if ((x - cx) / (rx + 0.5)) ** 2 + ((y - cy) / (ry + 0.5)) ** 2 <= 1: s.px(x, y, c)
    def line(s, x0, y0, x1, y1, c, wd=1):
        n = max(abs(x1 - x0), abs(y1 - y0), 1)
        for i in range(n + 1):
            x, y = round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n)
            for dx in range(wd):
                s.px(x + dx, y, c)
    def poly(s, c, ps):
        # 塗りつぶした多角形
        for y in range(s.h):
            for x in range(s.w):
                inside = False; j = len(ps) - 1
                for i in range(len(ps)):
                    xi, yi = ps[i]; xj, yj = ps[j]
                    if (yi > y + .5) != (yj > y + .5) and x + .5 < (xj - xi) * (y + .5 - yi) / (yj - yi) + xi: inside = not inside
                    j = i
                if inside: s.px(x, y, c)
    def text(s, x, y, rows, keep='.'):
        # 文字の絵を重ねる（'.' は透明）
        for j, r in enumerate(rows):
            for i, ch in enumerate(r):
                if ch != keep: s.px(x + i, y + j, ch)
    def part(s, draw, base, dark=None, light=None, rim=None):
        # 部品を別の紙に描いて陰影を付けてから重ねる。rim＝影の内側にもう1段の影
        t = C(s.w, s.h); draw(t)
        sh = [row[:] for row in t.g]
        for y in range(s.h):
            for x in range(s.w):
                if t.g[y][x] != base: continue
                e = lambda X, Y: t.get(X, Y) == '.'
                if dark and (e(x + 1, y) or e(x, y + 1)): sh[y][x] = dark
                elif light and (e(x - 1, y) or e(x, y - 1)): sh[y][x] = light
                elif rim and (e(x + 2, y) or e(x, y + 2)): sh[y][x] = rim
        for y in range(s.h):
            for x in range(s.w):
                if sh[y][x] != '.': s.g[y][x] = sh[y][x]
    def flip(s):
        for r in s.g: r.reverse()
        return s
    def rows(s): return [''.join(r) for r in s.g]
    def copy(s):
        n = C(s.w, s.h); n.g = [r[:] for r in s.g]; return n
def bob(rows, cut, dy=1):
    # 上の部分（cut 行より上）を dy 行下げる。足もとはそのまま
    w = len(rows[0]); res = list(rows)
    for y in range(cut - 1, -1, -1):
        res[y + dy] = rows[y] if y + dy < cut else merge(rows[y], rows[y + dy])
    for y in range(dy): res[y] = '.' * w
    return res
def merge(a, b):
    return ''.join(x if x != '.' else y for x, y in zip(a, b))
def fin(rows):
    W, H = len(rows[0]), len(rows)
    return outline(rows, W, H)
def sheet(items, path, k=7, bg='#262b44'):
    # items: [(label, [rows...])]
    import os
    jp = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
    font = ImageFont.truetype(jp, 14)
    ims = []
    for label, sps in items:
        tiles = [img(r, k) for r in sps]
        w = sum(t.width for t in tiles) + 8 * (len(tiles) + 1); h = max(t.height for t in tiles) + 30
        im = Image.new('RGB', (w, h), '#333c57'); x = 8
        for t in tiles: im.paste(t, (x, 4)); x += t.width + 8
        ImageDraw.Draw(im).text((8, h - 22), label, font=font, fill='#f4f4f4'); ims.append(im)
    W = 1400; x = y = 0; rowh = 0; pos = []
    for im in ims:
        if x + im.width > W: x = 0; y += rowh + 6; rowh = 0
        pos.append((x, y)); x += im.width + 6; rowh = max(rowh, im.height)
    out = Image.new('RGB', (W, y + rowh), '#1a1c2c')
    for im, p in zip(ims, pos): out.paste(im, p)
    out.save(path)
