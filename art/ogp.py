# 共有したときに出る画像（1200×630）と、ホーム画面用のアイコンを作る。src/gen.py を先に実行しておく
import os,json,re,html,sys
from playwright.sync_api import sync_playwright
from PIL import Image
import art
from art import HEAD,FRONT,SUN,BON,CATB,ban,ttl,tex,W,H,N,R,msvg
I='file://'+os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','dist','img');OUT='../dist/img/ogp/';os.makedirs(OUT,exist_ok=True)
# 注連縄の帯。1200pxに6つ入る
band=lambda h:f'<div class="a" style="left:0;right:0;top:0;height:{h}px;background:{N}"></div><div class="a" style="left:0;right:0;top:0;height:62px;background:url({I}/shime.svg) 0 0/200px auto repeat-x"></div>'
def logo(s,c='#1a1c22',e='#3c4150',n=N): return f'<div style="display:flex;align-items:center;gap:{s*.2:.0f}px">{msvg(s,n,n)}<div><p style="font-size:{s*.6:.0f}px;font-weight:700;line-height:1.05;color:{c};letter-spacing:.04em;white-space:nowrap">十二支庁</p><p style="font-size:{s*.222:.0f}px;color:{e};margin-top:{s*.05:.0f}px;white-space:nowrap">Earthly Branches Agency</p></div></div>'
HOME=ban('background:#fff',f'''{band(92)}<div class="a" style="left:0;right:0;top:182px;display:grid;justify-items:center">{logo(196)}</div>
<p class="a" style="left:0;right:0;bottom:0;height:128px;background:{N};color:#fff;font-weight:700;font-size:40px;text-align:center;line-height:126px;letter-spacing:.02em">年の干支の交代は、1月1日午前0時です。</p>''')
def face(x,k,lab,name,yr): return f'<div class="a" style="left:{x}px;top:176px;width:290px;text-align:center"><div style="height:290px;border:6px solid {N};background:{"#f1e4d0" if k=="uma" else "#dfe7f3"};overflow:hidden"><img src="{I}/{k}.svg" style="width:100%;height:100%;display:block"></div><p style="font-size:38px;font-weight:700;color:#1a1c22;margin-top:16px;white-space:nowrap">{name}</p></div><p class="a" style="left:{x}px;top:176px;background:{N};color:#fff;font-weight:700;font-size:30px;line-height:56px;width:64px;text-align:center">{lab}</p>'
KOU=ban('background:#fff',f'''{band(92)}<div class="a" style="left:64px;top:186px"><p style="font-size:32px;font-weight:700;color:#3b3e48">令和9年1月1日 午前0時</p><p style="font-size:78px;font-weight:700;color:{N};line-height:1.3;margin-top:6px">長官の<br>交代</p></div>
{face(494,'uma','旧','午（うま）','')}{face(866,'hitsuji','新','未（ひつじ）','')}<svg class="a" style="left:793px;top:290px" width="64" height="64" viewBox="0 0 64 64"><path d="M6 24h28V8l26 24-26 24V40H6z" fill="{R}"/></svg><div class="a" style="left:64px;bottom:44px">{logo(76)}</div>''')
FUTO=ban('background:linear-gradient(160deg,#e9e6df,#d3cec3)',f'''{tex('p9',1200,630,31,.20).replace('class="tx"','class="a" style="inset:0;mix-blend-mode:multiply"')}<div class="a shd" style="left:44px;top:32px;transform:scale({1112/W:.5f});transform-origin:0 0">{FRONT}</div>''')
row=lambda a,b:f'<tr><th>{a}</th><td>{b}</td></tr>'
HIKI=ban(f'background:{N}',f'''<style>.hk{{width:100%;border-collapse:collapse;margin-top:22px}}.hk th,.hk td{{border:2px solid #1f2127;padding:15px 14px;font-size:25px;text-align:left;color:#1f2127;line-height:1.4}}.hk th{{width:128px;font-weight:400;font-size:22px;text-align:center}}</style>
{ttl('2026年の自分から、2027年の自分へ','引継書を<br>作成しませんか',s=70,s2=30,y=92)}<p class="a" style="left:64px;top:356px;font-size:27px;line-height:1.7;color:#d5def0">完了した事項と未完了の事項を、<br>1枚にまとめます。約3分です。</p><div class="a" style="left:64px;bottom:44px">{logo(76,'#fff','#d5def0','#fff')}</div>
<div class="a shd" style="left:664px;top:62px;transform:rotate(3deg)"><div style="width:476px;height:640px;background:#fff;padding:34px 34px"><p style="display:flex;justify-content:space-between;font-size:17px;color:#1f2127"><span>様式第1号</span><span>令和8年12月</span></p><p class="m" style="font-size:44px;letter-spacing:.4em;text-indent:.4em;text-align:center;color:#1f2127;margin-top:16px">引継書</p><table class="hk">{row('完了','大掃除（表面）')}{row('未完了','大掃除（裏面）')}{row('申し送り','靴下は右の引き出し')}</table><div style="display:flex;justify-content:space-between;align-items:center;margin-top:34px"><p style="font-size:21px;color:#1f2127;line-height:1.7">上記のとおり、<br>引き継ぎます。</p><p style="border:4px solid {R};border-radius:50%;width:104px;height:104px;color:{R};font-weight:700;font-size:25px;line-height:1.2;display:grid;place-items:center;text-align:center;transform:rotate(-9deg)" class="m">引継<br>確認</p></div></div></div>''')
def news(x):
    t=html.unescape(re.sub('<[^>]+>','',x['h']));s=72 if len(t)<=20 else 64;y,m,d=x['ymd'];c=R if x['c']=='重要' else N
    return ban('background:#fff',f'''{band(92)}<p class="a" style="left:64px;top:168px;display:flex;gap:26px;align-items:center;font-size:30px;color:#3b3e48"><span style="background:{c};color:#fff;font-weight:700;padding:8px 24px;line-height:1.4">{x['c']}</span>{y}年{m}月{d}日</p>
<h1 class="a" style="left:64px;right:64px;top:240px;height:236px;display:flex;align-items:center;font-size:{s}px;font-weight:700;line-height:1.36;color:#1a1c22;word-break:keep-all;overflow-wrap:break-word"><span style="text-wrap:balance">{x['h']}</span></h1>
<div class="a" style="left:0;right:0;bottom:0;height:128px;border-top:3px solid #c5ccda;padding:0 64px;display:flex;align-items:center;justify-content:space-between">{logo(76)}<p style="font-size:26px;color:#3b3e48">十二支発第{x['no']}号</p></div>''')
ICON=f'<div id="o" style="width:720px;height:720px;background:#fff;display:grid;place-items:center">{msvg(580)}</div>'
JOBS={'home.png':HOME,'koutai.png':KOU,'futo.jpg':FUTO,'hikitsugi.jpg':HIKI,'hinode.jpg':SUN,'bonno.jpg':BON,'saiyo.jpg':CATB,'../icon-180.png':ICON,**{x['id']+'.png':news(x) for x in json.load(open('news.json'))}}
if __name__=='__main__':
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']);g=b.new_page(viewport={'width':1300,'height':760})
        for k in sys.argv[1:] or JOBS:
            open('/tmp/ogp.html','w').write(HEAD+JOBS[k]);g.goto('file:///tmp/ogp.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(250)
            over=g.evaluate("[...document.querySelectorAll('h1 span')].some(e=>e.offsetHeight>236||e.scrollWidth>1072)")
            g.locator('#o').screenshot(path='/tmp/o.png');im=Image.open('/tmp/o.png').convert('RGB')
            if 'icon' in k: im.resize((180,180),Image.LANCZOS).save(OUT+k)
            elif k.endswith('png'): im.quantize(128,dither=Image.Dither.NONE).save(OUT+k)
            else: im.save(OUT+k,quality=88,progressive=True)
            print(k,im.size,os.path.getsize(OUT+k)//1024,'KB','はみ出し' if over else '')
        b.close()
