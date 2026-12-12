# aoba-lp

あおば中央法務不動産のチラシ・DM用の専用ページ置き場です。
GitHubのmainに置くと、Cloudflare Workers（静的サイト）で自動公開されます。

公開アドレス：https://aoba-lp.aoba-re.workers.dev/

| ページ | 物件 | 種類 |
|---|---|---|
| /daito/ | ダイトシティ愛宕橋 | 購入希望者版 |
| /goshobashi/ | 五橋パーク・ホームズ仙台中央アーバンコート | 買取・仲介版（3,300万円前後） |
| /grandpalace/ | グランドパレス宮町ソレアード | 購入希望者版 |
| /cesar/ | セザール第二宮城野原 | 買取・仲介版（1,700万円前後） |
| /luxe/ | ノブレス長町南ルークス | 購入希望者版 |
| /tomizawa/ | ノブレス富沢WEST | 購入希望者版 |
| /yaotome/ | 東急ドエルアルス八乙女 | 購入希望者版 |
| /silvista/ | レーベン仙台SILVISTA | 購入希望者版 |
| /nagamachihigashi/ | ダイアパレス長町東 | 購入希望者版 |
| /excellent8/ | エクセレントエイト | 購入希望者版 |
| /minamisendai5/ | ライオンズマンション南仙台第5 | 購入希望者版 |
| /nakajimacho/ | コープ野村中島丁 | 購入希望者版 |
| /sunheights/ | 長町サンハイツ | 購入希望者版 |
| /matsuo/ | 松尾マンション | 購入希望者版 |
| /keikyu/ | 京急仙台プラザ | 購入希望者版 |

## 作り方
- 物件を増やす：`tools/make_lp.py` の PROPS に1件足して `python3 tools/make_lp.py` を実行し、mainにpush
- 見た目：`tools/lp.css`、ロゴ：`public/assets/logo.jpg`

## 守ること
- このリポジトリは公開（Public）。**所有者の氏名・住所・部屋番号・登記の情報は絶対に置かない**
- 全ページ検索に出さない（noindex。`public/_headers` でも指定）
- Cloudflareのサブドメイン（aoba-re）とWorker名（aoba-lp）は変えない。変えると配布済みDMのQRが開かなくなる

## 閲覧通知（2026/12/13追加）
- `src/index.js` が全リクエストを受け、ページはそのまま返す。`utm_source=dm|flyer` 付きで開かれたときだけ、Cloudflare の Secret `NOTIFY_URL`（Google Apps Script のウェブアプリURL）へ通知する
- Apps Script 側がスプレッドシート「DM・チラシ 専用ページ閲覧ログ」に記録し、メールで知らせる（コードは非公開のプロジェクト側で管理）
- `NOTIFY_URL` はこの公開リポジトリには書かない。未設定ならページを返すだけ
- 新しい物件ページを足したら、Apps Script の `NAMES` にも物件名を足す
