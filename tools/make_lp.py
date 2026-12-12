"""DM用の専用ページを物件ごとに生成する。

使い方: python3 tools/make_lp.py   → public/<slug>/index.html を全物件ぶん書き出す
物件を増やすときは PROPS に1件足す。ページに所有者の氏名・部屋番号は載せない。
"""
import html, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
CSS = (ROOT / "tools" / "lp.css").read_text(encoding="utf-8")
BASE_URL = "https://aoba-lp.aoba-re.workers.dev"
e = html.escape

CAMP_DEFAULT = [
    ("仲介でご売却の場合", "仲介手数料 半額", "期間中に専任媒介契約を結んだ売主様が対象です。"),
    ("相続したお部屋の場合", "相続登記の手数料 0円", "相続したマンションのご売却を当社にお任せいただいた方が対象です。"),
]
CAMP_NOTE_DEFAULT = "※2つのキャンペーンの併用はできません。相続登記は提携司法書士が行い、登録免許税などの税金・実費は別途かかります。その他条件はお問い合わせください。"

PROPS = [
    {
        "slug": "daito",
        "name": "ダイトシティ愛宕橋",
        "mode": "buyer",
        "family": "転勤で仙台に来られる、小学生のお子様がいるご家族です。",
        "wants": [
            ("学区", "お子様の転校先として、荒町小学校・五橋中学校の学区で探しています"),
            ("交通", "地下鉄南北線「愛宕橋」駅のすぐ近くを希望されています"),
            ("通勤", "仙台駅まで地下鉄2駅、通勤に便利な場所が条件です"),
            ("環境", "東北学院大学や広瀬川に近い、落ち着いたエリアを希望されています"),
        ],
    },
    {
        "slug": "goshobashi",
        "name": "五橋パーク・ホームズ仙台中央アーバンコート",
        "mode": "mix",
        "price": "3,300万円",
        "inherited": True,
        "family": "仙台駅近くにお勤めの、小学生のお子様がいるご家族です。",
        "wants": [
            ("学区", "お子様の通学先として、東二番丁小学校・五橋中学校の学区で探しています"),
            ("交通", "地下鉄南北線「五橋」駅まで歩いて5分以内を希望されています"),
            ("通勤", "仙台駅まで歩いて通える距離が条件です"),
            ("建物", "三井不動産が分譲した、管理の行き届いた大規模マンションを希望されています"),
            ("広さ", "家族で住める70㎡前後の広さで、眺めの良い高層階を探しています"),
        ],
        "camp": [
            ("仲介でご売却の場合", "仲介手数料 半額", "期間中に専任媒介契約を結んだ売主様が対象です。"),
            ("相続されたお部屋の方へ", "税金の特例のご案内", "相続税を納めた方は、相続から3年10か月以内の売却で税金が軽くなる特例があります。"),
        ],
        "camp_note": "※仲介手数料半額のその他条件はお問い合わせください。特例を使えるかどうかは条件によって異なります。詳しくは税理士・税務署にご確認ください。",
    },
    {
        "slug": "grandpalace",
        "name": "グランドパレス宮町ソレアード",
        "mode": "buyer",
        "family": "転勤で仙台に来られる、小学生のお子様がいるご家族です。",
        "wants": [
            ("学区", "お子様の転校先として、北六番丁小学校・五城中学校の学区で探しています"),
            ("交通", "JR仙山線「東照宮」駅まで歩けて、スーパーも近い住宅街が希望です"),
            ("広さ", "家族4人で住める、75㎡以上の3LDK〜4LDKが条件です"),
            ("建物", "20戸ほどの落ち着いた規模で、管理の良いマンションが希望です"),
        ],
    },
    {
        "slug": "cesar",
        "name": "セザール第二宮城野原",
        "mode": "mix",
        "price": "1,700万円",
        "family": "転勤で仙台に来られる、小学生のお子様がいるご家族です。",
        "wants": [
            ("学区", "お子様の転校先として、宮城野小学校・宮城野中学校の学区で探しています"),
            ("交通", "JR仙石線「宮城野原」駅まで歩ける場所を希望されています"),
            ("通勤", "仙台駅まで電車で2駅ほどの近さが条件です"),
            ("建物", "40戸ほどの落ち着いた規模の、鉄筋コンクリート造のマンションを希望されています"),
        ],
    },
    {
        "slug": "luxe",
        "name": "ノブレス長町南ルークス",
        "mode": "buyer",
        "family": "仙台市内で住み替えを予定されている、ご家族のお客様です。",
        "wants": [
            ("建物", "地震に強い免震構造の、築年数の新しいマンションを希望されています"),
            ("日当たり", "南向きで、明るく風通しの良いお部屋が条件です"),
            ("交通", "地下鉄南北線「長町南」駅と「富沢」駅の両方を歩いて使える場所を探しています"),
            ("買い物", "ザ・モール仙台長町やララガーデン長町に歩いて行ける環境を希望されています"),
        ],
    },
    {
        "slug": "tomizawa",
        "name": "ノブレス富沢WEST",
        "mode": "buyer",
        "family": "仙台市内で住み替えを予定されている、小学生のお子様がいるご家族です。",
        "wants": [
            ("学区", "お子様の通学先として、富沢小学校・富沢中学校の学区で探しています"),
            ("建物", "地震に強い免震構造の、築年数の新しいマンションを希望されています"),
            ("交通", "地下鉄南北線「富沢」駅を使える場所を希望されています"),
            ("規模", "80戸ほどの、管理体制の整ったマンションを希望されています"),
        ],
    },
    {
        "slug": "yaotome",
        "name": "東急ドエルアルス八乙女",
        "mode": "buyer",
        "family": "転勤で仙台に来られる、小学生のお子様がいるご家族です。",
        "wants": [
            ("学区", "黒松小学校・八乙女中学校の学区で探しています"),
            ("交通", "地下鉄南北線「八乙女」駅まで歩いて通える場所を希望されています"),
            ("規模", "140戸ほどの大規模で、管理体制の整ったマンションを希望されています"),
            ("環境", "スーパーや公園が近く、子育てしやすい住宅街が条件です"),
        ],
    },
    {
        "slug": "silvista",
        "name": "レーベン仙台SILVISTA",
        "mode": "buyer",
        "family": "転勤で仙台に来られる、小学生のお子様がいるご家族です。",
        "wants": [
            ("学区", "榴岡小学校・宮城野中学校の学区で探しています"),
            ("交通", "JR仙石線「榴ケ岡」駅まで歩ける場所を希望されています"),
            ("通勤", "仙台駅まで歩いて通える距離が条件です"),
            ("建物", "築10年ほどの、140戸ほどの大規模マンションを希望されています"),
        ],
    },
    {
        "slug": "nagamachihigashi",
        "name": "ダイアパレス長町東",
        "mode": "buyer",
        "family": "転勤で仙台に来られる、小学生のお子様がいるご家族です。",
        "wants": [
            ("学区", "東長町小学校・郡山中学校の学区で探しています"),
            ("交通", "JR東北本線「太子堂」駅まで歩ける場所を希望されています"),
            ("通勤", "仙台駅まで電車で2駅ほどの近さが条件です"),
            ("建物", "40戸ほどの落ち着いた規模の、鉄筋コンクリート造のマンションを希望されています"),
        ],
    },
    {
        "slug": "excellent8",
        "name": "エクセレントエイト",
        "mode": "buyer",
        "family": "転勤で仙台に来られる、小学生のお子様がいるご家族です。",
        "wants": [
            ("学区", "榴岡小学校・東華中学校の学区で探しています"),
            ("通勤", "仙台駅まで歩いて通える距離が条件です"),
            ("交通", "地下鉄東西線「宮城野通」駅やJR仙石線「榴ケ岡」駅も使える場所を希望されています"),
            ("建物", "リフォームして住む予定のため、築年数よりも立地を重視されています"),
        ],
    },
    {
        "slug": "minamisendai5",
        "name": "ライオンズマンション南仙台第5",
        "mode": "buyer",
        "family": "転勤で仙台に来られる、小学生のお子様がいるご家族です。",
        "wants": [
            ("学区", "中田小学校・中田中学校の学区で探しています"),
            ("交通", "JR東北本線「南仙台」駅まで歩ける場所を希望されています"),
            ("広さ", "家族で住める、3LDK〜4LDKの間取りが条件です"),
            ("建物", "20戸ほどの落ち着いた規模の、オートロック付きマンションを希望されています"),
        ],
    },
    {
        "slug": "nakajimacho",
        "name": "コープ野村中島丁",
        "mode": "buyer",
        "family": "転勤で仙台に来られる、小学生のお子様がいるご家族です。",
        "wants": [
            ("学区", "八幡小学校・第一中学校の学区で探しています"),
            ("交通", "地下鉄東西線「国際センター」駅と、仙台駅行きのバスが使える場所を希望されています"),
            ("環境", "幹線道路から少し入った、高台の静かな住宅地が条件です"),
            ("建物", "50戸ほどの落ち着いた規模のマンションを希望されています"),
        ],
    },
    {
        "slug": "sunheights",
        "name": "長町サンハイツ",
        "mode": "buyer",
        "family": "転勤で仙台に来られる、小学生のお子様がいるご家族です。",
        "wants": [
            ("学区", "郡山中学校の学区で探しています"),
            ("交通", "地下鉄南北線・JR「長町」駅まで歩ける場所を希望されています"),
            ("環境", "広瀬川の河川敷の公園や、あすと長町のお店に近い場所が条件です"),
            ("建物", "大規模マンションの、眺めの良い上の階を希望されています"),
        ],
    },
    {
        "slug": "matsuo",
        "name": "松尾マンション",
        "mode": "buyer",
        "family": "転勤で仙台に来られる、小学生のお子様がいるご家族です。",
        "wants": [
            ("学区", "北六番丁小学校・上杉山中学校の学区で探しています"),
            ("交通", "JR仙山線「東照宮」駅や地下鉄南北線「北四番丁」駅を使える場所を希望されています"),
            ("環境", "東照宮に近い、落ち着いた住宅街が条件です"),
            ("建物", "リフォームして住む予定のため、築年数よりも立地を重視されています"),
        ],
    },
    {
        "slug": "keikyu",
        "name": "京急仙台プラザ",
        "mode": "buyer",
        "family": "転勤で仙台に来られる、小学生のお子様がいるご家族です。",
        "wants": [
            ("学区", "東宮城野小学校・東華中学校の学区で、小学校が近い場所を探しています"),
            ("交通", "地下鉄東西線「卸町」駅まで歩ける場所を希望されています"),
            ("環境", "イオンスタイル仙台卸町などのお店や、公園が近い場所が条件です"),
            ("建物", "大規模マンションで、リフォームして住む予定のため築年数よりも立地を重視されています"),
        ],
    },
]


def name_html(n):
    # 短い名前は折り返さない。長い名前は自然に折り返す
    return f'<span style="white-space:nowrap">{e(n)}</span>' if len(n) <= 12 else e(n)


def hero(p):
    n = p["name"]
    if p["mode"] == "mix":
        price = e(p["price"])
        lead = ("お手紙をご覧いただき、ありがとうございます。"
                + ("ご相続されたお部屋について、今後のご予定はお決まりでしょうか。" if p.get("inherited") else "")
                + "当社では、お部屋を当社で買い取らせていただく方法と、このマンションを探しているお客様にご紹介する方法の、どちらでもお手伝いできます。ご売却のご予定がなくても構いません。")
        return f"""
  <h1>{name_html(n)}の<span style="white-space:nowrap">ご売却、</span><small>2つの方法でご提案します。</small></h1>
  <p>{lead}</p>
  <div class="opts">
    <article class="opt">
      <div class="k">当社が買い取る場合<span>早く・確実に</span></div>
      <div class="p">{price}<small>前後</small></div>
      <p class="c">当社買取のご提示額</p>
      <ul><li>購入者を探す期間がなく、最短数週間でお引き渡し</li><li>仲介手数料はかかりません</li><li>リフォーム・お掃除・荷物の片付けも不要</li><li>広告や内覧がなく、ご近所に知られません</li></ul>
    </article>
    <article class="opt">
      <div class="k">購入希望の方へ仲介する場合<span>より高く</span></div>
      <div class="p">{price}<small>以上も</small></div>
      <p class="c">目指すことができます</p>
      <ul><li>このマンションを探しているお客様がいます</li><li>相場に近い、より高い価格をめざせます</li><li>リフォーム前提のお客様なので、お部屋の状態は問いません</li><li>期間中は仲介手数料が半額</li></ul>
    </article>
  </div>
  <div class="either">どちらにするか決めていなくても大丈夫です。両方を比べてから、お選びいただけます。</div>
  <p class="fine">※買取金額は、お部屋を拝見したうえで正式にご提示いたします。仲介での売却価格は相場や時期によって異なり、お約束するものではありません。</p>"""
    return f"""
  <h1>{name_html(n)}を、<small>すぐに購入したいお客様がいます。</small></h1>
  <p>お手紙をご覧いただき、ありがとうございます。当社に「{e(n)}に住みたい」と、すぐにご購入いただけるお客様からご依頼をいただいております。ご売却のご予定がなくても構いません。一度お話しさせていただけないでしょうか。</p>
  <div class="opts" style="grid-template-columns:minmax(0,1fr)">
    <article class="opt">
      <div class="k">お部屋の状態は、まったく問いません</div>
      <ul><li>購入後にリフォームして住まれるため、どれだけ汚れていても大丈夫です</li><li>購入の準備が整っているお客様です。お話がまとまれば、すぐにご契約いただけます</li><li>「いくらで売れるのか知りたいだけ」というお問い合わせでも構いません</li></ul>
    </article>
  </div>
  <p class="fine">※購入希望のお客様のご希望時期・お部屋の条件等により、ご紹介できない場合がございます。</p>"""


def wants_block(p):
    lis = "".join(f"<li><b>{e(k)}</b><span>{e(v)}</span></li>" for k, v in p["wants"])
    ok = ""
    if p["mode"] == "mix":
        ok = """
  <div class="ok">
    <div><b>どれだけ汚れていてもOK</b><span>購入後にリフォームして住まれるため、傷・汚れ・設備の古さもそのままで大丈夫です。</span></div>
    <div><b>すぐにご契約可能</b><span>購入の準備が整っているお客様です。お話がまとまれば、すぐにご契約いただけます。</span></div>
    <div><b>金額だけでも歓迎</b><span>「いくらで売れるのか知りたいだけ」というお問い合わせでも構いません。</span></div>
  </div>"""
    return f"""
<section class="band"><div class="wrap">
  <h2>購入希望のお客様が探している条件</h2>
  <div class="card">
    <p class="who">{e(p['family'])}</p>
    <ul class="wants">{lis}</ul>
    <div class="match">{e(p['name'])}は、このすべての条件に当てはまります。</div>
  </div>{ok}
</div></section>"""


def compare_block(p):
    if p["mode"] == "mix":
        price = e(p["price"])
        r1 = f"<tr><th>売却価格</th><td>{price}前後</td><td>{price}以上もめざせます</td></tr>"
    else:
        r1 = "<tr><th>売却価格</th><td>仲介より低めが一般的</td><td>相場に近い価格をめざせます</td></tr>"
    return f"""
<section class="band" style="padding-top:0"><div class="wrap">
  <h2>買取と仲介、どちらが合っていますか</h2>
  <table class="stack">
    <thead><tr><th></th><th>当社の買取</th><th>購入希望の方への仲介</th></tr></thead>
    <tbody>
      {r1}
      <tr><th>売れるまで</th><td>最短で数週間。時期を決めやすい</td><td>お客様との条件調整しだい</td></tr>
      <tr><th>仲介手数料</th><td>かかりません</td><td>かかります（期間中は半額）</td></tr>
      <tr><th>ご近所</th><td>広告・内覧がなく知られにくい</td><td>ご紹介のみで進めることもできます</td></tr>
      <tr><th>向いている方</th><td>早く・確実に・内密に売りたい方</td><td>少しでも高く売りたい方</td></tr>
    </tbody>
  </table>
</div></section>"""


def camp_block(p):
    items = "".join(f"<div><small>{e(a)}</small><strong>{e(b)}</strong><span>{e(c)}</span></div>" for a, b, c in p.get("camp", CAMP_DEFAULT))
    return f"""
<section class="band" style="padding-top:0"><div class="wrap">
  <span class="until">2027年3月31日まで</span>
  <h2>期間限定のご案内</h2>
  <div class="camp">{items}</div>
  <p class="fine">{e(p.get('camp_note', CAMP_NOTE_DEFAULT))}</p>
</div></section>"""


COMMON_TAIL = """
<section class="band" style="padding-top:0"><div class="wrap">
  <h2>ご売却までの流れ</h2>
  <ol class="steps">
    <li><div><b>ご相談・無料査定</b><span>お電話かフォームでご連絡ください。お部屋の状態と周辺の取引から、目安の金額をお伝えします。</span></div></li>
    <li><div><b>買取か仲介かを一緒に選ぶ</b><span>両方の金額と期間を比べてから決められます。この時点で費用はかかりません。</span></div></li>
    <li><div><b>売買契約</b><span>条件がまとまったら契約を結びます。重要な説明は宅地建物取引士が行います。</span></div></li>
    <li><div><b>決済・お引き渡し</b><span>代金を受け取り、鍵をお渡しします。住宅ローンの返済も同じ日にまとめて行えます。</span></div></li>
  </ol>
</div></section>

<section class="band" style="padding-top:0"><div class="wrap">
  <h2>よくあるご質問</h2>
  <details><summary>住宅ローンが残っていても売れますか？</summary><p>売れます。売却代金でローンを返し、同じ日に抵当権を抹消するのが一般的です。</p></details>
  <details><summary>住んだまま売ることはできますか？</summary><p>できます。お引き渡しの日は、お住み替えの予定に合わせてご相談いただけます。</p></details>
  <details><summary>家具や荷物が残ったままでも大丈夫ですか？</summary><p>大丈夫です。当社の買取でも、リフォーム前提のお客様への仲介でも、お部屋の状態は問いません。</p></details>
  <details><summary>相続した部屋で、名義が親のままです。</summary><p>売却の前に相続登記が必要です。提携の司法書士とまとめてお手伝いします。</p></details>
  <details><summary>問い合わせたら、必ず売らないといけませんか？</summary><p>いいえ。金額を聞くだけでも構いません。売るかどうかは、お話を聞いてからゆっくりお決めください。</p></details>
</div></section>
"""


def contact_block(p):
    return f"""
<section class="contact band" id="contact"><div class="wrap">
  <h2>まずはお気軽にご相談ください</h2>
  <p class="sub">お電話には担当の荒川が出ます。金額だけのお問い合わせでも構いません。</p>
  <a class="telbig" href="tel:0223527027">022-352-7027</a>
  <p class="sub" style="margin:4px 0 0">担当 荒川の携帯　<a href="tel:09020204443" style="color:#fff">090-2020-4443</a>（9:00〜22:00）</p>
  <form id="f" novalidate data-prop="{e(p['name'])}">
    <label>お名前<input id="nm" name="nm" autocomplete="name" required></label>
    <label>お電話番号<input id="tl" name="tl" type="tel" autocomplete="tel" inputmode="tel" required></label>
    <label>お部屋番号 <em>分かる範囲で</em><input id="rm" name="rm" placeholder="例：305号室"></label>
    <div><label style="margin-bottom:6px">ご相談の内容</label>
      <div class="chips">
        <label><input type="radio" name="k" value="金額だけ知りたい" checked>金額だけ知りたい</label>
        <label><input type="radio" name="k" value="買取について聞きたい">買取について</label>
        <label><input type="radio" name="k" value="仲介について聞きたい">仲介について</label>
        <label><input type="radio" name="k" value="相続した部屋の相談">相続の相談</label>
      </div></div>
    <label>ご連絡のつきやすい時間帯<select id="tm"><option>いつでも</option><option>午前（9〜12時）</option><option>午後（12〜17時）</option><option>夕方以降（17〜22時）</option></select></label>
    <label>ご質問など <em>任意</em><textarea id="ms" rows="3"></textarea></label>
    <p class="fine" style="margin:0">ご入力いただいた内容は、このお問い合わせへのご連絡にのみ使います。</p>
    <button class="btn act" type="submit">メールで送る</button>
    <div class="done" id="done" role="status"><b>メールアプリが開きます。</b>開かない場合は、下の内容を mail@aoba-re.co.jp までお送りいただくか、お電話ください。<pre id="body"></pre></div>
  </form>
</div></section>

<section class="band"><div class="wrap">
  <h2>会社概要</h2>
  <table class="co">
    <tr><th>商号</th><td>あおば中央法務不動産株式会社</td></tr>
    <tr><th>創業</th><td>1983年（創業43年）</td></tr>
    <tr><th>免許</th><td>宅地建物取引業 宮城県知事免許(11)第002662号</td></tr>
    <tr><th>所在地</th><td>〒980-0005 宮城県仙台市青葉区梅田町1-54</td></tr>
    <tr><th>電話</th><td>022-352-7027（担当 荒川 090-2020-4443）</td></tr>
    <tr><th>メール</th><td>mail@aoba-re.co.jp</td></tr>
    <tr><th>Web</th><td><a href="https://aoba-re.co.jp/">aoba-re.co.jp</a></td></tr>
  </table>
</div></section>"""


SCRIPT = """
<script>
{
const f=document.getElementById('f'),done=document.getElementById('done'),pre=document.getElementById('body');
f.addEventListener('submit',e=>{
  e.preventDefault();
  const v=id=>document.getElementById(id).value.trim();
  if(!v('nm')||!v('tl')){(v('nm')?document.getElementById('tl'):document.getElementById('nm')).focus();return}
  const k=(f.querySelector('input[name=k]:checked')||{}).value||'';
  const prop=f.dataset.prop;
  const text=`${prop} DMを見てのお問い合わせ\\nお名前：${v('nm')}\\nお電話：${v('tl')}\\nお部屋番号：${v('rm')}\\nご相談：${k}\\nご連絡の時間帯：${v('tm')}\\nご質問：${v('ms')}`;
  pre.textContent=text;done.style.display='block';
  location.href='mailto:mail@aoba-re.co.jp?subject='+encodeURIComponent('【DM】'+prop+'のご相談')+'&body='+encodeURIComponent(text);
});
}
</script>"""


def page(p):
    n = p["name"]
    cta = "金額だけ聞いてみる" if p["mode"] == "mix" else "まずは話を聞いてみる"
    return f"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{e(n)} ご所有者様へ</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&family=Noto+Serif+JP:wght@700;900&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<header class="top"><div class="wrap">
  <img src="../assets/logo.jpg" alt="あおば中央法務不動産株式会社">
  <a class="tel-s" href="tel:0223527027">お電話 022-352-7027</a>
</div></header>

<section class="hero band"><div class="wrap">
  <span class="to">{e(n)} ご所有者様へ</span>{hero(p)}
  <div class="cta-row">
    <a class="btn act" href="#contact">{cta}</a>
    <a class="btn ghost" href="tel:0223527027">電話で相談 022-352-7027</a>
  </div>
</div></section>
{wants_block(p)}{compare_block(p)}{camp_block(p)}{COMMON_TAIL}{contact_block(p)}

<footer>© あおば中央法務不動産株式会社　このページは、お手紙をお送りしたご所有者様向けのご案内です。</footer>
<div class="dock"><a class="btn act" href="tel:0223527027">電話する</a><a class="btn ghost" style="border:1px solid var(--line)" href="#contact">{'金額を聞く' if p['mode']=='mix' else '相談する'}</a></div>
{SCRIPT}
</body>
</html>
"""


if __name__ == "__main__":
    for p in PROPS:
        out = ROOT / "public" / p["slug"] / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(p), encoding="utf-8")
        print(f"{BASE_URL}/{p['slug']}/")
