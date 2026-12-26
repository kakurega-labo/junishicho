import json,csv,html,re,os,datetime as dt
from calc import *
from conf import SITE
import animals
EN='Earthly Branches Agency';ABBR='EBA'  # 英語名。変えるときはここだけ直す
OUT='../dist';animals.write(OUT+'/img');esc=html.escape
W=open('world.txt').read();J=open('jp.txt').read()
open(OUT+'/js/map-world.js','w').write('/* 北極中心の世界地図（Natural Earth 1:110m を加工） */\nconst WORLD="'+W+'";\n')
open(OUT+'/js/map-jp.js','w').write('/* 日本地図（Natural Earth 1:10m を加工） */\nconst JP="'+J+'";\n')
def J_(y,m,d,h,i=0): return int(dt.datetime(y,m,d,h,i,tzinfo=JST).timestamp()*1000)
N=sum(1 for c in CITY if not c['late']);NL=len(CITY)-N;NO=len({c['off'] for c in CITY})
SOMU='長官官房 総務課';JINJI='長官官房 人事課';HIKI='交代部 引継課';KOYO='交代部 暦課';UKE='煩悩部 受付課';SHO='煩悩部 鐘楼課';HINO='観測部 日の出課'
CHO='<span class="a-uma">午（うま）</span><span class="a-mi">未（ひつじ）</span>'
UPD='2026年12月26日'
# ---------------- お知らせ ----------------
A=[
(2026,12,26,0,0,'重要','十二支庁を名乗るメールや電話にご注意ください',SOMU,['十二支庁が、住所、電話番号、写真、金銭をお尋ねすることはありません。','当庁から個別にメールや電話で連絡することもありません。引継書と煩悩の受付は、本サイトの窓口だけで行っています。','「今年の干支が変わったため、差額の支払いが必要です」という連絡は、当庁によるものではありません。干支の交代に費用はかかりません。'],['policy.html','faq.html']),
(2026,12,26,0,0,'人事','長官の交代について（1月1日付）',JINJI,['令和9年1月1日付で、長官を次のとおり交代します。','<div class="tb"><table><thead><tr><th>発令日</th><th>新</th><th>旧</th></tr></thead><tbody><tr><td>令和9年1月1日</td><td>長官　未（ひつじ）</td><td>長官　午（うま）</td></tr></tbody></table></div>','未は、2015年以来12年ぶりの着任です。なお、次の人事異動は令和10年1月1日の予定です。以後も1年ごとに、決まった順番で行います。'],['about.html#aisatsu','junishi.html']),
(2026,12,26,0,0,'日の出','令和9年 初日の出の実施について',HINO,['令和9年1月1日の初日の出を、予定どおり実施します。国内で最も早い地点は南鳥島の5時27分、最も遅い地点は与那国島の7時32分です。','初日の出は、雨天決行です。雲、霧その他の理由で見えない場合も、雲の上で実施します。','時刻の変更、延長、再実施のご要望には、お応えできません。'],['hinode.html','kitei.html']),
(2026,12,26,0,0,'庁務','「十二支に猫を加えること」に関する意見募集の結果について',SOMU,['標記について意見を募集したところ、1,208件の意見が提出されました。ご協力ありがとうございました。','<div class="tb"><table><thead><tr><th>提出者</th><th class="r">件数</th></tr></thead><tbody><tr><th>猫</th><td class="r">1,203件</td></tr><tr><th>子（ねずみ）</th><td class="r">4件</td></tr><tr><th>その他</th><td class="r">1件</td></tr></tbody></table></div>','猫から提出された意見のうち、412件は足跡だけでした。賛否は確認できませんでしたが、提出の意思は確認できました。','<h2>当庁の考え方</h2>年の干支の定員は、規程第2条で12と定めています。欠員がないため、現時点で定員を増やす予定はありません。いただいた意見は、日当たりのよい場所で保管します。'],['saiyo.html','kitei.html']),
(2026,12,26,0,0,'庁務','窓口の開設について',SOMU,['引継書の作成と、煩悩の提出の受付を開始しました。窓口の開設期間は、12月26日から1月7日までです。','どちらの手続きも無料です。印鑑は不要です。引継書の確認印は、当庁が押します。'],['tetsuzuki.html']),
(2026,12,26,0,0,'重要','「大切なお知らせ」の封筒をお届けしています',HIKI,None,[]),
(2026,12,27,10,0,'庁務','長官執務室の片付けの状況について',SOMU,['長官の交代に伴い、執務室の片付けを進めています。','本日までに、蹄鉄4点と、未開封のにんじん1袋が見つかりました。いずれも午本人のものであることを確認し、返却しました。','床の傷については、原因を確認する必要がないと判断しました。'],['data.html#jisseki']),
(2026,12,28,9,0,'庁務','当庁の仕事納めについて',SOMU,['多くの官公庁は本日が仕事納めですが、当庁の仕事納めは12月31日24時です。','同時刻に仕事始めとなるため、年末年始の休業はありません。'],['about.html#nenkan']),
(2026,12,29,9,0,'庁務','庁舎の大掃除の結果について',SOMU,['本日、庁舎の大掃除を実施しました。','書庫の奥から、2015年に着任していた未のものとみられる毛が、枕ひとつ分見つかりました。本人に照会したところ、「そのままで構いません」との回答がありました。'],['henko.html']),
(2026,12,30,9,0,'人事','次期長官の着任準備の状況について',JINJI,['次期長官の未について、背広の採寸を実施しました。毛量を考慮し、通常より一回り大きい寸法で仕立てています。','椅子は、前任者の高さから40センチ下げます。調整は、着任後に本人の確認を受けて行います。'],['junishi.html#hitsuji']),
(2026,12,31,19,0,'交代','世界の交代の開始について',HIKI,['日本時間の本日19時、キリスィマスィ島（キリバス）が1月1日を迎え、本年最初の交代を完了しました。','以後、時差に沿って順に交代し、明日20時のパゴパゴ（アメリカ領サモア）で完了する予定です。'],['koutai.html']),
(2026,12,31,22,13,'煩悩','煩悩の処理の開始について',SHO,['22時13分、第1号の処理を開始しました。1分に1件ずつ、番号順に処理します。','順番の変更や、まとめての処理はできません。鐘の音は、処理状況のページでお聞きいただけます。'],['kane.html','bonno.html']),
(2026,12,31,23,59,'煩悩','第107号までの処理の完了について',SHO,['第107号までの処理を完了しました。','残る第108号は、慣例により新年に処理します。担当者は、鐘の前で待機しています。'],['kane.html']),
(2027,1,1,0,0,'人事','長官の交代の完了について',JINJI,['本日午前0時、長官が午から未に交代しました。','引き継ぎは、執務室で行いました。午は「あとはよろしく」と述べ、定時で退勤しました。未はうなずきました。','これに伴い、本サイトの長官あいさつを更新しました。'],['about.html#aisatsu','kitei.html#kokuji']),
(2027,1,1,0,1,'煩悩','全108件の処理の完了について',SHO,['第108号の処理を完了し、令和8年分の処理をすべて終了しました。','この後に提出された煩悩は、翌年へ繰り越します。三が日中に発生した煩悩も同じ扱いです。'],['kane.html']),
(2027,1,1,5,27,'日の出','初日の出の開始について',HINO,['5時27分、南鳥島で国内最初の日の出を確認しました。','各地の状況は、初日の出のページでお知らせします。'],['hinode.html']),
(2027,1,1,7,32,'日の出','国内の初日の出の終了について',HINO,['7時32分、与那国島で日の出を迎え、国内の初日の出を終了しました。','見逃した方は、明朝の日の出をご利用ください。内容は、ほぼ同じです。'],['hinode.html']),
(2027,1,1,20,0,'交代','世界の交代の完了について',HIKI,[f'日本時間の本日20時、パゴパゴ（アメリカ領サモア）が交代し、対象の{N}都市の交代を完了しました。','旧暦の地域では、2月まで午が引き続き担当します。午には、本日20時以降も一部地域で勤務が残っていることを伝えました。'],['koutai.html#kyureki']),
(2027,1,2,9,0,'庁務','初夢のお問い合わせについて',SOMU,['初夢に関するお問い合わせを多数いただいています。','初夢は当庁の所管ではありません。富士山、鷹、なすの出演依頼も受け付けていません。','なお、夢に未が出てきた場合は、数えずにそのままお休みください。'],['faq.html']),
(2027,1,4,9,0,'庁務','長官の訓示について',SOMU,['本日、長官の未が職員に訓示を行いました。','内容は「よろしくお願いします」でした。所要時間は4秒で、そのうち2秒はうなずきでした。'],['about.html#aisatsu']),
(2027,1,7,18,0,'庁務','本年の窓口の終了について',SOMU,['引継書と煩悩の受付を終了しました。ご利用ありがとうございました。','次回は、未から申への交代です。それまでの間、長官の未が年の干支を担当します。'],['about.html']),
]
NEWS=[];cnt={}
for a in A:
    k=f'{a[0]}{a[1]:02d}{a[2]:02d}';cnt[k]=cnt.get(k,0)+1
    NEWS.append(dict(u=f'news/{k}{cnt[k]:02d}.html',t=J_(*a[:5]),c=a[5],h=a[6],dept=a[7],b=a[8],rel=a[9],ymd=a[:3],no=len(NEWS)+1))
EN_=next(x for x in NEWS if x['b'] is None);ENV=EN_['u'];EN_['page']=1  # 封筒のお知らせ（本文は pages.py）
CHUI=NEWS[0]['u']
PAGES={'index.html':'ホーム','koutai.html':'世界の交代','hinode.html':'初日の出の実施予定','tetsuzuki.html':'手続き・窓口','hikitsugi.html':'引継書の作成','bonno.html':'煩悩の提出','kane.html':'煩悩の処理状況','news.html':'お知らせ・発表','about.html':'十二支庁について','junishi.html':'十二支の紹介','kitei.html':'規程・告示','data.html':'統計・資料','henko.html':'着任者向け資料','saiyo.html':'採用情報','faq.html':'よくある質問','accessibility.html':'アクセシビリティ','policy.html':'サイトポリシー','sitemap.html':'サイトマップ',ENV:'十二支庁からの大切なお知らせ'}
NAV=['koutai.html','hinode.html','tetsuzuki.html','news.html','about.html','data.html','faq.html']
NCUR={ENV:'news.html','hikitsugi.html':'tetsuzuki.html','bonno.html':'tetsuzuki.html','kane.html':'tetsuzuki.html','junishi.html':'about.html','kitei.html':'about.html','saiyo.html':'about.html','henko.html':'data.html'}
PARENT={ENV:'news.html','hikitsugi.html':'tetsuzuki.html','bonno.html':'tetsuzuki.html','kane.html':'tetsuzuki.html','junishi.html':'about.html','kitei.html':'about.html','saiyo.html':'about.html','henko.html':'data.html'}
IDX=[]
# フッターと、スマートフォンのメニューに出す項目（同じ並びを使う）
FG=[('年越しの情報',[('koutai.html',None),('hinode.html',None),('kane.html',None),('news.html',None)]),('手続き',[('tetsuzuki.html',None),('hikitsugi.html',None),('bonno.html',None),('faq.html',None)]),('十二支庁',[('about.html',None),('junishi.html',None),('kitei.html',None),('data.html',None),('saiyo.html',None)]),('このサイト',[('policy.html',None),('accessibility.html',None),('sitemap.html',None)])]
def li(u,t=None):
    b=u.split('#')[0];return f'<li><a href="{u}">{t or PAGES[b]}</a></li>'
IC={'index.html':('ホーム','<path d="M4 11l8-7 8 7v9h-6v-6h-4v6H4z"/>'),'koutai.html':('交代','<circle cx="12" cy="12" r="9"/><path d="M12 6v6l4 3"/>'),'tetsuzuki.html':('手続き','<path d="M6 3h9l4 4v14H6zM14 3v5h5M9 12h7M9 16h7"/>'),'hinode.html':('初日の出','<path d="M3 18h18M6 18a6 6 0 0 1 12 0M12 4v4M4.500 9.500l2 2M19.500 9.500l-2 2M7 21.500h10"/>')}
def HM(u):
    # スマートフォン用。ヘッダー右側のボタンで開く
    def it(x,n,i):
        sv=f'<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{i}</svg>'
        return f'<li><span class="here" aria-current="page">{sv}{n}</span></li>' if x==u else f'<li><a href="{x}">{sv}{n}</a></li>'
    def gl(k): h,v=FG[k];return f'<div><h2>{h}</h2><ul>'+''.join(f'<li><span class="here" aria-current="page">{t or PAGES[x]}</span></li>' if x==u else li(x,t) for x,t in v)+'</ul></div>'
    return '<button class="hb-b" type="button" id="hb" aria-expanded="false" aria-controls="hbm"><i></i><span>メニュー</span></button>','<nav class="hbm" id="hbm" aria-label="メニュー" hidden><ul class="mm">'+''.join(it(x,n,i) for x,(n,i) in IC.items())+f'</ul><div class="ml"><div>{gl(0)}{gl(2)}</div><div>{gl(1)}{gl(3)}</div></div></nav>'
LOGO='<img src="img/mark.svg" alt="" width="54" height="54">'
import budoux
from bs4 import BeautifulSoup,NavigableString
BP=budoux.load_default_japanese_parser()
SKIP={'script','style','select','option','textarea','title','svg','button','time'}
# 語の途中で折り返さないように、まとめる言葉
KEEP='日の|出 予定ど|おり 後|任者 うな|ずき な|お 切り|替え か|月足らず 年賀は|がき 見た|目 暦の|上 行政機関に|も 急が|ずに よく|ある 以|来 あけ|まして （| 「|'.split()
def wb(t):
    if len(t)<=4: return esc(t,quote=False)
    o='<wbr>'.join(esc(p,quote=False) for p in BP.parse(t))
    for k in KEEP: o=o.replace(k.replace('|','<wbr>'),k.replace('|',''))
    return o
def phrase(h):
    # タグの外の文章だけに、文節の切れ目（wbr）を入れる
    out=[];st=[]
    for tok in re.split(r'(<!--.*?-->|<[^>]+>)',h,flags=re.S):
        if tok.startswith('<'):
            m=re.match(r'<(/?)([a-zA-Z0-9]+)',tok)
            if m and m[2].lower() in SKIP and not tok.endswith('/>'):
                if m[1]: st and st.pop()
                else: st.append(m[2])
            out.append(tok)
        elif st or not re.search(r'[\u3040-\u30ff\u4e00-\u9fff]',tok): out.append(tok)
        else:
            a=re.match(r'\s*',tok)[0];z=re.search(r'\s*$',tok)[0];out.append(a+wb(html.unescape(tok[len(a):len(tok)-len(z)]))+z)
    return ''.join(out)
# ---------------- 検索結果と、共有したときの表示 ----------------
DESC={'index.html':'年の干支の交代を担当する、十二支庁のホームページです。午（うま）から未（ひつじ）への交代、引継書の作成、煩悩の提出、各地の初日の出の時刻をご案内します。',
'bonno.html':'煩悩（様式第2号）を提出すると、1から108までの整理番号を発行します。処理は12月31日22時13分から、番号順に鐘で行います。手数料は無料です。',
'hikitsugi.html':'2026年の自分から2027年の自分への引継書（様式第1号）を作成します。完了した事項、未完了の事項、申し送りを1枚にまとめ、画像で保存できます。',
'koutai.html':'年の干支は、各地の1月1日午前0時に交代します。キリスィマスィ島からパゴパゴまで、世界80都市の状況をお知らせします。',
'news.html':'長官の交代、初日の出の実施、煩悩の処理など、十二支庁からのお知らせと発表を、新しい順に掲載しています。',
'faq.html':'「手続きをしないと、干支は交代しませんか。」「ひつじですか。ヤギですか。」など、お問い合わせの多い質問と回答を掲載しています。',
'data.html':'令和8年から令和9年にかけての、年の干支の交代に関する統計と、長官の在任実績です。',
'policy.html':'十二支庁ホームページの利用条件と、情報の取扱いについて定めています。',
'sitemap.html':'十二支庁ホームページの全ページの一覧と、サイト内検索、表示設定です。',
'accessibility.html':'十二支庁ホームページを、どなたにも利用しやすいものにするための取組です。'}
OG={'index.html':('home.png','十二支庁。年の干支の交代は、1月1日午前0時です。'),'koutai.html':('koutai.png','長官の交代。旧、午（うま）。新、未（ひつじ）。'),'hinode.html':('hinode.jpg','初日の出は雨天決行です。海から昇る朝日の絵。'),'bonno.html':('bonno.jpg','煩悩の提出はお早めに。梵鐘の絵。'),'kane.html':('bonno.jpg','煩悩の提出はお早めに。梵鐘の絵。'),'hikitsugi.html':('hikitsugi.jpg','2026年の自分から2027年の自分への引継書。'),'saiyo.html':('saiyo.jpg','十二支採用情報。応募書類の上に猫が座っている絵。')}
def metas(u,full,d):
    if u=='404.html': return '<meta name="robots" content="noindex">'
    url=f'https://{SITE}/'+('' if u=='index.html' else u[:-5]);im,alt=OG.get(u,OG['index.html'])
    k=lambda p,c:f'<meta property="{p}" content="{esc(c)}">'
    x=next((x for x in NEWS if x['u']==u),None)
    return '\n'.join([f'<meta name="description" content="{esc(d)}">','<meta name="theme-color" content="#ffffff">','<meta name="format-detection" content="telephone=no">',f'<link rel="canonical" href="{url}">',
        k('og:type','website' if u=='index.html' else 'article'),k('og:site_name','十二支庁'),k('og:locale','ja_JP'),k('og:title',full),k('og:description',d),k('og:url',url),k('og:image',f'https://{SITE}/img/ogp/{im}'),k('og:image:width','1200'),k('og:image:height','630'),k('og:image:alt',alt)]
        +([k('article:published_time',dt.datetime.fromtimestamp(x['t']/1000,JST).isoformat())] if x else [])+['<meta name="twitter:card" content="summary_large_image">'])
def shell(u,title,main,js=(),search=None,desc=''):
    cur=NCUR.get(u,'news.html' if u.startswith('news/') else u)
    nav=''.join(f'<li><a href="{x}"{" aria-current=page" if x==cur else ""}>{"初日の出" if x=="hinode.html" else PAGES[x]}</a></li>' for x in NAV)
    # フッターでは、いま開いているページをリンクにしない
    def fl(x,t=None): return f'<li><span class="here" aria-current="page">{t or PAGES[x]}</span></li>' if x==u else li(x,t)
    full=title+' | 十二支庁' if u!='index.html' else '十二支庁'
    hb,hm=HM(u)
    h=f'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light">
<title>{full}</title>
{metas(u,full,DESC.get(u) or desc or title)}
<link rel="icon" href="img/mark.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="img/icon-180.png">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=BIZ+UDPGothic:wght@400;700&display=swap">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=BIZ+UDPMincho&display=swap">
<link rel="stylesheet" href="css/site.css">
<script>try{{var c=JSON.parse(sessionStorage.getItem('jc-clock')||'{{}}');if((c.sp?c.sim+(Date.now()-c.real)*c.sp:Date.now())>={J_(2027,1,1,0)})document.documentElement.className='mi';if(localStorage.getItem('jc-size')==='1')document.documentElement.classList.add('big')}}catch(e){{}}</script>
</head>
<body>
<a class="skip" href="#main">本文へ移動</a>
<header>
<div class="hd"><div class="w"><a class="logo" href="index.html">{LOGO}<span><b>十二支庁</b><small lang="en">{EN}</small></span></a>
<div class="tools"><div class="size" role="group" aria-label="文字サイズ">文字サイズ<button type="button">標準</button><button type="button">大</button></div>
<form class="srch" role="search"><label class="vh" for="hq">サイト内を検索</label><input id="hq" type="search" placeholder="サイト内を検索"><button>検索</button></form></div>{hb}</div></div>
{hm}
<nav class="gn" aria-label="メインメニュー"><div class="w"><ul>{nav}</ul></div></nav>
</header>
<div class="hbk" id="hbk" hidden></div>
<div class="shime"></div>
<main id="main">
{main}
</main>
<footer class="ft"><div class="w"><div class="g">
<div><a class="logo" href="index.html"><img src="img/mark-w.svg" alt="" width="54" height="54"><span><b>十二支庁</b><small lang="en">{EN}</small></span></a><p style="margin-top:12px">所在地　暦の上<br>窓口開設期間　12月26日から1月7日まで</p></div>
{''.join(f'<div><h2>{h}</h2><ul>'+''.join(fl(x,t) for x,t in v)+'</ul></div>' for h,v in FG)}
</div><div class="b"><p>十二支庁は、いずれの国の行政機関にも属していません。</p><a href="#main">ページの先頭へ</a></div></div></footer>
{''.join(f'<script src="js/{x}.js"></script>' for x in js)}<script src="js/site.js"></script>
</body>
</html>
'''
    # 下の階層のページは「../」、見つからないページはどの階層でも出るので「/」から始める
    base='/' if u=='404.html' else '../'*u.count('/')
    if base: h=re.sub(r'\b(href|src)="(?!https?:|/|#|data:|mailto:)',lambda m:m[0]+base,h)
    hd,bd=h.split('<body>',1);open(f'{OUT}/{u}','w',encoding='utf-8').write(hd+'<body>'+phrase(bd))
    if search is not False:
        t=re.sub(r'<(script|style|svg|select|table)[\s\S]*?</\1>',' ',search or main);t=html.unescape(re.sub(r'<[^>]+>',' ',t));IDX.append(dict(u=u,h=title,b=re.sub(r'\s+',' ',t).strip()))
def page(u,lead,dept,body,rel=(),js=('data',),toc=(),upd=UPD,title=None,crumb=None,search=None,fb=True,extra=''):
    title=title or PAGES[u];par=PARENT.get(u)
    cr='<li><a href="index.html">ホーム</a></li>'+(crumb or (f'<li><a href="{par}">{PAGES[par]}</a></li>' if par else ''))+f'<li>{title}</li>'
    tc=('<nav aria-label="ページ内の目次"><h2>このページの内容</h2><ul>'+''.join(f'<li><a href="#{a}">{b}</a></li>' for a,b in toc)+'</ul></nav>') if toc else ''
    rl='<nav aria-label="関連ページ"><h2>関連ページ</h2><ul>'+''.join(li(x,RELN.get(x)) for x in rel)+'</ul></nav>' if rel else ''
    ask=f'<div class="ask"><h2>このページに関する問い合わせ先</h2><p><b>十二支庁 {dept}</b></p><p>電話の窓口は設けていません。<a href="faq.html">よくある質問</a>もご覧ください。</p></div>' if dept else ''
    fbk='<div class="fb"><p id="fb-q">このページは役に立ちましたか。</p><div role="group" aria-labelledby="fb-q"><button type="button">はい</button><button type="button">いいえ</button><button type="button">まだ読んでいない</button></div></div>' if fb else ''
    m=f'''<div class="ttl"><div class="w"><nav class="crumb" aria-label="現在の位置"><ol>{cr}</ol></nav><h1>{title}</h1>{f'<p class="ld">{lead}</p>' if lead else ''}<dl class="meta"><div><dt>更新日</dt><dd>{upd}</dd></div>{f'<div><dt>担当</dt><dd>{dept}</dd></div>' if dept else ''}{extra}</dl></div></div>
<div class="w cols"><article>
{body}
{ask}{fbk}
</article><aside>{tc}{rl}</aside></div>'''
    shell(u,title,m,js,search if search is not None else (lead or '')+body,lead and re.sub('<[^>]+>','',lead))
RELN={CHUI:'十二支庁を名乗る連絡への注意','about.html#aisatsu':'長官あいさつ','about.html#nenkan':'年間業務','data.html#jisseki':'長官の在任実績','junishi.html#hitsuji':'未（ひつじ）の紹介','kitei.html#kokuji':'告示','koutai.html#kyureki':'旧暦の地域の取扱い'}
def dl(*r): return '<dl class="dl">'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in r)+'</dl>'
def cell(t,c,l=''):
    n=re.sub('<[^>]+>','',str(c));return f'<{t}{" class=nb" if len(n)<=7 else ""}{f" data-l=\"{l}\"" if l else ""}>{c}</{t}>'
def tbl(head,rows,cap='',id='',rh=True,stk=0):
    return f'<div class="tb"><table{f" id={id}" if id else ""}{" class=stk" if stk else ""}>{f"<caption>{cap}</caption>" if cap else ""}<thead><tr>'+''.join(f'<th>{h}</th>' for h in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(cell('th' if rh and i==0 else 'td',c,head[i] if stk and i else '') for i,c in enumerate(r))+'</tr>' for r in rows)+'</tbody></table></div>'
os.makedirs(OUT+'/news',exist_ok=True)
for x in NEWS:
    OG[x['u']]=(x['u'][5:-5]+'.png',x['h'])
    if x['b']:
        t=''
        for p in x['b']:
            if not p.startswith('<') and len(t+p)<=130: t+=p
        DESC[x['u']]=t
OG[ENV]=('futo.jpg','十二支庁の水色の封筒。「年の干支の交代に関する大切なお知らせです。落ち着いて開封してください。」と書かれている。')
DESC[ENV]='年の干支の交代にあたり、2027年を迎える方へ、大切なお知らせの封筒をお届けしています。落ち着いて開封してください。'
DESC['news/2026122602.html']='令和9年1月1日付で、長官を午（うま）から未（ひつじ）に交代します。未は、2015年以来12年ぶりの着任です。'
DESC['news/2026122604.html']='「十二支に猫を加えること」について意見を募集したところ、1,208件の意見が提出されました。このうち1,203件は、猫からの提出です。'
exec(open('pages.py',encoding='utf-8').read())
shell('404.html','ページが見つかりません','<div class="ttl"><div class="w"><h1>ページが見つかりません</h1><p class="ld">お探しのページは、別の場所へ移ったか、まだ来ていない年のものです。</p></div></div><div class="w cols"><article><p>アドレスをご確認いただくか、次のページからお探しください。</p><ul class="d"><li><a href="index.html">ホーム</a></li><li><a href="news.html">お知らせ・発表</a></li><li><a href="sitemap.html">サイトマップ（サイト内検索）</a></li></ul></article></div>',search=False)
open(OUT+'/_redirects','w').write(f'/fuutou /{ENV[:-5]} 301\n/fuutou.html /{ENV[:-5]} 301\n/news-:id /news/:id 301\n')
json.dump([dict(id=x['u'][5:-5],h=wb(x['h']),c=x['c'],ymd=x['ymd'],no=x['no']) for x in NEWS if x['u']!=ENV],open('../art/news.json','w'),ensure_ascii=False)
# ---------------- お知らせの個別ページ ----------------
for x in NEWS:
    if x.get('page'): continue
    y,m,d=x['ymd'];b=''.join(p if p.startswith(('<div','<h2')) and not p.startswith('<h2') else (re.sub(r'(<h2>.*?</h2>)(.*)',r'\1<p>\2</p>',p) if p.startswith('<h2') else f'<p>{p}</p>') for p in x['b'])
    body=f'<div id="gate" data-t="{x["t"]}" hidden><div class="box"><h2>この発表は、まだ公表していません</h2><p>公表予定日時は、{y}年{m}月{d}日 {jhm(x["t"])}（日本時間）です。公表後に、もう一度お越しください。</p></div></div><div id="body">{b}</div>'
    page(x['u'],'',x['dept'],body,rel=x['rel']+['news.html'],title=x['h'],crumb='<li><a href="news.html">お知らせ・発表</a></li>',upd=f'{y}年{m}月{d}日',search=''.join(x['b']),extra=f'<div><dt>分類</dt><dd>{x["c"]}</dd></div><div><dt>発表番号</dt><dd>十二支発第{x["no"]}号</dd></div>')
    IDX[-1]['t']=x['t']
# ---------------- データ ----------------
D=dict(city=[{**{k:c[k] for k in('n','t','late')},'x':lonlat(c['la'],c['lo'])[0],'y':lonlat(c['la'],c['lo'])[1]} for c in CITY],stn=[{k:s[k] for k in('n','la','lo','t')} for s in STN],pref=[{k:p[k] for k in('n','t','a')} for p in PREF],news=[{**{k:x[k] for k in('u','t','c')},'h':wb(x['h'])} for x in sorted(NEWS,key=lambda x:x is not EN_)])
open(OUT+'/js/data.js','w').write('/* 交代時刻、日の出時刻、お知らせの一覧 */\nconst D='+json.dumps(D,ensure_ascii=False,separators=(',',':'))+';\n')
open(OUT+'/js/search-index.js','w').write('const IDX='+json.dumps(IDX,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')+';\n')
print(len(IDX),'pages')
