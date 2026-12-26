# 時刻の計算（世界の交代・初日の出・煩悩の番号）。ページ、CSV、JavaScript の共通の元データ
import math,datetime as dt
from zoneinfo import ZoneInfo
C='''東アジア|東京|日本|Asia/Tokyo|35.7|139.7
東アジア|札幌|日本|Asia/Tokyo|43.1|141.4
東アジア|大阪|日本|Asia/Tokyo|34.7|135.5
東アジア|福岡|日本|Asia/Tokyo|33.6|130.4
東アジア|那覇|日本|Asia/Tokyo|26.2|127.7
東アジア|北京|中国|Asia/Shanghai|39.9|116.4|2月6日
東アジア|上海|中国|Asia/Shanghai|31.2|121.5|2月6日
東アジア|台北|台湾|Asia/Taipei|25|121.5|2月6日
東アジア|香港|香港|Asia/Hong_Kong|22.3|114.2|2月6日
東アジア|ソウル|韓国|Asia/Seoul|37.6|127|2月7日
東南アジア|ハノイ|ベトナム|Asia/Ho_Chi_Minh|21|105.8|2月6日
東南アジア|マニラ|フィリピン|Asia/Manila|14.6|121
東南アジア|クアラルンプール|マレーシア|Asia/Kuala_Lumpur|3.1|101.7
東南アジア|シンガポール|シンガポール|Asia/Singapore|1.35|103.8
東南アジア|バンコク|タイ|Asia/Bangkok|13.8|100.5
東南アジア|ジャカルタ|インドネシア|Asia/Jakarta|-6.2|106.8
東南アジア|ヤンゴン|ミャンマー|Asia/Yangon|16.8|96.2
南・中央アジア|ダッカ|バングラデシュ|Asia/Dhaka|23.8|90.4
南・中央アジア|カトマンズ|ネパール|Asia/Kathmandu|27.7|85.3
南・中央アジア|デリー|インド|Asia/Kolkata|28.6|77.2
南・中央アジア|コロンボ|スリランカ|Asia/Colombo|6.9|79.9
南・中央アジア|カラチ|パキスタン|Asia/Karachi|24.9|67
南・中央アジア|マレ|モルディブ|Indian/Maldives|4.2|73.5
南・中央アジア|タシケント|ウズベキスタン|Asia/Tashkent|41.3|69.2
南・中央アジア|カブール|アフガニスタン|Asia/Kabul|34.5|69.2
中東|ドバイ|アラブ首長国連邦|Asia/Dubai|25.2|55.3
中東|テヘラン|イラン|Asia/Tehran|35.7|51.4
中東|リヤド|サウジアラビア|Asia/Riyadh|24.7|46.7
ヨーロッパ|モスクワ|ロシア|Europe/Moscow|55.8|37.6
ヨーロッパ|イスタンブール|トルコ|Europe/Istanbul|41|29
ヨーロッパ|アテネ|ギリシャ|Europe/Athens|38|23.7
ヨーロッパ|キーウ|ウクライナ|Europe/Kyiv|50.5|30.5
ヨーロッパ|ヘルシンキ|フィンランド|Europe/Helsinki|60.2|24.9
ヨーロッパ|ストックホルム|スウェーデン|Europe/Stockholm|59.3|18.1
ヨーロッパ|ワルシャワ|ポーランド|Europe/Warsaw|52.2|21
ヨーロッパ|ベルリン|ドイツ|Europe/Berlin|52.5|13.4
ヨーロッパ|ローマ|イタリア|Europe/Rome|41.9|12.5
ヨーロッパ|パリ|フランス|Europe/Paris|48.9|2.35
ヨーロッパ|マドリード|スペイン|Europe/Madrid|40.4|-3.7
ヨーロッパ|ロンドン|イギリス|Europe/London|51.5|-0.1
ヨーロッパ|ダブリン|アイルランド|Europe/Dublin|53.3|-6.3
ヨーロッパ|リスボン|ポルトガル|Europe/Lisbon|38.7|-9.1
ヨーロッパ|レイキャビク|アイスランド|Atlantic/Reykjavik|64.1|-21.9
アフリカ|ポートルイス|モーリシャス|Indian/Mauritius|-20.2|57.5
アフリカ|ナイロビ|ケニア|Africa/Nairobi|-1.3|36.8
アフリカ|アディスアベバ|エチオピア|Africa/Addis_Ababa|9|38.7
アフリカ|カイロ|エジプト|Africa/Cairo|30|31.2
アフリカ|ケープタウン|南アフリカ|Africa/Johannesburg|-33.9|18.4
アフリカ|ラゴス|ナイジェリア|Africa/Lagos|6.5|3.4
アフリカ|ダカール|セネガル|Africa/Dakar|14.7|-17.5
アフリカ|プライア|カーボベルデ|Atlantic/Cape_Verde|14.9|-23.5
北アメリカ|ヌーク|グリーンランド|America/Nuuk|64.2|-51.7
北アメリカ|セントジョンズ|カナダ|America/St_Johns|47.6|-52.7
北アメリカ|ハリファックス|カナダ|America/Halifax|44.6|-63.6
北アメリカ|トロント|カナダ|America/Toronto|43.7|-79.4
北アメリカ|ニューヨーク|アメリカ|America/New_York|40.7|-74
北アメリカ|シカゴ|アメリカ|America/Chicago|41.9|-87.6
北アメリカ|デンバー|アメリカ|America/Denver|39.7|-105
北アメリカ|フェニックス|アメリカ|America/Phoenix|33.4|-112.1
北アメリカ|ロサンゼルス|アメリカ|America/Los_Angeles|34|-118.2
北アメリカ|アンカレジ|アメリカ|America/Anchorage|61.2|-149.9
中南アメリカ|サンパウロ|ブラジル|America/Sao_Paulo|-23.6|-46.6
中南アメリカ|ブエノスアイレス|アルゼンチン|America/Argentina/Buenos_Aires|-34.6|-58.4
中南アメリカ|サンティアゴ|チリ|America/Santiago|-33.4|-70.7
中南アメリカ|ラパス|ボリビア|America/La_Paz|-16.5|-68.1
中南アメリカ|リマ|ペルー|America/Lima|-12|-77
中南アメリカ|ボゴタ|コロンビア|America/Bogota|4.7|-74.1
中南アメリカ|メキシコシティ|メキシコ|America/Mexico_City|19.4|-99.1
太平洋・オセアニア|キリスィマスィ島|キリバス|Pacific/Kiritimati|1.9|-157.4
太平洋・オセアニア|チャタム諸島|ニュージーランド|Pacific/Chatham|-44|-176.5
太平洋・オセアニア|オークランド|ニュージーランド|Pacific/Auckland|-36.8|174.8
太平洋・オセアニア|アピア|サモア|Pacific/Apia|-13.8|-171.8
太平洋・オセアニア|ヌクアロファ|トンガ|Pacific/Tongatapu|-21.1|-175.2
太平洋・オセアニア|スバ|フィジー|Pacific/Fiji|-18.1|178.4
太平洋・オセアニア|フナフティ|ツバル|Pacific/Funafuti|-8.5|179.2
太平洋・オセアニア|ホニアラ|ソロモン諸島|Pacific/Guadalcanal|-9.4|160
太平洋・オセアニア|シドニー|オーストラリア|Australia/Sydney|-33.9|151.2
太平洋・オセアニア|ブリスベン|オーストラリア|Australia/Brisbane|-27.5|153
太平洋・オセアニア|アデレード|オーストラリア|Australia/Adelaide|-34.9|138.6
太平洋・オセアニア|ダーウィン|オーストラリア|Australia/Darwin|-12.5|130.8
太平洋・オセアニア|パース|オーストラリア|Australia/Perth|-32|115.9
太平洋・オセアニア|ポートモレスビー|パプアニューギニア|Pacific/Port_Moresby|-9.4|147.2
太平洋・オセアニア|グアム|グアム|Pacific/Guam|13.5|144.8
太平洋・オセアニア|ホノルル|アメリカ|Pacific/Honolulu|21.3|-157.9
太平洋・オセアニア|マルキーズ諸島|フランス領ポリネシア|Pacific/Marquesas|-9|-140
太平洋・オセアニア|パゴパゴ|アメリカ領サモア|Pacific/Pago_Pago|-14.3|-170.7'''
UTC=dt.timezone.utc;JST=ZoneInfo('Asia/Tokyo')
CITY=[]
for l in C.split('\n'):
    p=l.split('|');z=ZoneInfo(p[3]);t=dt.datetime(2027,1,1,tzinfo=z)
    off=t.utcoffset().total_seconds()/3600
    CITY.append(dict(r=p[0],n=p[1],c=p[2],off=off,la=float(p[4]),lo=float(p[5]),late=p[6] if len(p)>6 else '',t=int(t.timestamp()*1000)))
ORDER=sorted(CITY,key=lambda c:c['t'])
def jhm(ms):
    d=dt.datetime.fromtimestamp(ms/1000,JST);return f'{d.hour}:{d.minute:02d}'
def jmd(ms):
    d=dt.datetime.fromtimestamp(ms/1000,JST);return f'{d.month}月{d.day}日'
def offs(o):
    m=round(abs(o)*60);return ('+' if o>=0 else '−')+f'{m//60}:{m%60:02d}'
# 日の出（標高0m、地平大気差とふところを国立天文台の定義に合わせた近似計算）
R=math.pi/180;sin=lambda x:math.sin(x*R);cos=lambda x:math.cos(x*R);tan=lambda x:math.tan(x*R)
NOON=dt.datetime(2027,1,1,tzinfo=UTC).timestamp()*1000
def sun(ms):
    t=(ms/864e5+2440587.5-2451545)/36525;L=280.46646+t*36000.76983;M=357.52911+t*35999.05029;e=.016708634
    l=L+1.914602*sin(M)+.019993*sin(2*M)-.00569;ep=23.4365;d=math.asin(sin(ep)*sin(l))/R;y=tan(ep/2)**2
    return d,4/R*(y*sin(2*L)-2*e*sin(M)+4*e*y*sin(M)*cos(2*L)-.5*y*y*sin(4*L)-1.25*e*e*sin(2*M))
def rise(la,lo,alt=0):
    t=NOON-3*36e5
    for _ in range(4):
        d,E=sun(t);H=math.acos(cos(90.8546+.0353333*math.sqrt(alt))/(cos(la)*cos(d))-tan(la)*tan(d))/R
        t=NOON+(720-4*(lo+H)-E)*6e4
    return round(t/6e4)*60000
def azi(la,t):
    d,_=sun(t);return math.acos((sin(d)-sin(la)*cos(90.853))/(cos(la)*sin(90.853)))/R
P='北海道|札幌|43.06|141.35 青森県|青森|40.82|140.74 岩手県|盛岡|39.70|141.15 宮城県|仙台|38.27|140.87 秋田県|秋田|39.72|140.10 山形県|山形|38.24|140.36 福島県|福島|37.75|140.47 茨城県|水戸|36.34|140.45 栃木県|宇都宮|36.57|139.88 群馬県|前橋|36.39|139.06 埼玉県|さいたま|35.86|139.65 千葉県|千葉|35.60|140.12 東京都|東京|35.6581|139.7414 神奈川県|横浜|35.45|139.64 新潟県|新潟|37.90|139.02 富山県|富山|36.70|137.21 石川県|金沢|36.59|136.63 福井県|福井|36.07|136.22 山梨県|甲府|35.66|138.57 長野県|長野|36.65|138.18 岐阜県|岐阜|35.39|136.72 静岡県|静岡|34.98|138.38 愛知県|名古屋|35.18|136.91 三重県|津|34.73|136.51 滋賀県|大津|35.00|135.87 京都府|京都|35.02|135.76 大阪府|大阪|34.69|135.52 兵庫県|神戸|34.69|135.18 奈良県|奈良|34.69|135.83 和歌山県|和歌山|34.23|135.17 鳥取県|鳥取|35.50|134.24 島根県|松江|35.47|133.05 岡山県|岡山|34.66|133.93 広島県|広島|34.40|132.46 山口県|山口|34.19|131.47 徳島県|徳島|34.07|134.56 香川県|高松|34.34|134.04 愛媛県|松山|33.84|132.77 高知県|高知|33.56|133.53 福岡県|福岡|33.61|130.42 佐賀県|佐賀|33.25|130.30 長崎県|長崎|32.74|129.87 熊本県|熊本|32.79|130.74 大分県|大分|33.24|131.61 宮崎県|宮崎|31.91|131.42 鹿児島県|鹿児島|31.56|130.56 沖縄県|那覇|26.21|127.68'
PREF=[]
for x in P.split(' '):
    k,n,la,lo=x.split('|');t=rise(float(la),float(lo));PREF.append(dict(k=k,n=n,la=float(la),lo=float(lo),t=t,a=round(azi(float(la),t),1)))
S='南鳥島|24.29|153.98|0|国内で最初 父島|27.09|142.19|0|小笠原諸島 富士山頂|35.36|138.73|3776|標高3,776m 犬吠埼|35.707|140.869|0|千葉県銚子市 納沙布岬|43.385|145.817|0|北海道根室市 東京|35.6581|139.7414|0| 仙台|38.27|140.87|0| 名古屋|35.18|136.91|0| 大阪|34.69|135.52|0| 札幌|43.06|141.35|0| 広島|34.40|132.46|0| 那覇|26.21|127.68|0| 福岡|33.61|130.42|0| 与那国島|24.45|122.94|0|国内で最後'
STN=sorted([dict(n=a[0],la=float(a[1]),lo=float(a[2]),note=a[4],t=rise(float(a[1]),float(a[2]),float(a[3]))) for a in (x.split('|') for x in S.split(' '))],key=lambda s:s['t'])
ROOT=[('眼','見る'),('耳','聞く'),('鼻','かぐ'),('舌','味わう'),('身','触れる'),('意','思う')];FE='好悪平';PU='染浄';TM=['過去','現在','未来']
BONNO=[(r*18+a*6+b*3+t+1,ROOT[r][0],FE[a],PU[b],TM[t]) for r in range(6) for a in range(3) for b in range(2) for t in range(3)]
def bell(n): m=22*60+12+n;return f'{m//60%24}:{m%60:02d}'
def lonlat(la,lo):
    r=(90-la)/150*300;a=180-lo;return round(r*sin(a),1),round(-r*cos(a),1)
if __name__=='__main__':
    print(len(CITY),len({c['off'] for c in CITY}),jhm(ORDER[0]['t']),jhm(ORDER[-1]['t']),[ (c['n'],offs(c['off']),jhm(c['t'])) for c in ORDER[:3]+ORDER[-3:]])
    print([(s['n'],jhm(s['t'])) for s in STN]);print(min(PREF,key=lambda p:p['t'])['n'],max(PREF,key=lambda p:p['t'])['n'],{p['n']:jhm(p['t']) for p in PREF if p['n'] in('水戸','千葉','東京','名古屋','福岡','長崎','那覇','札幌')})
    from collections import Counter;print(Counter(dt.datetime.fromtimestamp(c['t']/1000,JST).hour for c in CITY if not c['late']));print(Counter(c['r'] for c in CITY),sum(1 for c in CITY if c['late']))
