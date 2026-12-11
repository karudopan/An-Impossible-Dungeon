# ch90 地上のピコを、冒険者と同じ画風（16×16・全身・1ドットの縁どり）で描く。2コマ（手を振る）。
# 中の色を置いてから、まわりに自動で縁どり（#）をつける。出力は SPR16 用の行の配列。
# python3 pico90.py            → pico90_0.txt / pico90_1.txt と、JS の行を表示
import os
D = os.path.dirname(os.path.abspath(__file__))
def frame(wave):
  g = [['.'] * 16 for _ in range(16)]
  def p(x, y, c): g[y][x] = c
  def row(y, x0, s):
    for i, c in enumerate(s): 
      if c != ' ': p(x0 + i, y, c)
  # 角（小悪魔）
  row(1, 4, 'u'); row(1, 11, 'u'); row(2, 4, 'U'); row(2, 11, 'U')
  # 髪（上がつや、下が影）
  row(2, 5, '%9999')                # 頭のてっぺん（10は角のつけね）
  p(10, 2, '9')
  row(3, 4, '9%999990')
  row(4, 3, 'r999999000r')          # 左右にリボン（赤）
  row(5, 3, '0900990000&')          # 前髪
  # 顔
  row(6, 3, '0')
  row(6, 4, '0SKSSKS0'); p(12, 6, '&')
  row(7, 4, '0*SSSS*&')
  row(8, 5, ' sSSs ')
  # ツインテール
  for y, (a, b) in zip(range(5, 11), [('9', '0'), ('9', '0'), ('0', '&'), ('0', '&'), ('0', '&'), ('&', '&')]):
    p(2, y, a if y < 10 else '&'); p(13, y, b if y < 10 else '&')
  p(1, 6, '9'); p(1, 7, '0'); p(1, 8, '&'); p(14, 6, '0'); p(14, 7, '&'); p(14, 8, '&')
  p(3, 6, '0'); p(3, 7, '&'); p(12, 7, '&')
  # 肩まで落ちる髪（顔の両わき）
  p(3, 8, '&'); p(4, 8, '0'); p(10, 8, '0'); p(11, 8, '&'); p(3, 9, '&'); p(4, 9, '&'); p(11, 9, '&')
  # ドレス（えりは白、胸に赤いリボン）
  p(5, 9, 'p'); p(10, 9, 'p')
  row(9, 6, 'wrrw')
  row(10, 5, 'PPPppu')
  row(11, 5, 'P=yyp' + 'u')         # 腰のベルト（金）
  row(11, 6, '=yy=')
  row(12, 4, 'PPPPpppu')
  row(13, 4, '========')
  # 腕
  p(4, 10, 'p'); p(4, 11, 'S')
  if wave:
    p(11, 10, 'p'); p(12, 9, 'p'); p(13, 8, 'S'); p(13, 7, 'S')   # 右手を上げて振る
  else:
    p(11, 10, 'p'); p(11, 11, 'S')
  # しっぽ（先がハート）
  p(12, 13, 'u'); p(13, 13, 'u'); p(14, 12, '0')
  # 足と靴
  p(6, 14, 'S'); p(9, 14, 'S'); p(5, 15, 'U'); p(6, 15, 'U'); p(9, 15, 'U'); p(10, 15, 'U')
  # 縁どり：塗った点のとなり（上下左右）の空きを # にする（いちばん下の行は靴の下なので付けない）
  filled = [[c != '.' for c in r] for r in g]
  for y in range(16):
    for x in range(16):
      if g[y][x] != '.': continue
      if any(0 <= x + dx < 16 and 0 <= y + dy < 16 and filled[y + dy][x + dx] for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
        g[y][x] = '#'
  return [''.join(r) for r in g]
for i, w in enumerate([False, True]):
  R = frame(w)
  open(os.path.join(D, f'pico90_{i}.txt'), 'w').write('\n'.join(R) + '\n')
  print(f"  pico{i}: [" + ', '.join(f"'{r}'" for r in R) + '],')
