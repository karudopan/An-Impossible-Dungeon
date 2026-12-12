# 公開の準備（itch.io・ふりーむ！）

## 中身

| ファイル | 使いみち |
|---|---|
| `impossible-dungeon-web.zip` | **アップロードするファイル**（両サイト共通）。index.html・Phaser・フォント・ライセンス入り。ネットにつながっていなくても動く |
| `web/` | zip の中身（ブラウザで index.html を開けばそのまま遊べる） |
| `store/cover_ja.png` `cover_en.png` | カバー画像（1260×1000＝630×500 の2倍。itch.io のカバーはこの比率） |
| `store/square_ja.png` `square_en.png` | 正方形のアイコン・サムネイル用（1024×1024） |
| `store/shot1〜4_*_ja/en.png` | スクリーンショット（スマホ縦 780×1688）：タイトル・ダンジョン・戦い・探索 |
| `store_ja.md` / `store_en.md` | ページに貼る紹介文（日本語＝ふりーむ！向け、英語＝itch.io 向け） |

作り直すとき：`python3 tools/build_release.py <phaser.min.js> <DotGothic16-Regular.ttf> <OFL.txt> <Phaser LICENSE.md>`（`docs/art/release_test.js` で確認、`docs/art/store_shots.js` で画像を撮り直せる）。

## itch.io の手順

1. itch.io にログイン →「Upload new project」
2. **Kind of project**：`HTML`
3. **Uploads**：`impossible-dungeon-web.zip` を上げ、「This file will be played in the browser」にチェック
4. **Embed options**
   - Viewport dimensions：`960 × 640`（PCでは縦長の画面が中央に出る）
   - ☑ Mobile friendly（**Orientation：Portrait**＝スマホは縦。PCの枠は横長なので、ゲームが自動で2列の横向き表示になる）
   - ☑ Fullscreen button
   - Automatically start on page load：オフ（クリックで始めると、BGMがすぐ鳴る）
5. **Title**：`Build an Unclearable Dungeon`。**Short description**・**Description**・**Tags** は `store_en.md` から貼る
6. **Genre**：Strategy。**Pricing**：No payments か Donate（投げ銭）
7. **Cover image**：`store/cover_en.png`。**Screenshots**：`store/shot2〜4_*_en.png`（＋ `shot1_title_en.png`）
8. まず **Visibility：Draft** で保存 → 自分のページで遊べるか確かめてから **Public** に

## ふりーむ！の手順

1. ふりーむ！に作者登録してログイン →「ゲームを登録する」
2. 種類は **ブラウザゲーム**（HTML5）。ファイルは `impossible-dungeon-web.zip`（一番上に index.html がある形）
3. **タイトル**・**紹介文**・**操作方法**などは `store_ja.md` から貼る
4. **ジャンル**：シミュレーション（防衛・育成）。**対応環境**：ブラウザ（PC・スマートフォン）
5. **画像**：`store/` の日本語版（サムネイル・スクリーンショット）。サイズの指定は登録フォームの表示に合わせて切り抜く
6. 送信すると**審査**があり、通ると公開される

## 知っておくこと

- **セーブはサイトごと・ブラウザごと**：itch.io とふりーむ！、この Artifact のページでは、セーブも D・POINT も別々。
- **ライセンス**：Phaser（MIT）と DotGothic16（SIL OFL 1.1）を同梱している。ライセンス文は zip の `licenses/` に入っている。ページのクレジットにも書いておく（紹介文の最後に入れてある）。
- BGM・効果音・ドット絵はゲーム内で作ったもの（外部素材なし）。

## GitHub Pages（開いてすぐ遊べるURL）

`tools/build_release.py` を実行すると `docs/play/` に公開用のゲームが入る（`docs/index.html` は `play/` へ転送、Xのカード用の画像 `og.png` つき）。

最初に1回だけ設定する：
1. GitHub のリポジトリ → **Settings** → 左の **Pages**
2. 「Build and deployment」の Source を **Deploy from a branch**
3. Branch を **ccr-78529614-nxynmw**、フォルダを **/docs** にして **Save**
4. 1〜2分後、`https://karudopan.github.io/An-Impossible-Dungeon/` で遊べる（そのページの上にもURLが出る）

以後は push するたびに自動で更新される。セーブデータは itch.io 版とは別。
