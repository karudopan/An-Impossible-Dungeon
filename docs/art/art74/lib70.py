# ch70 描き直し用の共通部品：パレット、自動ふちどり、旧絵の読み出し、プレビュー
import re, json
from PIL import Image, ImageDraw, ImageFont
HTML = '/home/user/An-Impossible-Dungeon/prototype/index.html'
PAL = {'#':'#1a1c2c','K':'#26203a','S':'#ffdcb4','s':'#f0a878','k':'#c0705c','M':'#f4f4f4','m':'#b4c4d8','n':'#7484a8','N':'#4a5278',
'R':'#ff8a6a','r':'#e04850','q':'#a02c50','Q':'#5d275d','G':'#a7f070','g':'#38b764','h':'#257179','H':'#1e4c5a','B':'#5fb4f8','b':'#3b5dc9',
'v':'#29366f','V':'#1f2350','P':'#c47ae0','p':'#8a48b8','u':'#5d275d','U':'#3a1a48','W':'#ffffff','w':'#e4e6f0','x':'#a8b0cc','X':'#6c7090',
'Y':'#fff09a','y':'#ffcd75','o':'#ef9d47','O':'#b0603a','T':'#d8a070','t':'#a8683c','l':'#74402c','L':'#4a2a28','E':'#fffbe8','e':'#e8dcb8',
'f':'#b8a890','F':'#7c6c70','A':'#c4ffd8','a':'#5ee09a','i':'#2ca07c','I':'#1d5e5a','C':'#f0ffff','c':'#b4ecf4','j':'#7ab0d4','J':'#4c6a9c',
'D':'#d4f07a','d':'#8cc84a','z':'#4c8a40','Z':'#2e5238','5':'#c8dcb0','6':'#94b68a','7':'#62806a','8':'#3c5050','9':'#ffc0da','0':'#f27aaa',
'1':'#fff6b0','2':'#ffc040','3':'#f06830','4':'#b02838'}
def outline(rows, W=16, H=16):
    g = [list((r + '.' * W)[:W]) for r in rows] + [list('.' * W)] * 0
    assert len(g) == H, (len(g), rows)
    for r in rows: assert len(r) == W, ('width', len(r), r)
    out = [row[:] for row in g]
    for y in range(H):
        for x in range(W):
            if g[y][x] != '.': continue
            for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
                X, Y = x+dx, y+dy
                if 0 <= X < W and 0 <= Y < H and g[Y][X] not in '.#,':
                    out[y][x] = '#'; break
    return [''.join(r).replace(',', '.') for r in out]
def old(key):
    src = open(HTML, encoding='utf8').read()
    m = re.search(r'\n  ' + key + r': (\[[^\]]*\])', src)
    return json.loads(m.group(1).replace("'", '"')) if m else None
def img(rows, k=8):
    h, w = len(rows), len(rows[0]); im = Image.new('RGB', (w*k, h*k), '#262b44'); d = ImageDraw.Draw(im)
    for y, r in enumerate(rows):
        for x, c in enumerate(r):
            if c in PAL: d.rectangle([x*k, y*k, x*k+k-1, y*k+k-1], fill=PAL[c])
    return im
def sheet(pairs, path, k=7):
    # pairs: [(label, [rows,...])]
    font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 12) if __import__('os').path.exists('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf') else None
    cells = []
    for label, sprites in pairs:
        ims = [img(s, k) for s in sprites if s]
        w = sum(i.width for i in ims) + 6*(len(ims)+1); h = max(i.height for i in ims) + 24
        c = Image.new('RGB', (w, h), '#333c57'); x = 6
        for i in ims: c.paste(i, (x, 4)); x += i.width + 6
        ImageDraw.Draw(c).text((6, h-18), label, fill='#f4f4f4', font=font); cells.append(c)
    W = 1400; x = y = 6; rowh = 0; pos = []
    for c in cells:
        if x + c.width > W: x = 6; y += rowh + 6; rowh = 0
        pos.append((x, y)); x += c.width + 6; rowh = max(rowh, c.height)
    out = Image.new('RGB', (W, y + rowh + 6), '#1a1c2c')
    for c, p in zip(cells, pos): out.paste(c, p)
    out.save(path)
