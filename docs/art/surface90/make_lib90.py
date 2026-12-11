# ch90 lib77.py（48×48 の探索先用）から、横長（180×90）の地上用 lib90.py を作る。中身の描き方は同じ。
import os
D = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(D, '../areabg77/lib77.py'), encoding='utf8').read()
s = s.replace("# ch77 探索先の背景（48×48）を", "# ch90 make_lib90.py が lib77.py から自動で作ったもの（180×90 の地上用）。\n# 元の説明：ch77 探索先の背景（48×48）を")
rep = [("N = 48\n", "W, H = 180, 90\nN = H\n"), ("np.mgrid[0:N, 0:N]", "np.mgrid[0:H, 0:W]"), ("(N, N, 3)", "(H, W, 3)"), ("(N, N)", "(H, W)"),
       ("for y in range(N): s.img[y, :]", "for y in range(H): s.img[y, :]"),
       ("np.broadcast_to(s.sky_at(y + 0.5), (N, 3)) for y in range(N)", "np.broadcast_to(s.sky_at(y + 0.5), (W, 3)) for y in range(H)"),
       ("0 <= x < N and 0 <= y < N", "0 <= x < W and 0 <= y < H"),
       ("im.resize((N * scale, N * scale)", "im.resize((W * scale, H * scale)"),
       ("for gy in range(-1, N // cell + 3):\n        for gx in range(-1, N // cell + 3):", "for gy in range(-1, int(H * sy) // cell + 3):\n        for gx in range(-1, W // cell + 3):"),
       ("def vignette(s, k=0.25, cx=24, cy=24):\n        d = np.hypot((XC - cx) / 34, (YC - cy) / 34)", "def vignette(s, k=0.25, cx=W / 2, cy=H / 2):\n        d = np.hypot((XC - cx) / (W * 0.7), (YC - cy) / (H * 0.7))")]
for a, b in rep:
    assert a in s, a
    s = s.replace(a, b)
open(os.path.join(D, 'lib90.py'), 'w', encoding='utf8').write(s)
