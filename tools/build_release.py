#!/usr/bin/env python3
"""公開用（itch.io・ふりーむ！）の zip を作る。

prototype/index.html は Phaser とフォントをネットから読む。公開版はどちらも同梱して、
外部への通信なしで動くようにする。

  python3 tools/build_release.py <phaser.min.js> <DotGothic16-Regular.ttf> <OFL.txt> <Phaser LICENSE.md>

出力：release/web/（そのまま遊べるフォルダ）と release/impossible-dungeon-web.zip、
      GitHub Pages 用の docs/play/（開いてすぐ遊べるURL。docs/index.html から転送）
必要：pip install fonttools brotli
"""
import re, sys, os, shutil, zipfile
from fontTools import subset

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'prototype', 'index.html')
OUT = os.path.join(ROOT, 'release', 'web')
ZIP = os.path.join(ROOT, 'release', 'impossible-dungeon-web.zip')
PAGES = os.path.join(ROOT, 'docs', 'play')
SITE = 'https://karudopan.github.io/An-Impossible-Dungeon/'

def main(phaser, ttf, ofl, phaser_license):
    html = open(SRC, encoding='utf-8').read()
    shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)

    # 1) Phaser を同梱
    cdn = '<script src="https://cdnjs.cloudflare.com/ajax/libs/phaser/3.80.1/phaser.min.js"></script>'
    assert html.count(cdn) == 1, 'Phaser の読み込み行が見つからない'
    html = html.replace(cdn, '<script src="phaser.min.js"></script>')
    shutil.copy(phaser, os.path.join(OUT, 'phaser.min.js'))

    # 2) フォント：ゲームで使う文字だけに絞った woff2 を同梱
    gf = re.findall(r'<link rel="(?:preconnect|stylesheet)" href="https://fonts\.(?:googleapis|gstatic)\.com[^>]*>\n?', html)
    assert len(gf) == 3, 'Google Fonts の行が見つからない'
    for l in gf: html = html.replace(l, '')
    chars = set(html)
    chars |= {chr(c) for c in range(0x20, 0x7f)}            # ASCII
    chars |= {chr(c) for c in range(0x3000, 0x3100)}         # 記号・ひらがな・カタカナ
    chars |= {chr(c) for c in range(0xff01, 0xff5f)}         # 全角英数
    text = ''.join(sorted(c for c in chars if c.isprintable()))
    opts = subset.Options(); opts.flavor = 'woff2'; opts.layout_features = ['*']
    font = subset.load_font(ttf, opts); s = subset.Subsetter(opts); s.populate(text=text); s.subset(font)
    subset.save_font(font, os.path.join(OUT, 'DotGothic16.woff2'), opts)
    face = '<style>@font-face { font-family: "DotGothic16"; src: url("DotGothic16.woff2") format("woff2"); font-display: swap; }</style>\n'

    # 3) 1枚の HTML として完結させる（公開ページでは自動で付く部分）
    head = ('<!doctype html>\n<html lang="ja">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            '<meta name="theme-color" content="#1a1c2c">\n')
    html = html.replace('<meta name="claude:viewport-fit-sides" content="cover">\n', '')
    i = html.index('<style>')
    j = html.index('</style>', i) + len('</style>')
    html = head + html[:i] + face + html[i:j] + '\n</head>\n<body>\n<style>body{margin:0}[hidden]{display:none!important}</style>\n' + html[j:] + '\n</body>\n</html>\n'
    assert 'https://' not in re.sub(r'https://[^"\'\s]*(?:w3\.org|scripts\.sil\.org)[^"\'\s]*', '', html.split('<script>')[0]), '外部の読み込みが残っている'
    open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(html)

    # 4) ライセンス
    os.makedirs(os.path.join(OUT, 'licenses'), exist_ok=True)
    shutil.copy(ofl, os.path.join(OUT, 'licenses', 'DotGothic16-OFL.txt'))
    shutil.copy(phaser_license, os.path.join(OUT, 'licenses', 'Phaser-LICENSE.md'))

    # 5) zip（index.html が一番上に来るように）
    if os.path.exists(ZIP): os.remove(ZIP)
    with zipfile.ZipFile(ZIP, 'w', zipfile.ZIP_DEFLATED) as z:
        for base, _, files in os.walk(OUT):
            for f in sorted(files):
                p = os.path.join(base, f); z.write(p, os.path.relpath(p, OUT))
    for f in sorted(os.listdir(OUT)):
        p = os.path.join(OUT, f)
        if os.path.isfile(p): print(f'{f:24s} {os.path.getsize(p)/1024:8.0f} KB')
    print(f'zip: {os.path.getsize(ZIP)/1024:.0f} KB  {ZIP}')

    # 6) GitHub Pages 用（リポジトリの設定で「ブランチの /docs」を公開すると SITE で遊べる）
    shutil.rmtree(PAGES, ignore_errors=True); shutil.copytree(OUT, PAGES)
    shutil.copy(os.path.join(ROOT, 'release', 'x', 'og_ja.png'), os.path.join(PAGES, 'og.png'))
    desc = '罠とモンスターで冒険者を迎え撃つダンジョン防衛シミュレーション。スマホ・PCのブラウザで無料で遊べます。'
    og = (f'<meta name="description" content="{desc}">\n'
          '<meta property="og:type" content="website">\n'
          '<meta property="og:title" content="クリアできないダンジョンを作ろう">\n'
          f'<meta property="og:description" content="{desc}">\n'
          f'<meta property="og:url" content="{SITE}play/">\n'
          f'<meta property="og:image" content="{SITE}play/og.png">\n'
          '<meta name="twitter:card" content="summary_large_image">\n')
    page = html.replace('<meta name="theme-color" content="#1a1c2c">\n', '<meta name="theme-color" content="#1a1c2c">\n' + og, 1)
    open(os.path.join(PAGES, 'index.html'), 'w', encoding='utf-8').write(page)
    docs = os.path.join(ROOT, 'docs')
    open(os.path.join(docs, '.nojekyll'), 'w').close()
    open(os.path.join(docs, 'index.html'), 'w', encoding='utf-8').write(
        '<!doctype html><html lang="ja"><head><meta charset="utf-8"><title>クリアできないダンジョンを作ろう</title>\n'
        + og.replace(f'{SITE}play/"', f'{SITE}"', 1) +
        '<meta http-equiv="refresh" content="0; url=play/"><link rel="canonical" href="play/"></head>'
        '<body style="background:#1a1c2c;color:#eee"><a href="play/" style="color:#f5c542">ゲームを始める / Play</a></body></html>\n')
    print(f'pages: {PAGES}  →  {SITE}')

if __name__ == '__main__':
    if len(sys.argv) != 5: print(__doc__); sys.exit(1)
    main(*sys.argv[1:])
