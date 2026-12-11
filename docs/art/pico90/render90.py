# ch90 スプライトを並べて拡大表示する（SP_PAL と SPR16 をページから読む）
# python3 render90.py <index.html> <out.png> key1 key2 ...  （key=file.txt でテキストのドット絵も）
import re, sys
from PIL import Image, ImageDraw
src = open(sys.argv[1], encoding='utf-8').read()
pal = dict(re.findall(r"'(.)': '(#[0-9a-f]{6})'", src[src.index('const SP_PAL'):src.index('const SPR16')]))
def rows_of(k):
  if k.endswith('.txt'): return [l.rstrip('\n') for l in open(k) if l.strip()]
  m = re.search(r"\n  %s: (\[[^\]]*\])" % re.escape(k), src); return eval(m.group(1))
S = 10; keys = sys.argv[3:]
ims = []
for k in keys:
  R = rows_of(k); w, h = len(R[0]), len(R)
  im = Image.new('RGB', (w * S, h * S), (60, 70, 90))
  d = ImageDraw.Draw(im)
  for y, r in enumerate(R):
    for x, ch in enumerate(r):
      if ch in pal: d.rectangle([x * S, y * S, x * S + S - 1, y * S + S - 1], fill=pal[ch])
  ims.append(im)
W = sum(i.width for i in ims) + 10 * (len(ims) + 1); H = max(i.height for i in ims) + 20
out = Image.new('RGB', (W, H), (30, 32, 44)); x = 10
for i in ims: out.paste(i, (x, 10)); x += i.width + 10
out.save(sys.argv[2])
