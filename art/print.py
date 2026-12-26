# 封筒と中身の印刷データ（実寸PDF）。サイトには載せない
import re,os,shutil,zipfile,pymupdf
from playwright.sync_api import sync_playwright
import art,docs
from docs import N,R,CSS,FONT
OUT='/home/claude/junishicho/print/十二支庁_封筒一式_印刷用';shutil.rmtree('/home/claude/junishicho/print',ignore_errors=True);os.makedirs(OUT+'/印刷会社に頼む場合')
W,H,FL,TAB=235,120,42,18          # 仕上がり 235×120mm（洋長形3号と同じ大きさ）、ふた42mm、のりしろ18mm
S=W/art.W                         # 画面の絵（1840px）→ mm
TINT='#cfe2ea'
def clean(h):
    h=re.sub(r'<svg class="tx".*?</svg>','',h,flags=re.S).replace(art.seam,'')
    return re.sub(r'<div class="lt"></div>','',h)
f=clean(art.FRONT);a=f.index('<div class="a" style="left:96px;top:282px');b=f.index('<div class="a" style="left:104px;top:776px')
f=f[:a]+f[b:]
b_=clean(art.BACK)
a=b_.index('<svg class="a" style="inset:0"');b_=b_[:a]+b_[b_.index('</svg>',a)+6:]
a=b_.index('<div class="a" style="left:0;top:0;width:1840px;height:330px');b_=b_[:a]+'</div>'   # ふたと封のシールは別に描く
WX,WY,WW,WH=[v*S for v in(96,282,1100,468)];WR=30*S
def side(h): # 絵を実寸に縮めて置く
    h=re.sub(r'<div class="pap" style="width:\d+px;height:\d+px">',f'<div style="position:relative;width:{art.W}px;height:{art.H}px;color:{N}">',h,count=1)
    return f'<div style="width:{W}mm;height:{H}mm;overflow:hidden"><div style="transform:scale({S*96/25.4:.6f});transform-origin:0 0;width:{art.W}px">{h}</div></div>'
def html(size,body,extra=''): return f'<!DOCTYPE html><meta charset=utf-8>{FONT}<style>{CSS}@page{{size:{size};margin:0}}html,body{{background:#fff}}.pg{{position:relative;overflow:hidden;break-after:page}}.pg:last-child{{break-after:auto}}{extra}</style>{body}'
# ---- 展開図（A3縦） ----
def net(tint):
    x,y=31,34;X,yf,yb=x+W,y+FL,y+FL+H;ye=yb+H-2;i=186*S;g=TAB
    out=f'M{x+i+3} {y}H{X-i-3}Q{X-i} {y} {X-i+1.4} {y+2.8}L{X} {yf}L{X+g} {yf+9}V{yb-9}L{X} {yb}L{X-.6} {yb+1}V{ye}H{x+.6}V{yb+1}L{x} {yb}L{x-g} {yb-9}V{yf+9}L{x} {yf}L{x+i-1.4} {y+2.8}Q{x+i} {y} {x+i+3} {y}Z'
    win=f'<rect x="{x+WX}" y="{yf+WY}" width="{WW}" height="{WH}" rx="{WR}" fill="#fff" stroke="#333" stroke-width=".2"/>'
    t=lambda X_,Y_,s,z=3.2,an='middle',ro=0,c='#444':f'<text x="{X_}" y="{Y_}" font-size="{z}" text-anchor="{an}" fill="{c}" font-family="BIZ UDPGothic"{f" transform=\"rotate({ro} {X_} {Y_})\"" if ro else ""}>{s}</text>'
    base=f'<svg class="a" style="left:0;top:0;width:297mm;height:420mm" viewBox="0 0 297 420">'+(f'<path d="{out}" fill="{TINT}" stroke="{TINT}" stroke-width="6" stroke-linejoin="round"/>' if tint else '')+f'<path d="{out}" fill="none" stroke="#333" stroke-width=".2"/>{win}</svg>'
    top=f'<svg class="a" style="left:0;top:0;width:297mm;height:420mm" viewBox="0 0 297 420"><g stroke="#7a8597" stroke-width=".18" stroke-dasharray="2 1.500" fill="none"><path d="M{x} {yf}H{X}M{x} {yb}H{X}M{x} {yf}V{yb}M{X} {yf}V{yb}"/></g>'
    top+=t(x+WX+WW/2,yf+WY+WH/2-2,'窓：線の内側を切り抜き、裏から透明なシートを貼る',4.2)+t(x+WX+WW/2,yf+WY+WH/2+5,'（クリアファイルを切ったものなど）',3.2)
    top+=t(x-g/2+1,(yf+yb)/2,'のりしろ',3.6,ro=-90)+t(X+g/2-1,(yf+yb)/2,'のりしろ',3.6,ro=90)
    top+=t(148.5,14,'十二支庁 封筒 展開図（A3・実寸）'+('　白い紙に印刷する用' if tint else '　水色の紙に印刷する用'),5,c='#1f2127')+t(148.5,21.5,'実線＝切る　　点線＝山折り　　印刷は「実際のサイズ（100％）」で行ってください',3.6,c='#1f2127')
    top+=f'<path d="M31 {ye+14}H81M31 {ye+12}v4M81 {ye+12}v4" stroke="#333" stroke-width=".3" fill="none"/>'+t(56,ye+20.5,'この線が50mmなら実寸です',3.2)
    for k,sx in enumerate(['1　外側の実線と窓を切る','2　窓に、裏から透明なシートを貼る','3　左右ののりしろを後ろへ折る','4　下の面を後ろへ折り上げ、のりしろに貼る','5　中身を入れ、ふたを折って、封のシールで留める']): top+=t(108+(k//3)*84,ye+10+(k%3)*6.4,sx,3.5,'start',c='#1f2127')
    top+='</svg>'
    fr=f'<div class="a" style="left:{x}mm;top:{yf}mm">{side(f)}</div>';bk=f'<div class="a" style="left:{x}mm;top:{yb}mm;transform:rotate(180deg);transform-origin:50% 50%">{side(b_)}</div>'
    # 裏面は118mm。下端（折り目）をそろえるため、上端側を2mm切り落とす
    return f'<div class="pg" style="width:297mm;height:420mm">{base}{fr}{bk}{top}</div>'
FRM=lambda h,tint=TINT,fw='':f'<div class="pg" style="width:241mm;height:126mm;background:{tint}"><div class="a" style="left:3mm;top:3mm">{side(h)}</div>{fw}</div>'
winp=f'<svg class="a" style="left:3mm;top:3mm;width:{W}mm;height:{H}mm" viewBox="0 0 {W} {H}"><rect x="{WX}" y="{WY}" width="{WW}" height="{WH}" rx="{WR}" fill="#fff"/></svg>'
flap=f'<svg class="a" style="left:3mm;top:3mm;width:{W}mm;height:{FL}mm" viewBox="0 0 {W} {FL}"><path d="M0 0L{186*S} {FL}H{W-186*S}L{W} 0" fill="none" stroke="#9fb6c2" stroke-width=".2"/></svg>'
ST=''.join(f'<div class="a" style="left:{18.6+86.4*(k%2)}mm;top:{21.5+50.8*(k//2)}mm;outline:.1mm solid #aab2c0">{docs.sticker()}</div>' for k in range(10))
RS=''.join(f'<div class="a" style="left:{18.5+25.5*(k%7)}mm;top:{36+25.5*(k//7)}mm;width:20mm;height:20mm;border-radius:50%;background:{N};display:grid;place-items:center">{docs.msvg(14.8,"#f4ecd2",u="mm")}</div>' for k in range(56))
note=lambda s:f'<p class="a" style="left:0;right:0;top:9mm;text-align:center;font-size:3.500mm;color:#444">{s}</p>'
P=lambda h:f'<div class="pg" style="width:210mm;height:297mm">{h}</div>'
JOBS={'01_封筒_展開図_A3_白い紙用.pdf':html('297mm 420mm',net(True)),'02_封筒_展開図_A3_水色の紙用.pdf':html('297mm 420mm',net(False)),
'03_お知らせ_A4_宛名を入力できます.pdf':html('210mm 297mm',P(docs.letter(docs.AD_FORM))),'04_引継書のご案内_A4_両面.pdf':html('210mm 297mm',P(docs.guide())+P(docs.form())),
'05_目隠しシール_A4_10面.pdf':html('210mm 297mm',P(ST+note('A4ラベル用紙 10面（1面 86.4×50.8mm）にそのまま印刷できます。実際のサイズ（100％）で印刷してください。'))),
'06_封のシール_A4.pdf':html('210mm 297mm',P(RS+note('直径20mm。台紙つきのシール用紙に印刷し、丸く切ってください。封筒の見本では、ふたの中央に1枚貼っています。'))),
'印刷会社に頼む場合/封筒_オモテ_塗り足し3mm.pdf':html('241mm 126mm',FRM(f,fw=winp)),'印刷会社に頼む場合/封筒_ウラ_塗り足し3mm.pdf':html('241mm 126mm',FRM(b_,fw=flap))}
README=f'''十二支庁　封筒一式　印刷用データ

■ 先に確認すること
書類のQRコードとURLは https://{docs.SITE} になっています。
このアドレスを取得し、サイトを公開してから印刷してください。
（ほかの人が先に取得すると、QRコードが別のサイトにつながります）

■ 入っているもの（すべて実寸・RGB）
01 封筒 展開図 A3（白い紙用。水色の地色も印刷します）
02 封筒 展開図 A3（水色の紙用。文字と図だけを印刷します）
03 お知らせ A4（宛名を入力できます）
04 引継書のご案内 A4（2ページ目は手書き用の引継書。両面印刷がおすすめです）
05 目隠しシール A4（ラベル用紙10面、86.4×50.8mm）
06 封のシール A4（直径20mm）
印刷会社に頼む場合：封筒のオモテとウラ（235×120mm、塗り足し3mm）

■ 印刷のしかた
・倍率は「実際のサイズ」または「100％」にします。「用紙に合わせる」は使いません。
・封筒はA3で印刷します。家庭用プリンターがA4までの場合は、コンビニのA3印刷が使えます。
・封筒の用紙は、少し厚め（90～110kg）が折りやすく、しっかりします。

■ 宛名の入れ方（03 お知らせ）
・PDFを開き、郵便番号、住所（2行）、氏名の欄に入力してから印刷します。
・入力欄が出ないアプリでは、空欄のまま印刷して手で書いてください。
・「様」は印刷済みです。

■ 封筒の組み立て
1　外側の実線と、窓の線を切ります。
2　窓に、裏から透明なシート（クリアファイルを切ったものなど）を貼ります。
3　左右の「のりしろ」を後ろへ折ります。
4　下の面を後ろへ折り上げ、のりしろに貼ります。
5　中身を入れ、ふたを折って、封のシールで留めます。

■ 中身の入れ方
・03 お知らせは、宛名の面が外側に出るように三つ折り（99mmずつ）にします。
・宛名の面を窓側に向けて、いちばん手前に入れます。紙が中で動いても、宛名は窓から外れません。
・04と05は、その後ろに入れます。

■ 郵送する場合
・「翌年後納郵便」「年越書留」は飾りです。郵便料金の支払いにはならないため、切手を貼ってください。
　丸い印の上に貼ると、収まりよく見えます。
・厚みと重さで料金が変わります。窓口で確認するのが確実です。
・差出人が分かるように、ふたの裏などにご自身の住所と氏名を書いてください。
'''
if __name__=='__main__':
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']);g=b.new_page()
        for k,h in JOBS.items():
            open('/tmp/pr.html','w').write(h);g.goto('file:///tmp/pr.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(500);g.pdf(path=f'{OUT}/{k}',prefer_css_page_size=True,print_background=True)
        b.close()
    # 宛名の入力欄
    fn=f'{OUT}/03_お知らせ_A4_宛名を入力できます.pdf';d=pymupdf.open(fn);pg=d[0];mm=72/25.4
    for nm,lb,x,y,w,h,z in [('postal','郵便番号',6.5,.8,29,5.6,12),('address1','住所1',0,8,98,6.4,12),('address2','住所2',0,15,98,6.4,12),('name','氏名',0,23,85,7.4,16)]:
        w_=pymupdf.Widget();w_.field_name=nm;w_.field_label=lb;w_.field_type=pymupdf.PDF_WIDGET_TYPE_TEXT;w_.rect=pymupdf.Rect((docs.AX+x)*mm,(docs.AY+y)*mm,(docs.AX+x+w)*mm,(docs.AY+y+h)*mm);w_.text_font='Helv';w_.text_fontsize=z;w_.border_width=0;pg.add_widget(w_)
    d.need_appearances(True);d.save(fn+'.t',garbage=3,deflate=True);d.close();os.replace(fn+'.t',fn)
    open(f'{OUT}/00_はじめにお読みください.txt','w',encoding='utf-8-sig',newline='\r\n').write(README)
    z=zipfile.ZipFile('/home/claude/junishicho/print/十二支庁_封筒一式_印刷用.zip','w',zipfile.ZIP_DEFLATED)
    for r_,_,fs in os.walk(OUT):
        for x in sorted(fs): q=os.path.join(r_,x);z.write(q,os.path.relpath(q,os.path.dirname(OUT)))
    z.close();print('zip',os.path.getsize(z.filename)//1024,'KB')
