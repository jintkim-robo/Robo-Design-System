# 動画を作る（video/）

Robo の4ブランドの見た目のまま、字幕と日本語ナレーションつきの短い動画を作ります。縦長（9:16）と横長（16:9）、ライトとダークを選べます。
Short videos with Japanese narration and subtitles, in any of the four Robo brands, portrait or landscape, light or dark.

- 色は `dist/tokens.json`（`tokens/` から `scripts/build-tokens.mjs` が作る）を読むので、Web の CSS・スライドと同じ配色になります。文字色は、ビルド時にコントラスト AA を確認済みの `-text` / `-strong` トークンを使います
- ロゴは `assets/logos/manifest.json` の SVG を、色を変えずにそのまま描画します（ライトは `onLight`、ダークは `onDark`）
- 描画は Python + Pillow で1コマずつ → ffmpeg で H.264。有料ツール・APIキーは不要です
- 元にしたのは [robo-video-generator](https://github.com/jintkim-robo/robo-video-generator)（MIT）と、TOKI / TRAVESENS デザインシステムの `video/`。ライセンス表記は `LICENSE-robo-video-generator`

## セットアップ

```bash
# ffmpeg と日本語フォント
sudo apt install ffmpeg fonts-noto-cjk        # Linux
brew install ffmpeg                            # macOS（フォントはヒラギノを自動で使う）
python3 -m venv video/.venv && video/.venv/bin/pip install -r video/requirements.txt
```

- Windows では `video/.venv/Scripts/pip` を使います。`run.sh` は Git Bash で動き、`PYTHON=video/.venv/bin/python` と書けば `Scripts/python.exe` を自動で探します
- Node.js も必要です（色を `dist/tokens.json` に書き出すため。`run.sh` が必要なときだけ実行します）
- フォントは `config.json` の `fonts` の候補のうち、最初に見つかったものを使います。Noto Sans JP を使うなら `video/fonts/NotoSansJP-Bold.ttf` と `NotoSansJP-Regular.ttf` を置いてください（`fonts/` はコミットしません）

## 作り方

```bash
RVG_PREVIEW=1 video/run.sh                    # 場面ごとに PNG を1枚（video/build/preview/）。数秒で配置を確認できる
PYTHON=video/.venv/bin/python video/run.sh    # 声つきで書き出し → video/out/*.mp4（＋字幕 .srt・サムネイル）
RVG_SILENT=1 video/run.sh                     # 読み上げサービスにつながらないとき: 無音・字幕のみ
```

npm からも呼べます: `npm run video:preview` / `npm run video:preview:landscape` / `npm run video:build` / `npm run video:test`

### ブランド・テーマ・向き

`config.json` の `brand` / `theme` / `format` で選びます。環境変数で一時的に切り替えると、出力名に `-robo-lab` などが付くので、元の動画は上書きしません。

| 設定 | 値 | 環境変数 |
| --- | --- | --- |
| `brand` | `robo-coop`（既定） / `robo-lab` / `robo-university` / `coop-lab` | `RVG_BRAND` |
| `theme` | `light`（既定） / `dark` | `RVG_THEME` |
| `format` | `portrait` 720×1280（既定。スマホ・LINE・Slack） / `landscape` 1280×720（PC・画面共有・YouTube） | `RVG_FORMAT` |

```bash
RVG_BRAND=robo-lab RVG_THEME=dark video/run.sh      # → out/robo-coop-intro-robo-lab-dark.mp4
video/run.sh video/config.screen-guide.json          # 画面キャプチャを使う操作ガイドの見本（横長）
```

台本の内容（社名など）はブランドに合わせて書き換えてください。ブランドを切り替えても文言は変わりません。

## 台本の形式

場面（scene）の配列です。どの場面にも字幕行 `lines` を並べます。見本は `examples/robo-coop-intro.json`（6場面・約30秒）と `examples/screen-guide.json`（画面キャプチャの場面）。

```json
{
  "scene": "step",
  "step": "STEP 1",
  "title": "変化を学ぶ",
  "note": "いま何が変わっているかを知る",
  "status": "learn",
  "lines": [
    { "sub": "まず、変化を学びます" },
    { "sub": "Robo Co-opで試します", "tts": "ロボコープで試します" }
  ]
}
```

- `sub`: 字幕1行（目安12〜13文字。長いと文字を小さくする）
- `tts`: 読み方（任意。英字の名前をカタカナで）

| scene | 項目 | 使いどころ |
| --- | --- | --- |
| `title` | `title`, `subtitle`, `label`, `statuses`（バッジを → でつなぐ） | 表紙（ロゴつき） |
| `flow` | `title`, `rows`（`step` / `text` / `status`）, `label`, `note` | 全体の流れ（3〜4行） |
| `step` | `step`, `title`, `note`, `status` | STEP の区切り |
| `shot` | `img`, `tag`, `title`, `num`, `box` | 実画面。全体を見せてから押す場所へズーム |
| `end` | `rows`（`status` / `text`）, `label`, `note` | まとめ（ロゴつき） |

- `shot` の画像は `video/shots/` に置きます（コミットしません）。ズーム先は画像の中の青い枠（`#0000FF` 系の太線）を自動で探します。見つからないときは `box: [x0, y0, x1, y1]`（元画像のピクセル）で指定します
- 画像が無い場合はプレースホルダーを表示します（台本だけ先に確認できる）。デザインシステムの原則どおり、画面キャプチャを作り話で用意しないでください

## バッジ（statuses）と色

`config.json` の `statuses` が、動画に出すバッジ（文字＋色）です。見本は Robo Co-op の3つの柱です。

| key | 表示 | 色 |
| --- | --- | --- |
| `learn` | 学ぶ | `{theme.accent-text}` |
| `build` | つくる | `{theme.warning-text}` |
| `share` | 分かち合う | `{theme.success-text}` |

色は `{theme.<トークン名>}`（ブランド・テーマごとの確定値）、`{palette.<名前>}`、`#RRGGBB` で書けます。文字に使う色は `-text` で終わるトークンを選ぶと、どのブランド・テーマでも読める濃さになります。色だけで意味を伝えず、必ず文字を併記します。

## 出力

720×1280 または 1280×720、H.264 Main L3.1、yuv420p、CRF 21、AAC 128k、`+faststart`（iPhone / Android / LINE / Slack で再生できる設定）。

## テスト

```bash
npm run video:test      # 色を書き出してから pytest（ffmpeg・ネット不要）
```

CI（`.github/workflows/video.yml`）は、テストに加えて 4ブランド × 2テーマ × 2向き のプレビューを描画し、成果物として保存します。

## 注意

- edge-tts は Microsoft Edge の読み上げの **非公式** クライアントです。予告なく使えなくなることがあります。各サービスの規約に従ってください。台本の文章は読み上げのために Microsoft のサービスへ送られます
- ロゴ・ブランドカラーの扱いはリポジトリの `LICENSE` に従います（Robo Co-op の許可した用途のみ）
- 実画面のキャプチャに顧客名・金額・メールアドレスなどが写る場合は、必ずぼかしてから使ってください
