"""ポートフォリオサイトを public/ に書き出す。文章と作品を直すときは WORKS を編集して python3 build.py"""
import os, html
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'public')
MAIL = 'uesugi.samo502@gmail.com'
e = html.escape

# slug, 種類, 題名, 一覧の写真, 見出し, 本文, 情報, リンク, 写真, 全画面の写真(なければNone)
WORKS = [
 dict(slug='equal-love-stage', cat='撮影', meta='舞台撮影', title='=LOVE 舞台背景映像の記録', img='stage', hero='stage',
  head='主役は、背景映像。\nスケールが伝わる構図で記録する。',
  body=['=LOVEの舞台背景映像を制作している会社からの依頼です。今回の主役は演者ではなく背景映像。どの構図ならスケールの大きさが伝わり、映像をくっきり見せられるかを考えて撮影しました。',
        'Webなどに掲載する予定と伺ったので、使える写真を選び、必要な枚数だけを納品しました。'],
  info=[('担当','記録カメラマン'),('依頼','背景映像の制作会社')], photos=['stage3']),
 dict(slug='shibuya-motion', cat='映像', meta='ミュージックビデオ', title='Filix王「shibuya motion」', img='mv', hero='mv',
  head='「ガチャガチャした渋谷」を\nハイパーポップで描く。',
  body=['曲名の「渋谷モーション」から、コンセプトを「ガチャガチャした渋谷」に決めました。',
        'ロケ地は夜の渋谷。映像にはエフェクトをうるさいくらいに重ねて、ハイパーポップの曲調を表現しました。'],
  info=[('担当','プロデューサー、カメラオペレーター'),('監督','teamSAMO'),('アーティスト','Filix王')],
  link=('YouTubeで見る','https://www.youtube.com/watch?v=Q0uD68n1qJ8'), photos=['mv2','mv3','mv4']),
 dict(slug='coach-topia', cat='撮影', meta='イベント撮影', title='COACH TOPIA 日本上陸', img='coach', hero='coach',
  head='撮り直しのきかない一日を、\n撮り逃しゼロで。',
  body=['日本上陸イベントの撮影を担当しました。ヒアリングから撮影カットの提案まで丁寧に進め、必要なショットをリストにして当日に臨みました。',
        '写真の色は、COACH TOPIAのSNSのカラーに寄せて仕上げています。'],
  info=[('担当','撮影、レタッチ'),('クライアント','COACH TOPIA JAPAN'),('撮影日','2024年6月27日'),('カメラ','Sony α7 IV')],
  link=('掲載記事を見る（ELLE girl）','https://www.ellegirl.jp/fashion/column/a61724513/coachtopia2024/'), photos=['coach2']),
 dict(slug='quantum-elegance', cat='撮影', meta='作品撮り', title='Quantum Elegance', img='quantum', hero=None, pos='50% 19%',
  head='大学で初めての作品撮り。\nディレクションから編集まで。',
  body=['大学で初めて取り組んだ作品撮りです。ディレクション、撮影、編集を担当しました。'],
  info=[('担当','ディレクション、撮影、編集')], photos=['quantum','quantum2'], pair=True),
 dict(slug='bousai-fes', cat='撮影', meta='ライブ撮影', title='BOUSAI FES 福島', img='live2', hero='live3',
  head='「躍動感」と「キラキラ」を、\n終演後1時間で届ける。',
  body=['3月16日に福島で行われたライブで、カメラマンを担当しました。依頼は「躍動感」と「キラキラした写真」。広角レンズとクロスフィルターを使って撮影しました。',
        '現場の熱が冷めないうちに見てもらいたくて、終演後1時間以内に選定と編集を終えて納品しました。即日納品の指示はありませんでしたが、とても喜んでいただきました。'],
  info=[('担当','撮影、選定、編集'),('出演','anewhite / 鉄風東京 / ルサンチマン'),('イベント','BOUSAI FES（福島）'),('納品','終演後1時間以内')],
  link=('BOUSAI FESのInstagramを見る','https://www.instagram.com/bousai_fes/'), photos=['live','live2']),
 dict(slug='tabi-swipe', cat='企画', meta='企画・受賞', title='Tabi swipe', img='tabi', hero=None,
  head='非エンジニア4人で挑んだ\n旅行計画アプリ。',
  body=['2026年3月、友人4人でGoogle主催の学生ハッカソンに出場しました。全員が非エンジニアだったので、企画力と使う人の視点に力を注ぎました。',
        '解決したかったのは「計画が面倒で旅行をあきらめてしまう大学生」の悩み。行きたい場所をスワイプで選ぶアプリにしました。'],
  info=[('担当','企画、コンテンツ設計、プレゼン資料、CM・デモ動画、ロゴ'),('受賞','東京大会 最優秀賞 / 全国大会 企業賞・LGTM賞')],
  link=('動画を見る','https://youtu.be/D0qbosg3vzU'), photos=['tabi','tabi2','tabi3']),
 dict(slug='ai-course', cat='企画', meta='企画', title='大学初のAI関連科目', img='ai', hero=None,
  head='750名の申し込みを集め、\n大学初のAI関連科目を開講。',
  body=['大学にAI関連の科目がないことに課題を感じ、自主企画として始めました。まず特別講義を企画・運営し、他大学の学生にも開放してライブ配信も実施。750名の申し込みが集まりました。',
        'この結果をもとに大学と交渉し、講義に登壇したusutaku氏を推薦。正式な科目として開講し、全校生徒約1,300名がAIを学べるようになりました。'],
  info=[('担当','企画、運営、大学との交渉'),('申し込み','750名'),('大学','デジタルハリウッド大学')],
  link=('大学公式サイトの記事を見る','https://www.dhw.ac.jp/news/20250527_usutakuai/'), photos=['ai','ai2']),
 dict(slug='connect', cat='企画', meta='イベント企画', title='卒業パーティー「CONNECT」', img='connect', hero='connect',
  head='無いなら、自分たちでつくる。',
  body=['コロナ前には卒業パーティーがあったと知り、それなら自分たちでつくろうと、大学1年生のときに企画・運営しました。',
        '初めてのイベントでしたが、90人以上の方に来ていただきました。'],
  info=[('担当','企画、運営'),('来場者数','90人以上')], photos=['connect2']),
 dict(slug='route5', cat='Web', meta='Webデザイン・構築', title='RouTe5', img='route5', hero=None,
  head='松本市のゲストハウスの\nWebサイト。', body=['長野県松本市にあるゲストハウスのサイトを、デザインから構築まで担当しました。'],
  info=[('担当','デザイン、構築')], link=('サイトを見る','https://www.route5-guesthouse.com/'), photos=['route5']),
 dict(slug='kei-tanaka', cat='SNS', meta='SNS運用', title='田中渓 Instagram', img='tanaka', hero=None, pos='50% 100%',
  head='切り抜き投稿で、\nフォロワーを2.1万人から4.5万人以上に。',
  body=['YouTube出演動画の切り抜き投稿を設計し、編集と運用を担当しています。Claudeを取り入れて、作業の工数を8割減らしました。'],
  info=[('担当','投稿設計、編集、運用')], link=('Instagramを見る','https://www.instagram.com/keitanaka_radio/?hl=ja'), photos=['tanaka']),
 dict(slug='tsuchiya', cat='Web', meta='Webデザイン', title='土屋運輸', img='tsuchiya', hero=None,
  head='運輸会社の\nコーポレートサイト。', body=['企画、コンセプト、デザインを担当しました。コーディングは全体の40%を受け持っています。'],
  info=[('担当','企画、コンセプト、デザイン、コーディング（40%）')], link=('サイトを見る','https://www.tsuchiya-trn.jp/'), photos=['tsuchiya']),
 dict(slug='rise-matsushita', cat='SNS', meta='リール編集', title='松下りせ Instagram', img='rise', hero=None, pos='50% 100%',
  head='フックと細かなカットで、\nわかりやすく。', body=['リールの編集を担当しました。構成から任せていただき、冒頭のフックと細かなカットでわかりやすさを重視しています。'],
  info=[('担当','構成、編集')], link=('Instagramを見る','https://www.instagram.com/rise.hanamira/?hl=ja'), photos=['rise']),
 dict(slug='yasaichan', cat='映像', meta='YouTube編集', title='ヤサイちゃん', img='yasai', hero=None, pos='50% 100%',
  head='子どもが見て、\nわかりやすい動画に。', body=['子どもが見る動画として、わかりやすさと親しみやすさを意識して編集しました。'],
  info=[('担当','編集')], link=('YouTubeを見る','https://www.youtube.com/@yasaichan831'), photos=['yasai']),
 dict(slug='gekkan-wanko', cat='映像', meta='YouTube立ち上げ', title='月刊わんこ', img='wanko', hero=None, pos='50% 100%',
  head='雑誌の裏側を見せる\nチャンネルの立ち上げ。', body=['雑誌の裏側を紹介するYouTubeチャンネルの企画、テンプレート作成、初期の進行を担当しました。'],
  info=[('担当','企画、テンプレート作成、初期進行')], link=('YouTubeを見る','https://www.youtube.com/@gekkan_wanko/videos'), photos=['wanko']),
 dict(slug='miyagi-university', cat='映像', meta='アフタームービー', title='宮城大学 研修紹介', img='miyagi', hero=None,
  head='大人向けDX研修の\nアフタームービー。', body=['大人向けDX研修のアフタームービーを制作しました。'],
  info=[('担当','映像制作')], link=('研修のサイトを見る','https://myuddx.jp/'), photos=['miyagi']),
 dict(slug='cubic', cat='撮影', meta='公演撮影', title='立教大学CUBIC', img='cubic', hero=None, pos='50% 100%',
  head='K-POPダンスサークルの\n公演撮影。', body=['立教大学のK-POPダンスサークル、CUBICの公演撮影を担当しました。'],
  info=[('担当','撮影')], link=('YouTubeを見る','https://www.youtube.com/@cubic_kpop/videos'), photos=['cubic']),
]
W = {w['slug']: w for w in WORKS}
br = lambda s: e(s).replace('\n', '<br>')

def page(path, title, desc, main, hero=None, alt=''):
    r = '../' * path.count('/')
    logo = 'logo-white' if hero else 'logo'
    h = f'<img class="cover" src="{r}img/{hero}.jpg" alt="{e(alt)}"><div class="shade"></div>' if hero else ''
    full = 'Ren Uesugi' if not title else f'{title} | Ren Uesugi'
    doc = f'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=1440">
<title>{e(full)}</title>
<meta name="description" content="{e(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Zen+Old+Mincho:wght@400;500&display=swap">
<link rel="stylesheet" href="{r}style.css">
</head>
<body>
<header class="{'hero' if hero else 'plain'}">{h}
<div class="bar"><a class="logo" href="{r}index.html"><img src="{r}img/{logo}.png" width="109" height="45" alt="Ren Uesugi"></a>
<button class="menu" aria-label="メニューを開く" aria-expanded="false" aria-controls="nav"><img src="{r}img/menu.svg" width="28" height="28" alt=""></button></div>
</header>
<dialog id="nav" aria-label="メニュー"><button class="close" aria-label="メニューを閉じる">閉じる</button>
<nav><a href="{r}works.html">Works</a><a href="{r}about.html">About</a><a href="{r}about.html#contact">Contact</a></nav></dialog>
<main>
{main}
</main>
<footer><div class="wrap"><nav><a href="{r}works.html">Works</a><a href="{r}about.html">About</a><a href="{r}about.html#contact">Contact</a></nav>
<div><a href="mailto:{MAIL}">{MAIL}</a><small>© 2026 Ren Uesugi</small></div></div></footer>
<script src="{r}site.js"></script>
</body>
</html>
'''
    f = os.path.join(OUT, path); os.makedirs(os.path.dirname(f), exist_ok=True); open(f, 'w').write(doc)

def card(w, r='', cls='', big=False, tag=False):
    pos = f' style="object-position:{w["pos"]}"' if w.get('pos') else ''
    t = f' data-cat="{w["cat"]}"' if tag else ''
    return (f'<a class="card {cls}"{t} href="{r}works/{w["slug"]}.html"><span class="ph"><img src="{r}img/{w["img"]}{"" if big else "-s"}.jpg" alt=""{pos}></span>'
            f'<span class="meta">{e(w["meta"])}</span><span class="name">{e(w["title"])}</span></a>')
def rows(items, dt=False):
    return ''.join(f'<div><{a}>{e(x)}</{a}><{b}>{e(y)}</{b}></div>' for x, y in items for a, b in [('dt', 'dd')])
CONTACT = f'''<section class="contact" id="contact"><h2>撮影や編集のご相談</h2>
<p>内容が決まっていなくても大丈夫です。日程と、やりたいことを送ってください。</p><a href="mailto:{MAIL}">{MAIL}</a></section>'''
DO = [('企画','コンセプト、構成、ヒアリング'),('撮影','ライブ、イベント、舞台、MV'),('編集・SNS運用','リール、ショート、YouTube'),('Web','デザイン、構築')]
AWARD = [('2026','Google主催 学生ハッカソン 東京大会 最優秀賞'),('2025','大学公式サイトに、AI関連科目の開講が掲載')]
SIDE = f'<section><h2>できること</h2><dl class="do">{rows(DO)}</dl></section><section><h2>受賞・掲載</h2><dl class="info">{rows(AWARD)}</dl></section>'
LEAD = 'ライブやイベントの撮影、MV、YouTubeとInstagramの編集・運用、Webサイトの制作をしています。'

grid = ''.join(card(w) for w in WORKS[1:9])
page('index.html', '', LEAD, f'''<div class="wrap home"><div class="col">
<div class="intro"><h1>企画から撮影、編集まで。<br>見る人に届くところまでつくります。</h1><p>{LEAD}</p></div>
{card(WORKS[0], big=True)}
<div class="two">{grid}</div>
<a class="all" href="works.html">すべての作品を見る（{len(WORKS)}件）</a>
{CONTACT}</div>
<aside>{SIDE}<section class="more"><h2>SNS・Webの仕事</h2>{card(W['kei-tanaka'])}{card(W['tsuchiya'])}</section></aside></div>''', 'live', 'BOUSAI FES 福島のステージ')

cats = ['すべて'] + list(dict.fromkeys(w['cat'] for w in WORKS))
page('works.html', '作品一覧', '上杉廉の作品一覧です。', f'''<div class="wrap list"><h1>作品一覧</h1>
<div class="filter">{''.join(f'<button aria-pressed="{str(i==0).lower()}">{c}</button>' for i, c in enumerate(cats))}</div>
<div class="three">{''.join(card(w, tag=True) for w in WORKS)}</div>{CONTACT}</div>''')

page('about.html', 'About', '上杉廉のプロフィールと連絡先です。', f'''<div class="wrap about"><div class="top"><img src="img/me.jpg" alt="上杉 廉" width="1085" height="1155">
<div class="copy"><h1>上杉 廉</h1><p class="meta">うえすぎ れん / Ren Uesugi</p>
<p>デジタルハリウッド大学で学びながら、MV、ライブ、ブランドイベントの撮影、YouTubeやInstagramの編集・運用、Webサイトの制作をしています。</p>
<p>大事にしているのは「無ければ、自分でつくる」こと。見る人に届き、反応が生まれるところまで、企画から形にしていきます。</p></div></div>
<div class="two">{SIDE}</div>{CONTACT}</div>''')

for i, w in enumerate(WORKS):
    link = f'<a class="out" href="{e(w["link"][1])}" target="_blank" rel="noopener">{e(w["link"][0])}</a>' if w.get('link') else ''
    ph = ''.join(f'<img src="../img/{p}.jpg" alt="{e(w["title"])}の画像 {n}">' for n, p in enumerate(w['photos'], 1))
    nxt = ''.join(card(WORKS[(i + k) % len(WORKS)], '../') for k in (1, 2, 3))
    page(f'works/{w["slug"]}.html', w['title'], w['body'][0], f'''<article class="wrap work"><div class="text"><div class="copy"><p class="meta">{e(w['meta'])} / {e(w['title'])}</p>
<h1>{br(w['head'])}</h1>{''.join(f'<p>{e(b)}</p>' for b in w['body'])}{link}</div><dl class="info">{rows(w['info'])}</dl></div>
<div class="photos{' pair' if w.get('pair') else ''}">{ph}</div>
<section class="next"><h2>ほかの作品</h2><div class="three">{nxt}</div></section>{CONTACT}</article>''', w['hero'], w['title'])
print(len(WORKS), '作品を書き出しました')
