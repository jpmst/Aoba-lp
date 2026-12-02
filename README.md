# aoba-lp

あおば中央法務不動産のチラシ・DM用の専用ページ置き場です。Cloudflare Workers（静的サイト）で公開します。公開するファイルは `public/` の中に置きます。

- `public/cesar/` → `/cesar/` … セザール第二宮城野原 ご所有者様向け（DM用）
- `public/index.html` → `/` … 会社ホームページ（aoba-re.co.jp）へ転送

ルール：物件ごとにフォルダを1つ作る。ページに所有者の氏名・部屋番号は載せない。全ページ検索に出さない（noindex）。
