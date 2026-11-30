"""大きいモンスター（★★=20、★★★=24）用の共通道具。座標は16マス基準で書く"""
import math
from mlib import *

class Size:
    n = 20
    s = 20 / 16

def set_size(n):
    Size.n, Size.s = n, n / 16

def C():
    return SCanvas(Size.n)

def pt(x, y):
    s, n = Size.s, Size.n
    return (min(n - 1, int((x + .5) * s)), min(n - 1, int((y + .5) * s)))

def D(g, pts, ch, only=None):
    """16マス座標の点を、大きいサイズの1ドットとして置く"""
    put(g, [pt(x, y) for (x, y) in pts], ch, only)

def D2(g, pts, ch, only=None):
    """★★★では縦2ドット（目など）、★★では1ドット"""
    for (x, y) in pts:
        X, Y = pt(x, y)
        put(g, [(X, Y)], ch, only)
        if Size.n >= 24: put(g, [(X, Y + 1)], ch, only)

def R(g, x0, y0, x1, y1, ch, only=None):
    """16マス座標の長方形の範囲を塗る"""
    s, n = Size.s, Size.n
    for y in range(n):
        for x in range(n):
            if x0 * s <= x + .5 < (x1 + 1) * s and y0 * s <= y + .5 < (y1 + 1) * s:
                if only is None or g[y][x] in only: g[y][x] = ch

def rows_of(g):
    return ungrid(g)

def finish(g, outline=True):
    rows = ungrid(g)
    if outline: rows = reoutline(rows)
    return ground(rows)

def N():
    return Size.n
