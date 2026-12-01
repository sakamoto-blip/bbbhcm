# バルニバービ 研修スライド（Zoom投影用HTMLデッキ）

## 基本の進め方（トークン節約）
- 修正は「改修指示書」（`training/改修指示書テンプレート.md` の形式）で受け取る。指示書の「作業ルール」に従う。
- **ファイル全体を読まない。** `grep -n` で目印を探し、前後だけ読む。指示書にない箇所は触らない・提案しない。
- 報告は指示書の「完了報告」の表だけ。経過説明や全文は返さない。
- 指示書なしで台本MDの全文を渡された場合は、どのスライドが変わったかを先に聞いてよい。

## ファイル
- デッキ：`training/chXX_*.html`（1章1ファイル）。共通の見た目・動きは `training/assets/deck.css`・`deck.js`（変更しない）。章ごとの追加CSSは各HTMLの `<style>` 内。
- 台本：デッキ内の各スライドの `<aside class="notes">`。リポジトリに台本MDはない（「台本を直す」＝notesを直す）。
- 画像：`training/assets/img/`。
- 一覧：`training/README.md`（枚数を変えたら更新）。

## デッキの決まり
- 1スライド＝`<section class="slide" data-min="分">`。`data-step="n"` がn回目のクリックで出る。`data-until="n"` はnクリック後に消える。`.phase` で画面を切り替える。
- **画面のクリック数（data-step の最大値）＝ 台本の［クリック］の数。** 増減したら必ず両方そろえる。確認：`python3 training/tools/check.py <デッキ>`。
- クイズ：1回目のクリックでカウントダウン（2分＝`data-countdown="120"`）、2回目で答え。
- 見た目（テイスト）は変えない。既存スライドのクラスを流用する。良い例は緑、悪い例は赤、STOP標識。
- 用語：「懲役」ではなく「拘禁刑」。投票結果の入力欄は作らない。
- 全章の1枚目は「開始前のお願い」（`k-pre`）。出席確認は「研修の途中でお渡しするレポートの提出」（キックオフはテストの回答）。

## 道具（training/ で実行）
- 配布用1ファイルHTML：`python3 tools/build.py ch02_eisei.html`（`all` で全章＋zip）→ `training/dist/研修スライド/`（gitignore）
- 画面確認（変更したスライドだけ）：`node tools/shot.cjs ch02_eisei.html <出力先> '[[13,[0,4]]]'`
- クリック数・合計時間：`python3 tools/check.py ch02_eisei.html`
- QRコード（SVG）：`python3 tools/qr.py <URL> <出力.svg>`

## 確認用リンク（Artifact）
更新時は Artifact の publish に `url` と `files`（`assets/deck.css`・`assets/deck.js`・`assets/logo.svg`・使っている `assets/img/*`）を渡す。
| 章 | ファイル | URL |
|---|---|---|
| キックオフ | ch00_kickoff.html | https://claude.ai/artifact/PPRo44wF5zN9M8ZPMvH89Z |
| 1 防災 | ch01_bosai.html | https://claude.ai/artifact/N4rLBYj17WbvvgXqRtYggp |
| 2 衛生・安全 | ch02_eisei.html | https://claude.ai/artifact/2HnMuHSRjAmH3pdfG8YA6n |
| 3 労務 | ch03_roumu.html | https://claude.ai/artifact/4kndtfg7SdR6Soz74QaSXY |
| 3-2 ハラスメント | ch03-2_harassment.html | https://claude.ai/artifact/NAn1KYWUriMvqGT1H3i6KL |
| 4 経理 | ch04_keiri.html | https://claude.ai/artifact/Eyvbida1ed5KRjnVCZoqHR |
| 5 法務 | ch05_houmu.html | https://claude.ai/artifact/RrCkj1F5aF4bqKW9Lm6qiE |
| 5-2 メニュー | ch05-2_menu.html | https://claude.ai/artifact/J7QSsJR2SX2XRFuC4tRxsP |
| 6 情報管理 | ch06_joho.html | https://claude.ai/artifact/TqUrBt7LFHLvPBMPNnXCVL |

## 仕上げ（指示書の「仕上げ」欄で要と書かれたものだけ）
配布用HTMLの作成と送付／確認用リンクの更新／README更新／コミット・プッシュ（ブランチは指示がなければ現在のもの）。
