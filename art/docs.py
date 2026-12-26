# 封筒の中身（お知らせ・引継書のご案内・シール）。画像と印刷データの両方で同じ原稿を使う。寸法はmm
import segno,math,sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src'))
from conf import SITE  # サイトのアドレスは src/conf.py で決める
N='#1c3a6e';R='#c02c1a'
FD='file:///tmp/fonts/node_modules/@fontsource'
def mark(n=N,r=None):
    leaf=f'<path d="M0 0C5.400-5.250 5.400-13.100 0-17.500-5.400-13.100-5.400-5.250 0 0Z" fill="{n}"/>'
    return ''.join(f'<g transform="rotate({i*30} 32 32) translate(32 16) rotate(48)">{leaf}</g>' for i in range(12))+f'<circle cx="32" cy="32" r="9" fill="{r or n}"/>'
def msvg(w,n=N,r=None,u='px'): return f'<svg viewBox="0 0 64 64" style="width:{w}{u};height:{w}{u};flex:none">{mark(n,r)}</svg>'
def qr(path='',mm=26):
    q=segno.make(f'https://{SITE}/{path}',error='m',boost_error=False);m=[list(r) for r in q.matrix];k=len(m)
    d=''.join(f'M{x} {y}h1v1h-1z' for y,r in enumerate(m) for x,v in enumerate(r) if v)
    return f'<svg viewBox="-4 -4 {k+8} {k+8}" style="width:{mm}mm;height:{mm}mm;display:block;background:#fff" shape-rendering="crispEdges"><path d="{d}" fill="#111"/></svg>'
FONT=f'<link rel=stylesheet href="{FD}/biz-udpgothic/400.css"><link rel=stylesheet href="{FD}/biz-udpgothic/700.css"><link rel=stylesheet href="{FD}/biz-udpmincho/400.css">'
CSS=f'''*{{box-sizing:border-box;margin:0;padding:0}}body{{font-family:"BIZ UDPGothic";color:{N};-webkit-print-color-adjust:exact;print-color-adjust:exact}}.a{{position:absolute}}
.a4{{position:relative;width:210mm;height:297mm;background:#fff;color:#1f2127;overflow:hidden}}.mi{{font-family:"BIZ UDPMincho"}}
.seal{{display:inline-grid;grid-template-columns:1fr 1fr;direction:rtl;border:.7mm solid {R};color:{R};font:700 5.200mm/1.14 "BIZ UDPMincho";padding:.8mm 1mm;width:15.500mm;text-align:center;opacity:.9;transform:rotate(-3deg)}}
.gt td,.gt th{{border:.35mm solid #1f2127;padding:3.200mm 4mm;text-align:left;font-size:4.300mm;line-height:1.5}}.gt th{{width:34mm;font-weight:400;text-align:center;font-size:3.900mm}}.gt{{border-collapse:collapse;width:100%}}'''
SEAL='<span class="seal"><span>十<br>二<br>支</span><span>庁<br>之<br>印</span></span>'
AD_SAMPLE='<p style="font-size:4.400mm;line-height:1.7">令和九年一月一日　午前零時から先</p><p style="font-size:6mm;margin-top:3mm">2027年のご本人　様</p>'
AD_FORM='''<svg class="a" style="left:0;top:0;width:100mm;height:32mm" viewBox="0 0 100 32"><g stroke="#aab2c0" stroke-width=".2"><path d="M6 6.500H34M0 14.500H98M0 21.500H98M0 30.500H84"/></g><text x="0" y="5.800" font-size="4.600" fill="#1f2127" font-family="BIZ UDPGothic">〒</text><text x="88" y="29.800" font-size="5.600" fill="#1f2127" font-family="BIZ UDPMincho">様</text></svg>'''
# 宛名欄：窓（封筒の左から12.3～152.8mm、上から36～95.7mm）に、紙が封筒の中でどこへ動いても入る範囲＝左12.3～127.8mm、上36～74.7mm
AX,AY=22,41
def letter(ad): return f'''<div class="a4 mi"><div class="a" style="right:14mm;top:13mm;text-align:right;font-size:3.900mm;line-height:1.75">十二支引第12号<br>令和8年12月26日</div>
<div class="a" style="left:{AX}mm;top:{AY}mm;width:100mm;height:32mm">{ad}</div>
<div class="a" style="right:22mm;top:80mm;font-size:4.300mm">十二支庁長官<span class="a" style="right:-13.500mm;top:-7mm">{SEAL}</span></div>
<p class="a" style="left:0;right:0;top:109mm;text-align:center;font-size:5.800mm">年の干支の交代について（お知らせ）</p>
<div class="a" style="left:25mm;right:25mm;top:125mm;font-size:4.200mm;line-height:1.95"><p style="text-indent:1em">日頃から、暦の円滑な運用にご理解とご協力をいただき、厚くお礼申し上げます。</p><p style="text-indent:1em">このたび、年の干支を次のとおり交代しますので、お知らせします。お手続きは不要です。</p>
<p style="text-align:center;margin:5mm 0 4mm">記</p>{''.join(f'<p style="display:grid;grid-template-columns:44mm 1fr"><span>{a}</span><span>{b}</span></p>' for a,b in [('1　交代の日時','令和9年1月1日　午前0時'),('2　前任','午（うま）'),('3　後任','未（ひつじ）'),('4　必要なもの','なし')])}<p style="text-align:right;margin-top:3mm">以上</p></div>
<div class="a" style="left:25mm;right:25mm;top:238mm;border-top:.3mm solid #1f2127;padding-top:5mm;display:grid;grid-template-columns:1fr auto;gap:8mm;align-items:center;font-family:'BIZ UDPGothic'"><div style="font-size:3.700mm;line-height:1.8"><p>くわしい内容は、十二支庁のホームページをご覧ください。</p><p style="font-size:4.800mm;font-weight:700;margin:1mm 0">https://{SITE}</p><p>担当　交代部 引継課（電話の窓口は設けておりません）</p></div>{qr('',30)}</div></div>'''
def guide(): return f'''<div class="a4"><div style="background:{N};color:#fff;padding:15mm 18mm 13mm;font-weight:700;font-size:13mm;line-height:1.35">引継書を<br>作成しませんか</div><div style="padding:12mm 18mm;font-size:5.200mm;line-height:1.85"><p>今年の自分から、来年の自分へ。</p><p>完了した事項、未完了の事項、申し送りを、1枚にまとめます。</p>
<p style="font-size:4.300mm;margin:9mm 0 2.500mm;font-weight:700">記入例</p><table class="gt">{''.join(f'<tr><th>{a}</th><td style="font-weight:700;font-size:5mm">{b}</td></tr>' for a,b in [('完了した事項','大掃除（表面）'),('未完了の事項','大掃除（裏面）'),('申し送り','靴下は右の引き出し')])}</table>
<p style="font-size:4.300mm;margin-top:4mm">様式第1号　／　手数料 無料　／　所要時間 約3分</p></div>
<div class="a" style="left:18mm;right:18mm;bottom:20mm;border:.5mm solid {N};padding:7mm 9mm;display:grid;grid-template-columns:1fr auto;gap:8mm;align-items:center"><div><p style="font-size:5.200mm;font-weight:700;color:{N}">ホームページで作成できます</p><p style="font-size:4.300mm;margin-top:2mm">https://{SITE}/hikitsugi</p><div style="display:flex;align-items:center;gap:3mm;margin-top:7mm">{msvg(12,u='mm')}<div><p style="font-size:7mm;font-weight:700;line-height:1.05;letter-spacing:.04em;color:#1a1c22">十二支庁</p><p style="font-size:2.600mm;margin-top:.7mm;color:#3c4150">Earthly Branches Agency</p></div></div></div>{qr('hikitsugi',38)}</div></div>'''
def form():
    c=''.join(f'<td style="width:14.200mm;padding:0;border:.3mm solid #1f2127;text-align:center"><p style="border-bottom:.3mm solid #1f2127;font-size:4mm;line-height:7mm">{e}</p><p style="height:15mm"></p></td>' for e in '子丑寅卯辰巳午未申酉戌亥')
    box=lambda t,h,l:f'<tr><th style="height:{h}mm">{t}</th><td>{"".join(f"<p style=height:{(h-2)/l:.2f}mm;border-bottom:.2mm\\ dotted\\ #9aa3b3></p>" for _ in range(0))}</td></tr>'
    return f'''<div class="a4" style="padding:16mm 20mm"><p style="font-size:3.700mm">様式第1号（第5条関係）</p><p class="mi" style="text-align:center;font-size:12mm;letter-spacing:.7em;text-indent:.7em;margin:9mm 0 10mm">引継書</p>
<p style="text-align:right;font-size:4mm">令和　　　年　　　月　　　日</p><div style="display:grid;grid-template-columns:1fr 1fr;gap:10mm;margin:8mm 0 7mm;font-size:4.200mm"><p style="border-bottom:.3mm solid;padding-bottom:2mm">前任　2026年の</p><p style="border-bottom:.3mm solid;padding-bottom:2mm">後任　2027年の</p></div>
<table class="gt">{box('完了した事項',42,3)}{box('未完了の事項',42,3)}{box('申し送り',46,3)}</table><p style="font-size:3.800mm;margin:7mm 0 2mm">確認欄</p><table style="border-collapse:collapse;width:100%"><tr>{c}</tr></table>
<div style="display:flex;justify-content:space-between;align-items:center;margin-top:8mm"><p style="font-size:4.200mm">上記のとおり引き継ぎます。</p><div style="display:flex;align-items:center;gap:2.500mm">{msvg(10,u='mm')}<p style="font-size:6mm;font-weight:700;color:#1a1c22;letter-spacing:.04em">十二支庁</p></div></div></div>'''
def sticker(): return f'''<div style="width:86.400mm;height:50.800mm;background:{N};color:#fff;padding:6.500mm 7mm;position:relative"><p style="font-size:7.200mm;font-weight:700;letter-spacing:.08em;line-height:1.3">目隠しシール</p><p style="font-size:4.100mm;line-height:1.7;margin-top:2.500mm">今年の目標の上に貼って<br>ご使用ください。</p><p style="font-size:3.100mm;margin-top:3.500mm;opacity:.88">一度はがすと、目標が見えます。</p><span class="a" style="right:6mm;bottom:5.500mm">{msvg(11,'#fff',u='mm')}</span></div>'''
