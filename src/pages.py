# ---------------- ホーム ----------------
def stn_row(i,link=False):
    s=STN[i];nm=f'<button type="button">{s["n"]}</button>' if not link else s['n']
    return f'<tr data-stn="{i}"><td class="num">{jhm(s["t"])}</td><th>{nm}'+(f'<small>{s["note"]}</small>' if s['note'] and not link else '')+'</th><td><span class="st ok">予定どおり</span></td></tr>'
pick=[i for i,s in enumerate(STN) if s['n'] in('南鳥島','犬吠埼','東京','名古屋','大阪','札幌','福岡','与那国島')]
FAQ=[('干支の交代',[
('手続きをしないと、干支は交代しませんか。','交代します。手続きをした場合も、しなかった場合も、結果は同じです。'),
('ひつじですか。ヤギですか。','日本にはひつじが着任します。ベトナムにはヤギが着任します。中国語の「羊」は両方を指すため、現地の判断に委ねています。'),
('午はこのあと、どこへ行きますか。','次に年の干支を担当するのは2038年です。それまでは、午の刻と南の方角を引き続き担当します。'),
('十二支の順番を変えることはできますか。','できません。順番は、到着順の記録に基づいて決定しています。到着の状況に関する再調査も行っていません。'),
('旧暦の地域はどうなりますか。','中国、台湾、香港、ベトナムは2027年2月6日、韓国は2月7日に交代するものとして扱っています。それまでは午が続投します。')]),
('引継書と煩悩',[
('引継書は必ず作成しなければなりませんか。','任意です。ただし、来年の自分は、今年の自分が何をどこに置いたかを知りません。'),
('煩悩は何件まで提出できますか。','件数に制限はありません。控えは、新しいものから8件まで端末に保存されます。'),
('同じ煩悩を出したら、同じ番号になりました。','同じ内容の煩悩には、同じ番号を発行しています。ほかの方と同じ番号になった場合は、同じことで悩んでいます。'),
('提出した番号の鐘が、もう鳴り終わっていました。','翌年へ繰り越します。1年間、大切に保管してください。'),
('煩悩を取り下げたいのですが。','控えは処理状況のページから削除できます。煩悩そのものは、ご自身で取り下げてください。')]),
('初日の出',[
('曇っていて見えませんでした。振替はありますか。','振替はありません。初日の出は雨天決行のため、雲の上で予定どおり行っています。翌朝も、ほぼ同じ時刻に、同じ方角から日が昇ります。'),
('もう少し遅い時刻に変更できませんか。','できません。時刻は、地点ごとに決まっています。国内で最も遅い地点は、与那国島の7時32分です。')]),
('その他',[
('猫の採用予定はありますか。','現在はありません。詳しくは、採用情報をご覧ください。'),
('窓口に直接伺ってもよいですか。','所在地は暦の上です。暦をお持ちの方は、いつでもお越しいただけます。'),
('入力した内容は、どこかに送られますか。','送られません。引継書と煩悩は、この端末にだけ保存されます。')])]
def faqs(q): return ''.join(f'<details class="q"><summary>{a}</summary><p>{b}</p></details>' for a,b in q)
BNR=[('hinode.html','banner-hinode','令和9年の初日の出は、雨天決行です','国内で最初は南鳥島の5時27分、最後は与那国島の7時32分です。','令和9年1月1日、初日の出は雨天決行です。最初は南鳥島5時27分、最後は与那国島7時32分。海から昇る朝日の絵。'),('bonno.html','banner-bonno','煩悩の提出はお早めに','12月31日22時13分から、番号順に鐘で処理します。','煩悩の提出はお早めに。12月31日22時13分から処理。梵鐘の絵。'),('saiyo.html','banner-saiyo','令和9年度 十二支採用情報','現在、募集は行っていません。','十二支採用情報。現在、募集はありません。応募書類の上に猫が座っている絵。')]
home=f'''<section class="hero"><div class="w">
<div><h1 id="home-h">年の干支の交代は、1月1日午前0時です。</h1><p class="l" id="home-s">午（うま）から未（ひつじ）へ、業務を引き継ぎます。引継書の作成と、煩悩の提出を受け付けています。</p><p class="cnt"><span id="cd-l">日本の交代まで</span><b class="num" id="cd">&nbsp;</b></p><p class="btns"><a class="btn" href="koutai.html">世界の交代の状況を見る</a></p></div>
<a class="kv" href="{ENV}"><img src="img/futo-front.webp" width="1600" height="880" alt="十二支庁の水色の封筒。「年の干支の交代に関する大切なお知らせです。落ち着いて開封してください。」と書かれている。"><span>十二支庁からの大切なお知らせ</span></a></div></section>
<div class="w">
<section class="hsec"><div class="imp"><h2>重要なお知らせ</h2><ul><li><a href="{ENV}">「大切なお知らせ」の封筒をお届けしています</a></li><li><a href="{CHUI}">十二支庁を名乗るメールや電話にご注意ください</a><p>当庁が、住所、電話番号、写真、金銭をお尋ねすることはありません。</p></li></ul></div></section>
<section class="hsec"><ul class="three proc"><li><a href="hikitsugi.html"><b>引継書を作成する</b><span>今年の自分から、来年の自分へ。約3分</span></a></li><li><a href="bonno.html"><b>煩悩を提出する</b><span>整理番号を発行し、鐘で処理します。約1分</span></a></li><li><a href="hinode.html"><b>初日の出の時刻を調べる</b><span>47都道府県の時刻と、雲の見込み</span></a></li></ul></section>
<div class="two"><section class="hsec"><h2>お知らせ・発表 <a href="news.html">一覧を見る</a></h2><ul class="news" id="home-news"></ul></section>
<section class="hsec"><h2>目的から探す</h2><ul class="lst"><li><a href="hikitsugi.html">来年の自分に伝えておきたい</a></li><li><a href="bonno.html">煩悩がある</a></li><li><a href="kane.html">提出した煩悩の処理状況を知りたい</a></li><li><a href="hinode.html">初日の出を見に行く</a></li><li><a href="henko.html">この12年間で変わったことを知りたい</a></li><li><a href="saiyo.html">十二支になりたい</a></li></ul></section></div>
<section class="hsec"><h2>トピックス</h2><ul class="three tpc">{''.join(f'<li><a href="{u}"><img src="img/{i}.webp" width="900" height="472" loading="lazy" alt="{al}"><b>{h}</b></a><p>{p}</p></li>' for u,i,h,p,al in BNR)}</ul></section>
<section class="hsec"><h2>年越しの業務日程</h2><div class="three days">
<div data-day="12月31日"><h3>12月31日（木）</h3><p class="s">交代日</p><dl><div><dt>19:00</dt><dd>世界の交代を開始（キリスィマスィ島）</dd></div><div><dt>22:13</dt><dd>煩悩の処理を開始</dd></div><div><dt>23:59</dt><dd>第107号を処理</dd></div></dl></div>
<div data-day="1月1日"><h3>1月1日（金）</h3><p class="s">元日</p><dl><div><dt>0:00</dt><dd>長官の交代。第108号を処理</dd></div><div><dt>5:27</dt><dd>国内最初の日の出（南鳥島）</dd></div><div><dt>7:32</dt><dd>国内最後の日の出（与那国島）</dd></div><div><dt>20:00</dt><dd>世界の交代を完了（パゴパゴ）</dd></div></dl></div>
<div data-day="1月7日"><h3>1月7日（木）</h3><p class="s">窓口最終日</p><dl><div><dt>終日</dt><dd>門松の撤去</dd></div><div><dt>18:00</dt><dd>本年の窓口を終了</dd></div></dl></div></div><p class="s" style="margin-top:10px">時刻は日本時間です。</p></section>
<div class="two"><section class="hsec"><h2>初日の出の実施状況 <a href="hinode.html">全地点を見る</a></h2><div class="tb"><table id="home-sun" class="sun"><colgroup><col style="width:22%"><col style="width:36%"><col style="width:42%"></colgroup><thead><tr><th>時刻</th><th>地点</th><th>状況</th></tr></thead><tbody>{''.join(stn_row(i,True) for i in pick)}</tbody></table></div><p class="s" id="wx" style="margin-top:8px"></p></section>
<section class="hsec"><h2>長官の交代</h2><div class="chief"><div><img src="img/uma.svg" alt="午の肖像"><p><b>午（うま）</b><span class="a-uma">現長官</span><span class="a-mi">前長官</span><br>2026年を担当</p></div><div><img src="img/hitsuji.svg" alt="未の肖像"><p><b>未（ひつじ）</b><span class="a-uma">次期長官</span><span class="a-mi">現長官</span><br>2027年を担当</p></div></div><p style="margin-top:14px"><a href="about.html#aisatsu">長官あいさつを読む</a></p><p class="s" style="margin-top:14px"><b>煩悩の処理</b>　<span id="home-b"></span> <a href="kane.html">処理状況</a></p></section></div>
<section class="hsec"><h2>よくある質問 <a href="faq.html">一覧を見る</a></h2>{faqs([FAQ[0][1][0],FAQ[0][1][1],FAQ[1][1][2],FAQ[2][1][0]])}</section>
</div>'''
shell('index.html','ホーム',home,('data',),desc='午から未への年の干支の交代、引継書の作成、煩悩の提出、各地の初日の出の時刻をご案内します。')

# ---------------- 世界の交代 ----------------
regs=[];[regs.append(c['r']) for c in CITY if c['r'] not in regs]
idx={id(c):i for i,c in enumerate(CITY)}
rows=''.join(f'<tr data-i="{idx[id(c)]}" data-r="{c["r"]}"><td class="num nb">{jmd(c["t"]) if not c["late"] else c["late"]}<br><b>{jhm(c["t"]) if not c["late"] else "旧暦"}</b></td><th>{c["n"]}<small>{c["c"]}</small></th><td class="num nb">{offs(c["off"])}</td><td><span class="st ok">予定</span></td></tr>' for c in sorted(CITY,key=lambda c:(bool(c['late']),c['late'],c['t'])))
page('koutai.html',f'年の干支は、各地の1月1日午前0時に交代します。{N}都市の状況をお知らせします。',HIKI,f'''
<section id="genzai"><h2>現在の状況</h2><div class="dialw"><svg id="dial" viewBox="-352 -352 704 704" role="img" aria-label="北極の真上から見た世界地図。真夜中の針が時計回りに進み、通過した地域が朱色になる。"></svg><div>
<p class="s">交代した都市</p><p class="big1 num" style="margin-top:0"><span id="nDone">0</span> / {N}</p>
<label for="city" style="font-weight:700;display:block;margin-top:14px">都市の交代時刻を調べる<select id="city">{''.join(f'<option value="{i}">{c["n"]}（{c["c"]}）</option>' for i,c in enumerate(CITY))}</select></label><p id="cityOut" class="out"></p></div></div>
<div class="note s"><p>北極の真上から見た地球です。未の針は真夜中の位置を示し、子の方角から時計回りに進みます。針が通過した地域から、朱色（未の担当）に変わります。</p><p>地図の色分けは経度による目安です。都市の印は、各地の時刻で判定しています。</p></div></section>
<section id="ichiran"><h2>都市別の交代時刻</h2><label for="reg" style="font-weight:700">地域で絞り込む<select id="reg" style="max-width:20em"><option value="">すべての地域</option>{''.join(f'<option>{r}</option>' for r in regs)}</select></label>
<div class="tb" style="margin-top:16px"><table id="ct"><thead><tr><th>日本時間</th><th>都市</th><th>時差</th><th>状況</th></tr></thead><tbody>{rows}</tbody></table></div><p class="s" style="margin-top:8px">時差は協定世界時（UTC）との差です。2027年1月1日時点の値を使用しています。</p></section>
<section id="kyureki"><h2>旧暦の地域の取扱い</h2><p>中国、台湾、香港、ベトナム、韓国の{NL}都市は、旧暦の元日に交代するものとして扱っています。2027年の旧暦の元日は2月6日（韓国は2月7日）です。</p><p>この期間は、日本では未、これらの地域では午が担当する二重体制になります。両者は毎日連絡を取り合っています。多くの場合、午から先に連絡があります。</p></section>
<section id="houhou"><h2>交代の方法</h2><ol class="n"><li>前任者は、1月1日午前0時の10秒前までに起立する。</li><li>後任者は、前任者の右側に立つ。</li><li>午前0時に、双方が会釈する。</li><li>後任者が着席する。椅子の高さは、着席後に調整する。</li></ol></section>''',
('hinode.html','kitei.html','junishi.html','data.html'),('data','map-world'),(('genzai','現在の状況'),('ichiran','都市別の交代時刻'),('kyureki','旧暦の地域の取扱い'),('houhou','交代の方法')))

# ---------------- 初日の出 ----------------
page('hinode.html','令和9年1月1日の初日の出は、雨天決行です。お住まいの地域の時刻と、各地の実施状況をご案内します。',HINO,f'''
<section id="chiten"><h2>お住まいの地域の時刻</h2><div class="mapw"><div><label for="pref" style="font-weight:700">都道府県庁所在地を選択<select id="pref">{''.join(f'<option value="{i}"{" selected" if p["n"]=="東京" else ""}>{p["k"]}（{p["n"]}）</option>' for i,p in enumerate(PREF))}</select></label><p class="big1 num" id="pt"></p><p id="pi"></p>
<div class="note s"><p>標高0mで、地平線まで見通せる場合の時刻です。東南東に山や建物がある場所では、これより遅くなります。</p></div></div>
<svg id="jp" viewBox="0 0 430 450" role="img" aria-label="日本地図。初日の出の線が、南東から北西へ斜めに進む。"></svg></div></section>
<section id="jokyo"><h2>各地の実施状況</h2><p>地点を選ぶと、その時刻に日が当たっている範囲を地図に表示します。</p><div class="tb" style="margin-top:14px"><table id="board" class="sun"><colgroup><col style="width:22%"><col style="width:36%"><col style="width:42%"></colgroup><thead><tr><th>時刻</th><th>地点</th><th>状況</th></tr></thead><tbody>{''.join(stn_row(i) for i in range(len(STN)))}</tbody></table></div><p class="s" id="wx" style="margin-top:8px"></p></section>
<section id="hantei"><h2>状況の表示について</h2><p>日の出ごろの低い雲の量をもとに、次のとおり表示します。</p>{tbl(['表示','低い雲の量','説明'],[('予定どおり','0～44％','地上からご覧いただける見込みです。'),('雲の切れ間から','45～79％','雲が途切れるまで、しばらくお待ちください。'),('雲の上で実施','80％以上','地上からは見えない見込みです。日の出は、雲の上で予定どおり行います。'),('雲の上で実施済み','80％以上','ご覧になれなかった方にも、日は昇っています。')])}</section>
<section id="tokucho"><h2>時刻の特徴</h2><p>北海道の納沙布岬は本土の最東端ですが、初日の出は千葉県の犬吠埼が3分早くなります。冬は太陽が真東より南寄りから昇り、日の出の線が日本列島に対して斜めに進むためです。</p><p>富士山頂は、標高により地平線の先まで見通せるため、平地より早い6時42分に日の出を迎えます。</p></section>
<section id="anzen"><h2>ご覧になる方へ</h2><ul class="d"><li>太陽を直接見続けないでください。</li><li>国内で最初に日が昇る南鳥島には、一般の方は立ち入れません。</li><li>日の出の前後は1日のうちで特に冷え込みます。防寒着を用意してください。</li><li>日の出前は足元が暗いため、明かりを用意してください。</li><li>到着が日の出の後になった場合も、その日の太陽は夕方までご利用いただけます。</li></ul></section>
<section id="zenken"><h2>都道府県別の時刻</h2><details class="q"><summary>47都道府県の一覧を表示する</summary>{tbl(['都道府県','地点','日の出','方位角'],[(p['k'],p['n'],jhm(p['t']),f'{p["a"]}度') for p in PREF])}</details><p class="s" style="margin-top:10px">当庁で計算した値です。国立天文台の公表値と1分程度異なる場合があります。同じデータを<a href="data.html#opendata">CSV形式</a>でも公開しています。</p></section>''',
('koutai.html','data.html','faq.html','kitei.html'),('data','map-jp'),(('chiten','お住まいの地域の時刻'),('jokyo','各地の実施状況'),('hantei','状況の表示について'),('tokucho','時刻の特徴'),('anzen','ご覧になる方へ'),('zenken','都道府県別の時刻')))

# ---------------- 手続き ----------------
def pr(u,h,p,*d): return f'<div class="pr"><h3><a href="{u}">{h}</a></h3><p>{p}</p><dl>'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in d)+'</dl></div>'
page('tetsuzuki.html','年の干支の交代にあたり、必要な手続きはありません。次の手続きは、ご希望の方だけご利用ください。',SOMU,f'''
<section id="ichiran"><h2>手続き一覧</h2>
{pr('hikitsugi.html','引継書を作成する','今年の自分から来年の自分へ、完了した事項、未完了の事項、申し送りを引き継ぎます。',('対象','引き継ぐことがある方'),('所要時間','約3分'),('手数料','無料'),('受付状況','<span data-uke></span>'))}
{pr('bonno.html','煩悩を提出する','提出された煩悩を分類し、整理番号を発行します。12月31日の夜に、鐘で処理します。',('対象','煩悩のある方'),('所要時間','約1分'),('手数料','無料'),('受付状況','<span data-uke></span>'))}
{pr('kane.html','煩悩の処理状況を確認する','現在処理中の番号と、提出した煩悩の状況を確認できます。鐘の音もお聞きいただけます。',('対象','どなたでも'),('所要時間','約1分'),('手数料','無料'),('利用時間','随時'))}
{pr('hinode.html','初日の出の時刻を調べる','都道府県を選ぶと、日の出の時刻と方角を表示します。',('対象','起きられる方'),('所要時間','約1分'),('手数料','無料'),('利用時間','随時'))}</section>
<section id="nagare"><h2>煩悩の提出から処理まで</h2><ol class="stp"><li><b>受付</b><p>受付課が受付票を発行します。提出の理由はお尋ねしません。</p></li><li><b>分類</b><p>六根、好悪、染浄、時期により、108種類に分類します。</p></li><li><b>整理番号の発行</b><p>番号は、鐘の順番と同じです。</p></li><li><b>処理</b><p>12月31日22時13分から、鐘楼課が1分に1件ずつ鐘をつきます。</p></li><li><b>完了</b><p>処理済みの煩悩は返却しません。再発した場合は、改めて提出してください。</p></li></ol></section>
<section id="fuyo"><h2>届け出が不要なもの</h2><p>次の場合、手続きは必要ありません。</p>{dl(('年男・年女になる','生年月日により自動的に該当します。2027年は未年生まれの方が対象です。'),('年越しの瞬間に寝ている','起きている方と同じように年が変わります。'),('今年の目標が未達成','引継書の「未完了の事項」に記入できます。記入しなくても、来年の自分は把握しています。'),('自分の干支を忘れた','<a href="junishi.html">十二支の紹介</a>に、担当年の一覧があります。'),('年賀状をまだ書いていない','当庁の所管ではありませんが、お気持ちはお察しします。'))}</section>''',
('hikitsugi.html','bonno.html','kane.html','faq.html'),toc=(('ichiran','手続き一覧'),('nagare','煩悩の提出から処理まで'),('fuyo','届け出が不要なもの')))

# ---------------- 引継書 ----------------
def fld(i,l,tag,h='',req=False): return f'<div><label class="t" for="{i}">{l}<span class="{"rq" if req else "op"}">{"必須" if req else "任意"}</span>{f"<span class=h>{h}</span>" if h else ""}</label>{tag}</div>'
page('hikitsugi.html','2026年の自分から2027年の自分への引継書（様式第1号）を作成します。',HIKI,f'''
<div class="form2"><form class="f" id="hf">
{fld('h-name','氏名','<input type="text" id="h-name" maxlength="12" autocomplete="off">','ニックネームでも構いません。12文字まで')}
{fld('h-done','完了した事項','<textarea id="h-done" rows="2" maxlength="60"></textarea>','60文字まで')}
{fld('h-todo','未完了の事項','<textarea id="h-todo" rows="2" maxlength="60"></textarea>','60文字まで。多い場合は、代表的なものを記入してください。')}
{fld('h-note','申し送り','<textarea id="h-note" rows="2" maxlength="60"></textarea>','来年の自分が読みます。60文字まで')}
<fieldset><legend>用紙</legend><div class="rd"><label><input type="radio" name="pp" id="pp-0" value="0" checked>白（正本）</label><label><input type="radio" name="pp" id="pp-1" value="1">桃（控え）</label><label><input type="radio" name="pp" id="pp-2" value="2">黄（提出用）</label></div></fieldset>
<div><p class="btns" style="margin-top:0"><button class="btn" id="save" type="button">画像を保存する</button><button class="btn sub" id="copy" type="button">投稿文をコピー</button></p><p class="msg s" id="hmsg" role="status"></p><p class="s"><button class="lk" id="clr" type="button">入力内容を消去する</button></p></div>
</form><div><canvas id="doc" width="1080" height="1440" role="img" aria-label="引継書の仕上がり見本"></canvas></div></div>
<section id="chui"><h2>作成にあたっての注意</h2><ul class="d"><li>空欄のまま作成すると、記入例が印字されます。</li><li>確認欄の未の印は、1月1日午前0時を過ぎてからこのページを開くと押されます。それより前に作成した場合は「着任前」と表示されます。</li><li>入力内容は送信されません。この端末にだけ保存されます。</li><li>引き継いだ事項を来年の自分が実施することは、保証していません。</li></ul></section>
<section id="rei"><h2>記入例</h2>{tbl(['記入欄','良い例','避けたい例'],[('完了した事項','大掃除（見えるところ）','いろいろやった'),('未完了の事項','積んである本の3冊目','全部'),('申し送り','靴下は右の引き出しにある','頑張れ')])}</section>''',
('henko.html','tetsuzuki.html','kitei.html','faq.html'),toc=(('hf','引継書の作成'),('chui','作成にあたっての注意'),('rei','記入例')))

# ---------------- 煩悩 ----------------
page('bonno.html','煩悩（様式第2号）を提出すると、1から108までの整理番号を発行します。',UKE,f'''
<form class="f" id="bf" style="max-width:640px">
{fld('b-text','煩悩の内容','<input type="text" id="b-text" maxlength="30" autocomplete="off" required placeholder="例：もう一口だけ食べたい">','1件ずつ記入してください。30文字まで',True)}
<fieldset><legend>煩悩の時期</legend><div class="rd"><label><input type="radio" name="bt" id="bt-0" value="0">過去</label><label><input type="radio" name="bt" id="bt-1" value="1" checked>現在</label><label><input type="radio" name="bt" id="bt-2" value="2">未来</label></div></fieldset>
<div><p class="er" id="b-err" role="alert"></p><button class="btn" id="b-go" type="submit">提出する</button><p class="s" style="margin-top:12px">内容は送信されません。この端末の中で分類し、保存します。</p></div></form>
<div class="rc" id="rcpt" hidden><span class="hk" aria-hidden="true">煩悩部<br>受付</span><h2 id="r-h" tabindex="-1">煩悩受付票</h2><p class="no num"><small>整理番号</small><span id="r-n"></span></p><dl class="dl" id="r-d"></dl><p class="btns"><a class="btn sub" href="kane.html">処理状況を確認する</a></p></div>
<section id="bunrui"><h2>分類の方法</h2><p>煩悩は、次の4項目の組み合わせで108種類に分類します。同じ内容の煩悩には、同じ番号を発行します。</p>{tbl(['項目','区分','数'],[('六根','眼、耳、鼻、舌、身、意','6'),('受け止め方','好（好ましい）、悪（好ましくない）、平（中立）','3'),('性質','染（けがれている）、浄（きれい）','2'),('時期','過去、現在、未来','3')])}<p style="margin-top:14px">6×3×2×3＝108です。108の由来には、ほかにも諸説があります。</p></section>
<section id="dekinai"><h2>お取り扱いできないもの</h2><ul class="d"><li>他人の煩悩の代理提出</li><li>「煩悩をなくしたい」という煩悩（処理すると矛盾が生じるため）</li><li>2件以上を1件にまとめたもの</li></ul></section>''',
('kane.html','tetsuzuki.html','faq.html','kitei.html'),toc=(('bf','煩悩の提出'),('bunrui','分類の方法'),('dekinai','お取り扱いできないもの')))
page('kane.html','12月31日22時13分から、1分に1件ずつ鐘をつきます。第108号は、1月1日午前0時に処理します。',SHO,f'''
<section id="ima"><h2>現在の処理状況</h2><div class="kn"><svg id="beads" viewBox="-200 -200 400 400" role="img" aria-label="108個の数珠玉で示した、煩悩の処理状況"></svg><div>{dl(('状況','<b id="b-now"></b>'),('次に処理する番号','<span class="num" id="b-next"></span>'),('残り','<span class="num" id="b-left"></span>'))}<p class="btns"><button class="btn" id="snd" type="button" aria-pressed="false">鐘の音を出す</button></p><p class="s" style="margin-top:10px">鐘は、お使いの端末の時計に合わせて鳴ります。</p></div></div></section>
<section id="teishutsu"><h2>提出した煩悩</h2><p class="s" style="margin-bottom:12px">この端末から提出した煩悩を表示しています。数珠玉の大きいものが、提出した番号です。</p><div id="mine"></div></section>
<section id="hyo"><h2>番号別の分類と処理時刻</h2><details class="q"><summary>第1号から第108号までの一覧を表示する</summary>{tbl(['番号','六根','受け止め方','性質','時期','処理時刻'],[(n,r,a,b,t,bell(n)) for n,r,a,b,t in BONNO],id='cls')}</details></section>''',
('bonno.html','tetsuzuki.html','data.html','koutai.html'),toc=(('ima','現在の処理状況'),('teishutsu','提出した煩悩'),('hyo','番号別の分類と処理時刻')))

# ---------------- お知らせ一覧 ----------------
page('news.html','十二支庁からのお知らせと発表を、新しい順に掲載しています。',SOMU,f'''<label for="cat" style="font-weight:700;display:block;margin-bottom:28px">分類で絞り込む<select id="cat" style="max-width:16em"><option value="">すべて</option>{''.join(f'<option>{c}</option>' for c in ['重要','人事','庁務','交代','煩悩','日の出'])}</select></label><div id="newslist"></div>''',('index.html','koutai.html','kane.html','hinode.html'),search='お知らせ・発表の一覧')

# ---------------- 十二支庁について ----------------
page('about.html','十二支庁は、年の干支の交代と、これに関する引き継ぎ、煩悩の処理、初日の出の実施などの事務を所管する機関です。',SOMU,f'''
<section id="gaiyo"><h2>概要</h2>{dl(('名称','十二支庁'),('英語名',f'{EN}（略称 {ABBR}）'),('長官','十二支のうち、その年の干支を担当する者'),('所在地','暦の上'),('任務','年の干支の交代を、毎年1月1日午前0時に、遅れなく行うこと'),('定員','十二支 12名、一般職員 108名'),('組織','1官房3部8課'),('対象都市',f'{len(CITY)}都市（うち旧暦の地域{NL}都市）'),('窓口開設期間','12月26日から1月7日まで'))}</section>
<section id="aisatsu"><h2>長官あいさつ</h2>
<div class="a-uma"><div class="gr"><img class="por" src="img/uma.svg" alt="長官 午の肖像"><div><p>2026年の干支を担当しました、長官の午です。</p><p>この1年は、とても早く過ぎました。走っていたためです。途中で振り返る時間は少なかったのですが、振り返ってみると、皆さまはだいたいついてきていました。</p><p>年内に終わらなかったことは、無理に終わらせる必要はありません。引継書に書いて、来年の自分に渡してください。私もそうします。</p><p>1月1日からは、未が担当します。私より歩くのは遅いのですが、道に迷ったところを見たことがありません。</p><p class="sg">十二支庁長官　午</p></div></div><h3>略歴</h3>{dl(('読み','うま'),('在任','2026年1月1日から12月31日まで'),('前回の在任','2014年'),('技能','長距離の移動、立ったままの休憩'),('苦手','待つこと、細い通路'))}</div>
<div class="a-mi"><div class="gr"><img class="por" src="img/hitsuji.svg" alt="長官 未の肖像"><div><p>明けましておめでとうございます。1月1日付で長官に着任しました、未です。</p><p>前回の勤務は2015年でした。12年の間に、元号と、お札の顔と、いくつかの駅が変わっていました。執務室の椅子は、そのままでした。</p><p>今年は、急がずに進めます。立ち止まっているように見えるときは、草を食べているか、考えているかのどちらかです。いずれも業務です。</p><p>昨年から持ち越したものがある方も、ゆっくり片付けてください。1年は、毎年だいたい365日あります。</p><p class="sg">十二支庁長官　未</p></div></div><h3>略歴</h3>{dl(('読み','ひつじ'),('在任','2027年1月1日から12月31日まで'),('前回の在任','2015年'),('技能','うなずき、集団行動、保温'),('苦手','急な進路変更、乾燥機'))}</div></section>
<section id="shosho"><h2>所掌事務</h2><p>十二支庁は、次の事務を所掌しています。</p><ol class="n"><li>年の干支の交代の実施に関すること。</li><li>引継書の様式に関すること。</li><li>煩悩の受付、分類、処理に関すること。</li><li>鐘の管理と、鐘をつく間隔の維持に関すること。</li><li>初日の出の実施と、予定時刻の公表に関すること。</li><li>十二支の順番に関する問い合わせに、変更できない旨を回答すること。</li></ol></section>
<section id="soshiki"><h2>組織</h2><p>1官房3部8課、108名の体制です。大晦日の夜は、全職員が鐘楼課の業務を応援します。</p><div class="org"><span class="top">長官</span><ul>
<li><h3>長官官房（24名）</h3><ul><li><b>総務課</b><span>庶務、広報、猫からの問い合わせへの対応</span></li><li><b>人事課</b><span>年1回の人事異動、健康診断</span></li></ul></li>
<li><h3>交代部（30名）</h3><ul><li><b>引継課</b><span>引継書の様式の管理、交代への立ち会い</span></li><li><b>暦課</b><span>時差の確認、うるう年の対応、旧暦の地域との連絡</span></li></ul></li>
<li><h3>煩悩部（36名）</h3><ul><li><b>受付課</b><span>煩悩の受付と分類。提出の理由は尋ねない</span></li><li><b>鐘楼課</b><span>鐘の管理、処理の実施、耳栓の配布</span></li></ul></li>
<li><h3>観測部（18名）</h3><ul><li><b>日の出課</b><span>初日の出の実施、予定時刻の公表</span></li><li><b>雲量課</b><span>雲の監視。雲への働きかけは行わない</span></li></ul></li></ul></div></section>
<section id="enkaku"><h2>沿革</h2><p>十二支と暦に関する主な出来事と、当庁の歩みです。</p><div style="margin-top:14px">{dl(('紀元前','中国で、十二支が日付や時刻、方角を表すために使われる。後に、覚えやすいように動物が当てはめられたとされる。'),('553年','「日本書紀」に、百済に暦博士の派遣や暦本の送付を求めた記事が現れる。日本の記録で最初の暦の記事とされる。'),('604年','日本で暦の使用が始まったと伝えられる。'),('1872年','明治政府が太陽暦の採用を布告する。12月3日を翌年1月1日とすることになり、準備期間は1か月足らずだった。'),('1949年','お年玉付き年賀はがきの発行が始まる。年の干支の知名度が、毎年12月に高まるようになる。'),('2026年','本サイトを開設し、引継書と煩悩の受付を始める。'))}</div></section>
<section id="nenkan"><h2>年間業務</h2><ul class="mon"><li><b>1月</b>年の干支の交代。長官の椅子の高さの調整。</li><li><b>2月</b>旧暦の地域の交代。前長官の帰任。</li><li><b>3月</b>年度末。当庁の年度は12月末のため、特になし。</li><li><b>4月</b>時差の変更の確認。</li><li><b>5月</b>鐘の点検。</li><li><b>6月</b>1年の半分が過ぎたことの確認。</li><li><b>7月</b>年賀はがきの図柄に関する問い合わせへの回答。</li><li><b>8月</b>長官の夏毛への切り替え（年による）。</li><li><b>9月</b>翌年の初日の出の時刻の計算。</li><li><b>10月</b>次期長官への連絡。12年ぶりのため、早めに行う。</li><li><b>11月</b>108件の処理の予行演習。鐘は鳴らさない。</li><li><b>12月</b>窓口の開設。引き継ぎ。煩悩の処理。</li></ul></section>
<section id="kaigai"><h2>海外の類似制度</h2><p>十二支は各地で使われており、担当者が日本と異なる場合があります。</p>{tbl(['国・地域','日本と異なる担当者'],[('中国','亥は豚'),('韓国','亥は豚'),('ベトナム','丑は水牛、卯は猫、未はヤギ、亥は豚'),('タイ','辰はナーガ（大蛇の神）、亥は豚')])}<p style="margin-top:14px">日本の亥（いのしし）は、国際会議で豚と同席することが多く、双方とも慣れています。</p></section>''',
('junishi.html','kitei.html','saiyo.html','data.html'),toc=(('gaiyo','概要'),('aisatsu','長官あいさつ'),('shosho','所掌事務'),('soshiki','組織'),('enkaku','沿革'),('nenkan','年間業務'),('kaigai','海外の類似制度')))

# ---------------- 十二支 ----------------
JN=[('ne','子','ね','ねずみ','23時から1時','北',2020,'「子午線」の名称に、午と連名で使用されています。到着順の記録では1位ですが、当日の移動手段については回答を控えています。','暗所での作業、書類の間の通行'),
('ushi','丑','うし','牛','1時から3時','北北東',2021,'「丑三つ時」を担当しています。到着順の記録では2位です。背中に誰かが乗っていた件については、気にしていないとのことです。','早めの出発、長時間の検討'),
('tora','寅','とら','虎','3時から5時','東北東',2022,'早朝を担当しています。窓口に座ると来庁者が減るため、主に奥の席で勤務しています。','決断、静かな移動'),
('u','卯','う','うさぎ','5時から7時','東',2023,'初日の出の時間帯を担当しています。小さな声の問い合わせにも対応できます。','聞き取り、上方向への移動'),
('tatsu','辰','たつ','竜','7時から9時','東南東',2024,'十二支で最も身長があります。在任中は庁舎の天井を高くしています。','高所での業務、天候の相談'),
('mi','巳','み','へび','9時から11時','南南東',2025,'握手の代わりに会釈で対応します。退任時に抜け殻を残すため、縁起物として財布に入る大きさに整理しています。','狭い場所の点検、脱皮'),
('uma','午','うま','馬','11時から13時','南',2026,'「午前」「午後」「正午」の表記に、名前を使用しています。1日に2回、必ず名前を見る職員です。','長距離の移動、立ったままの休憩'),
('hitsuji','未','ひつじ','ひつじ','13時から15時','南南西',2015,'昼食後の時間帯を担当しています。睡蓮の仲間のヒツジグサは、未の刻のころに花が咲くことが名前の由来とされます。','うなずき、集団行動、保温'),
('saru','申','さる','猿','15時から17時','西南西',2016,'書類の受け渡しが早く、棚の上の資料も脚立なしで取り出します。戌とは席を離しています。','両手両足での作業、模倣'),
('tori','酉','とり','鶏','17時から19時','西',2017,'11月の「酉の市」で知られています。始業の合図を担当していますが、時刻が早すぎるとの指摘があります。','起床、発声'),
('inu','戌','いぬ','犬','19時から21時','西北西',2018,'来庁者の評価が最も高い職員です。安産を願う「戌の日」も担当しています。申とは席を離しています。','案内、待機、再会の喜び'),
('i','亥','い','いのしし','21時から23時','北北西',2019,'「亥の子」の日は、こたつを出す目安とされてきました。廊下の角にはクッションを設置しています。','直進')]
def jn(x):
    k,c,y,a,h,d,l,t,s=x;nx=l+12
    now1='<span class="now1 a-uma">現長官</span><span class="now1 a-mi" style="background:#555b68">前長官</span>' if k=='uma' else '<span class="now1 a-uma" style="background:#1c3a6e">次期長官</span><span class="now1 a-mi">現長官</span>' if k=='hitsuji' else ''
    yr=f'{l}年、{nx}年' if k!='hitsuji' else '2015年、2027年'
    return f'<li id="{k}"><div class="hd1"><img src="img/{k}.svg" alt="{c}の肖像"><div><h2>{c}（{y}）</h2><p class="s">{a}</p>{now1}</div></div><div class="bd">{dl(("担当年",yr),("担当時刻",h),("担当方角",d),("技能",s))}<p>{t}</p></div></li>'
page('junishi.html','十二支は、年のほかに、時刻と方角も担当しています。年を担当しない11年間も、毎日勤務しています。',JINJI,'<ul class="jn">'+''.join(map(jn,JN))+'</ul>',('about.html','saiyo.html','data.html','kitei.html'),toc=tuple((x[0],f'{x[1]}（{x[2]}）') for x in JN))

# ---------------- 規程・告示 ----------------
law=[('第1章　総則',[('目的','第1条　この規程は、年の干支の交代に関し必要な事項を定め、もって新しい年の始まりに支障が生じないようにすることを目的とする。',()),('定員','第2条　年の干支を担当する者は、十二支とし、その定員は12とする。',()),('順序','第3条　担当の順序は、子、丑、寅、卯、辰、巳、午、未、申、酉、戌、亥とし、亥の次は子とする。',('2　前項の順序は、到着順の記録による。記録に対する異議の申立ては、受理しない。',)),('任期','第4条　任期は1年とし、再任を妨げない。ただし、再任は、退任後11年を経過した後でなければならない。',())]),
('第2章　引き継ぎ',[('引継書','第5条　前任者は、引継書（様式第1号）を作成し、後任者に交付するものとする。',('2　十二支以外の者は、前項の例により、今年の自分から来年の自分への引継書を作成することができる。',)),('交代の時刻','第6条　交代は、各地の1月1日午前0時に行う。ただし、旧暦による地域については、旧暦の元日とする。',()),('立ち会い','第7条　前任者は、後任者の着席を確認するまで、執務室を離れてはならない。',('2　後任者が寝過ごした場合は、前任者が起こすものとする。',))]),
('第3章　煩悩',[('提出','第8条　煩悩を有する者は、これを様式第2号により提出することができる。',()),('処理','第9条　提出された煩悩は、12月31日22時13分から、1分に1件の割合で、鐘により処理する。',('2　処理する件数は108件とし、うち1件は新年に処理する。',)),('繰越し','第10条　処理の時刻を過ぎて提出された煩悩は、翌年に繰り越す。この場合において、利息は付さない。',())]),
('第4章　雑則',[('初日の出','第11条　初日の出は、所定の時刻に実施する。雲、霧その他の理由により見えない場合であっても、実施したものとみなす。',()),('猫','第12条　猫の取扱いについては、なお従前の例による。',())])]
page('kitei.html','年の干支の交代に関する規程と、これに基づく告示を掲載しています。',SOMU,f'''
<section id="kokuji"><h2>告示</h2><div class="a-uma"><div class="note"><p>令和9年の干支は、1月1日午前0時に告示します。告示の後、このページに全文を掲載します。</p></div></div>
<div class="a-mi"><div class="koku" tabindex="0" role="group" aria-label="十二支庁告示第一号"><p>十二支庁告示第一号</p><p>　年の干支の交代に関する規程第三条の規定に基づき、令和九年の干支を次のとおり告示する。</p><p>　　令和九年一月一日</p><p class="e">十二支庁長官　　未　　</p><p>&nbsp;</p><p>　　丁未（ひのとひつじ）</p></div></div></section>
<section id="kitei"><h2>規程</h2><div class="law"><p class="t" style="padding:0;text-indent:0">年の干支の交代に関する規程</p>{''.join(f'<h2>{c}</h2>'+''.join(f'<p class="cap">（{a}）</p><p>{b}</p>'+''.join(f'<p>{z}</p>' for z in d) for a,b,d in r) for c,r in law)}<h2>附則</h2><p style="padding-left:0;text-indent:0">　この規程は、公布の日から施行し、十二支が到着した日から適用する。</p></div></section>
<section id="yoshiki"><h2>様式</h2>{tbl(['番号','名称','根拠'],[('第1号','<a href="hikitsugi.html">引継書</a>','第5条'),('第2号','<a href="bonno.html">煩悩提出書</a>','第8条'),('第3号','様式を追加するための様式','なし（検討中）')])}</section>''',
('about.html','hikitsugi.html','bonno.html','saiyo.html'),toc=(('kokuji','告示'),('kitei','規程'),('yoshiki','様式')))

# ---------------- 統計・資料 ----------------
from collections import Counter
def wcsv(fn,head,rows):
    with open(f'{OUT}/data/{fn}','w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f);w.writerow(head);w.writerows(rows)
    return len(rows)
def dts(ms): return dt.datetime.fromtimestamp(ms/1000,JST).strftime('%Y-%m-%d %H:%M')
n1=wcsv('koutai-2027.csv',['地域','都市','国・地域','UTCとの時差','緯度','経度','交代日時（日本時間）','備考'],[(c['r'],c['n'],c['c'],offs(c['off']).replace('−','-'),c['la'],c['lo'],dts(c['t']) if not c['late'] else '',f'旧暦の地域。{c["late"]}に交代' if c['late'] else '') for c in sorted(CITY,key=lambda c:(bool(c['late']),c['t']))])
n2=wcsv('hatsuhinode-2027.csv',['都道府県','地点','緯度','経度','日の出（日本時間）','方位角（度）'],[(p['k'],p['n'],p['la'],p['lo'],jhm(p['t']),p['a']) for p in PREF])
n3=wcsv('bonno-108.csv',['番号','六根','受け止め方','性質','時期','処理時刻'],[(*x,bell(x[0])) for x in BONNO])
JS=[(2015,'乙未','未','毛（枕ひとつ分）','特になし。穏やかな1年だった。'),(2016,'丙申','申','バナナの皮1点','床で発見したため、直ちに回収した。'),(2017,'丁酉','酉','羽根3点','始業の合図が早すぎるとの指摘が14件あった。'),(2018,'戊戌','戌','なし','持ち込んだ棒は、本人がすべて持ち帰った。'),(2019,'己亥','亥','なし','廊下の角で2件の接触。クッションを設置した。'),(2020,'庚子','子','チーズ1点','書類の角に欠けが見られる。'),(2021,'辛丑','丑','干し草1束','会議1回あたりの時間が過去最長となった。'),(2022,'壬寅','寅','なし','来庁者の待ち時間が過去最短となった。来庁者の減少による。'),(2023,'癸卯','卯','にんじん2本','聞き漏らしは0件だった。'),(2024,'甲辰','辰','うろこ1枚','庁舎の天井を1回修繕した。'),(2025,'乙巳','巳','抜け殻1点','縁起物として、総務課が保管している。'),(2026,'丙午','午','蹄鉄4点','廊下を走らないよう、2回注意した。')]
dy=lambda y:366 if y%4==0 else 365
n4=wcsv('chokan-2015-2026.csv',['年','干支','長官','在任日数','遅刻','遺失物','特記事項'],[(y,k,c,dy(y),0,g,t) for y,k,c,g,t in JS])
n5=wcsv('junishi-tanto.csv',['十二支','読み','動物','担当時刻','担当方角','直近の担当年（2026年まで）','次の担当年'],[(c,y,a,h,d,l,l+12) for _,c,y,a,h,d,l,_,_ in JN])
hrs=Counter(int((c['t']-J_(2026,12,31,19))//36e5) for c in CITY if not c['late']);mx=max(hrs.values());hh=[(19+i)%24 for i in range(26)];mxh=[hh[i] for i in range(26) if hrs.get(i,0)==mx]
rg=Counter(c['r'] for c in CITY).most_common()
bars='<ul class="vb" role="img" aria-label="時間帯別の交代都市数">'+''.join(f'<li><span>{hrs.get(i,0) if hrs.get(i,0)==mx else ""}</span><i style="height:{hrs.get(i,0)/mx*88:.0f}%"></i></li>' for i in range(26))+'</ul><ul class="vx" aria-hidden="true">'+''.join(f'<li>{hh[i] if i%3==0 else ""}</li>' for i in range(26))+'</ul>'
pe=min(PREF,key=lambda p:p['t']);same=lambda t:'、'.join(p['n'] for p in PREF if p['t']==t);pl=max(PREF,key=lambda p:p['t'])
def od(h,p,fn,jn_,n): return f'<li><div><h3>{h}</h3><p>{p}</p><p class="s">{jn_}　{n}件</p></div><a class="btn sub" href="data/{fn}" download="{jn_}">ダウンロード<span class="vh"> {h}</span></a></li>'
page('data.html','令和8年から令和9年にかけての、年の干支の交代に関する統計です。',KOYO,f'''
<section id="gaiyo"><h2>交代の概要</h2><dl class="fig"><div><dt>対象都市数</dt><dd>{len(CITY)}<small>都市</small><span>うち旧暦の地域 {NL}都市</span></dd></div><div><dt>対象となる時差</dt><dd>{NO}<small>区分</small><span>15分単位、30分単位の地域を含む</span></dd></div><div><dt>世界の交代の所要時間</dt><dd>25<small>時間</small><span>12月31日19時から1月1日20時まで</span></dd></div><div><dt>煩悩の処理件数</dt><dd>108<small>件</small><span>所要時間 1時間47分</span></dd></div><div><dt>国内の初日の出の所要時間</dt><dd>125<small>分</small><span>南鳥島 5時27分から与那国島 7時32分まで</span></dd></div><div><dt>規程上の定員の充足率</dt><dd>100<small>％</small><span>欠員が生じたことはない</span></dd></div></dl></section>
<section id="chiiki"><h2>地域別の対象都市数</h2><ul class="hb">{''.join(f'<li><span>{r}</span><i style="width:{n/rg[0][1]*100:.0f}%"></i><b class="num">{n}</b></li>' for r,n in rg)}</ul></section>
<section id="jikan"><h2>時間帯別の交代都市数</h2><p style="margin-bottom:18px">日本時間の1時間ごとの集計です。最多は{'、'.join(map(str,mxh))}時台の{mx}都市です。旧暦の地域は含みません。</p>{bars}<details class="q" style="margin-top:10px"><summary>表で見る</summary>{tbl(['日本時間','都市数'],[(('12月31日 ' if i<5 else '1月1日 ')+f'{hh[i]}時台',hrs.get(i,0)) for i in range(26)])}</details></section>
<section id="hinode"><h2>都道府県庁所在地の初日の出</h2>{dl(('最も早い',f'{jhm(pe["t"])}　{same(pe["t"])}'),('最も遅い',f'{jhm(pl["t"])}　{same(pl["t"])}'),('その差',f'{round((pl["t"]-pe["t"])/6e4)}分'))}</section>
<section id="jisseki"><h2>長官の在任実績（直近12年）</h2>{tbl(['年','長官','在任日数','遅刻','遺失物','特記事項'],[(y,f'{c}（{k}）',f'{dy(y)}日','0回',g,t) for y,k,c,g,t in reversed(JS)],stk=1)}</section>
<section id="opendata"><h2>オープンデータ</h2><p>次のデータをCSV形式で公開しています。自由に利用できます。</p><ul class="od">
{od('都市別の交代時刻','各都市の時差、緯度、経度、交代する日時です。','koutai-2027.csv','十二支庁_都市別交代時刻_2027.csv',n1)}
{od('都道府県別の初日の出','47都道府県庁所在地の日の出の時刻と方位角です。','hatsuhinode-2027.csv','十二支庁_初日の出_2027.csv',n2)}
{od('煩悩の分類表','第1号から第108号までの分類と処理時刻です。煩悩の内容は含みません。','bonno-108.csv','十二支庁_煩悩分類表.csv',n3)}
{od('長官の在任実績','直近12年の在任日数、遅刻、遺失物の記録です。','chokan-2015-2026.csv','十二支庁_長官在任実績_2015-2026.csv',n4)}
{od('十二支の担当表','担当する年、時刻、方角です。','junishi-tanto.csv','十二支庁_十二支担当表.csv',n5)}</ul></section>
<section id="shiryo"><h2>資料</h2><ul class="lst"><li><a href="henko.html">着任者向け資料「この12年間の変更点」</a></li><li><a href="kitei.html">年の干支の交代に関する規程</a></li></ul></section>
<section id="hoho"><h2>算出方法</h2><p>交代時刻は、各都市の2027年1月1日午前0時を日本時間に換算したものです。時差は、国際的に使われているタイムゾーンのデータベースによります。</p><p>日の出は、太陽の上端が標高0mの地平線に接する時刻を、各地点の緯度と経度から計算した概算値です。</p><p>長官の遺失物は、職員が目視で数えました。</p></section>''',
('henko.html','koutai.html','hinode.html','junishi.html'),toc=(('gaiyo','交代の概要'),('chiiki','地域別の対象都市数'),('jikan','時間帯別の交代都市数'),('hinode','初日の出'),('jisseki','長官の在任実績'),('opendata','オープンデータ'),('shiryo','資料'),('hoho','算出方法')))

# ---------------- 変更点 ----------------
page('henko.html','未の前回の勤務は2015年です。退任後に変わった事項のうち、業務に支障が出やすいものをまとめました。',HIKI,f'''
<section id="ichiran"><h2>この12年間の変更点</h2>{tbl(['項目','2015年（退任時）','2027年（着任時）','留意事項'],[('元号','平成27年','令和9年','書類の日付に注意すること。平成と書いた場合は、書き直すこと。'),('千円札の肖像','野口英世','北里柴三郎','野口英世も引き続き使用できる。どちらも医学の関係者である。'),('短文の投稿先','Twitter','X','旧称でも通じる。むしろ旧称のほうが通じる場合がある。'),('成人年齢','20歳','18歳','飲酒は20歳からのまま。'),('国民の祝日','年15日','年16日','山の日が追加された。ひつじの日は追加されていない。'),('山手線の駅','29駅','30駅','高輪ゲートウェイ駅が追加された。'),('北陸新幹線の終点','金沢','敦賀','金沢で降りる場合は、寝過ごさないこと。'),('ひつじの業務','穏やかに過ごす','変更なし','そのまま進めること。')],stk=1)}</section>
<section id="kakunin"><h2>着任日の確認事項</h2><ol class="n"><li>執務室の椅子が、馬の高さになっていないか。</li><li>床に蹄鉄が残っていないか。</li><li>前任者の「急ぎ」の書類が、本当に急ぎかどうか。</li><li>前回使っていた湯のみが、食器棚の奥に残っているか。</li></ol></section>
<section id="kawaranai"><h2>変わっていないこと</h2><p>1日の長さ、十二支の順番、定員、猫の件。</p></section>''',('data.html','hikitsugi.html','about.html','junishi.html'),toc=(('ichiran','この12年間の変更点'),('kakunin','着任日の確認事項'),('kawaranai','変わっていないこと')))

# ---------------- 採用 ----------------
page('saiyo.html','十二支の採用に関する情報です。現在、募集は行っていません。',JINJI,f'''
<section id="bosyu"><h2>募集状況</h2>{tbl(['職種','定員','現員','募集人数'],[('十二支','12','12','0'),('補欠','なし','なし','0')])}<p style="margin-top:14px">欠員は、これまで一度も生じていません。今後生じる見込みもありません。</p></section>
<section id="neko"><h2>猫の方へ</h2><p>毎年、猫の方から多数のご応募をいただいています。選考の結果は、昨年までと同じです。</p><p>応募書類の上に座って提出する方が増えています。書類を確認できなくなるため、窓口では書類から降りてください。</p><p>猫の方には、地域の見回り、日当たりの確認、こたつの管理を、引き続きお願いしています。いずれも、ほかの方には任せられない業務です。</p></section>
<section id="jogai"><h2>よくある応募</h2>{tbl(['応募者','結果','理由'],[('猫','不採用','到着日が1月2日と記録されているため'),('いたち','不採用','到着順の記録で、13番目のため'),('パンダ','不採用','勤務時間中の睡眠が、規定の時間を超えるため'),('人間','不採用','年男・年女として、すでに参加しているため')])}</section>
<section id="shokuin"><h2>一般職員</h2><p>一般職員の募集も行っていません。大晦日の夜に鐘をつきたい方は、お近くの寺院にお問い合わせください。</p></section>''',('junishi.html','about.html','kitei.html','faq.html'),toc=(('bosyu','募集状況'),('neko','猫の方へ'),('jogai','よくある応募'),('shokuin','一般職員')))

# ---------------- FAQ ほか ----------------
page('faq.html','お問い合わせの多い質問と回答を掲載しています。',SOMU,''.join(f'<section id="q{i}"><h2>{h}</h2>{faqs(q)}</section>' for i,(h,q) in enumerate(FAQ)),('tetsuzuki.html','koutai.html','hinode.html','saiyo.html'),toc=tuple((f'q{i}',h) for i,(h,_) in enumerate(FAQ)))
page('policy.html','本サイトの利用条件と、情報の取扱いについて定めています。',SOMU,f'''
<section id="kaku"><h2>本サイトについて</h2><p>十二支庁は、いずれの国の行政機関にも属していません。ほかの団体、施設、企業とも関係ありません。</p></section>
<section id="joho"><h2>個人情報の取扱い</h2><p>引継書と煩悩に入力した内容は、利用者の端末内で処理します。外部には送信しません。</p><p>提出された煩悩の内容を、長官や職員が話題にすることはありません。</p></section>
<section id="hozon"><h2>端末に保存する情報</h2><p>引継書の記入内容、提出した煩悩、文字サイズの設定を、利用者の端末に保存します。</p><p>引継書は「<a href="hikitsugi.html">引継書の作成</a>」、煩悩は「<a href="kane.html">煩悩の処理状況</a>」のページから削除できます。ブラウザの設定から消去することもできます。Cookieは使用していません。</p></section>
<section id="gaibu"><h2>外部サービスの利用</h2><p>初日の出の実施状況を表示するため、掲載地点の雲の予報をOpen-Meteoから取得しています。文字の表示には、Google Fontsを使用しています。</p><ul class="d" style="margin-top:12px"><li>雲の予報：<a href="https://open-meteo.com/">Weather data by Open-Meteo.com</a>（CC BY 4.0）</li><li>地図：Natural Earthを加工</li><li>時差：IANA Time Zone Database</li></ul></section>
<section id="menseki"><h2>免責事項</h2><p>初日の出の時刻は、地形や天候によって見え方が変わる場合があります。お出かけの際は、現地の情報もご確認ください。</p><p>引継書に記入した事項の実施と、処理した煩悩が再発しないことを、保証するものではありません。</p><p>本サイトの内容は、予告なく変更または終了する場合があります。</p></section>
<section id="chosaku"><h2>著作権</h2><p>作成した引継書は、自由に使用できます。オープンデータも、自由に利用できます。</p></section>''',('accessibility.html','sitemap.html','faq.html'),toc=(('kaku','本サイトについて'),('joho','個人情報の取扱い'),('hozon','端末に保存する情報'),('gaibu','外部サービスの利用'),('menseki','免責事項'),('chosaku','著作権')))
page('accessibility.html','どなたにも利用しやすいサイトになるよう努めています。',SOMU,f'''
<section id="taio"><h2>対応していること</h2><ul class="d"><li>文字サイズを「標準」と「大」から選べます。スマートフォンでは、<a href="sitemap.html#hyoji">サイトマップ</a>から変更できます。</li><li>キーボードだけで操作できます。</li><li>地図やグラフの内容は、表や文章でも確認できます。</li><li>動きを減らす設定をしている端末では、鐘の揺れを止めます。</li><li>鐘の音は、ボタンを押すまで鳴りません。</li><li>文章は、文節の切れ目で折り返します。</li></ul></section>
<section id="mitaio"><h2>改善に取り組んでいること</h2><ul class="d"><li>引継書の画像は、画面読み上げソフトで内容を読み取れません。入力欄の内容をご確認ください。</li><li>未の足音は小さいため、近づいていることに気づきにくい場合があります。鈴の着用を検討しています。</li></ul></section>''',('policy.html','sitemap.html','faq.html'),toc=(('taio','対応していること'),('mitaio','改善に取り組んでいること')))
G=[('年越しの情報',[('koutai.html','都市別の交代時刻と、現在の状況'),('hinode.html','都道府県別の時刻と、雲の見込み'),('kane.html','処理中の番号と、鐘の音'),('news.html','人事、日の出、庁務に関する発表')]),('手続き',[('tetsuzuki.html','手続きの一覧と、処理までの流れ'),('hikitsugi.html','今年の自分から、来年の自分へ'),('bonno.html','整理番号の発行')]),('十二支庁',[('about.html','概要、長官あいさつ、組織、沿革'),('junishi.html','12名の担当年、時刻、方角'),('kitei.html','年の干支の交代に関する規程'),('data.html','交代の統計とオープンデータ'),('henko.html','この12年間の変更点'),('saiyo.html','十二支の募集状況')]),('このサイト',[('faq.html','交代、煩悩、初日の出など'),('policy.html','個人情報、免責事項、著作権'),('accessibility.html','対応していること')])]
page('sitemap.html','全ページの一覧と、サイト内検索、表示設定です。',SOMU,f'''<form class="srch wide" id="sf" role="search"><label class="vh" for="q">サイト内を検索</label><input id="q" type="search" placeholder="サイト内を検索" autocomplete="off"><button>検索</button></form><div id="sr" aria-live="polite"></div>
'''+''.join(f'<section><h2>{h}</h2><ul class="mn">'+''.join(f'<li><a href="{u}"><b>{PAGES[u]}</b><span>{d}</span></a></li>' for u,d in us)+'</ul></section>' for h,us in G)+'''<section id="hyoji"><h2>表示設定</h2><div class="size lg" role="group" aria-label="文字サイズ">文字サイズ<button type="button">標準</button><button type="button">大</button></div></section>''',('index.html','faq.html'),js=('data','search-index'),fb=False,search=False)

# ---------------- 封筒のお知らせ ----------------
FQ=[('封筒を開けないと、年は変わりませんか。','変わります。封筒の開封と、年の干支の交代は、別々に行います。'),('「年違い」の封筒が届きました。どうすればよいですか。','その年が来るまで、開封せずに保管してください。過ぎた年の封筒は、年越しの記念としてお持ちいただけます。'),('家族の分も、まとめて開封してよいですか。','親展のため、ご本人が開封してください。ご家族がお休みの場合は、起こさずにお待ちください。'),('目隠しシールを貼ると、目標は達成したことになりますか。','なりません。見えなくなるだけです。')]
page(ENV,'年の干支の交代にあたり、2027年を迎える方へ、大切なお知らせの封筒をお届けしています。',HIKI,f'''
<section id="futo"><h2>封筒の見た目</h2><p>「年の干支の交代に関する大切なお知らせです。」と書かれた、水色の封筒です。</p>
<div class="fuv"><figure><figcaption>（オモテ）</figcaption><img src="img/futo-front.webp" width="1600" height="880" alt="封筒のオモテ面。左上に赤字で「年の干支の交代に関する大切なお知らせです。落ち着いて開封してください。」、中央に窓があり、右側に「親展」「年越書留」「重要書類在中」と、差出人として十二支庁 交代部 引継課の記載がある。左下には「開封前に、あて名の年をご確認ください。」と書かれている。"></figure><figure><figcaption>（ウラ）</figcaption><img src="img/futo-back.webp" width="1600" height="880" alt="封筒のウラ面。庁章のシールで封をしている。お問い合わせ先として、交代部 引継課と煩悩部 鐘楼課の受付時間の記載がある。"></figure></div></section>
<section id="taio"><h2>必要な対応</h2>{dl(('交代を希望する場合','手続きは不要です。1月1日午前0時に、自動的に交代します。'),('交代を希望しない場合','手続きはありません。希望の有無にかかわらず、交代します。'),('日程の変更を希望する場合','お受けできません。旧暦の地域の日程は、<a href="koutai.html#kyureki">世界の交代</a>をご覧ください。'))}</section>
<section id="taisho"><h2>対象となる方</h2><p>次のすべてに当てはまる方が対象です。</p><ul class="d" style="margin-top:8px"><li>2026年の暦をお使いの方</li><li>2027年の暦をこれからお使いになる方</li><li>十二支ではない方（十二支には、人事課から別に辞令を交付します）</li></ul></section>
<section id="dofu"><h2>同封されているもの</h2><img src="img/futo-set.webp" width="1600" height="960" loading="lazy" alt="封筒と、同封されているお知らせの書面、引継書のご案内、目隠しシール" style="display:block;height:auto"><ol class="n" style="margin-top:16px"><li>年の干支の交代について（お知らせ）</li><li>引継書のご案内。作成は<a href="hikitsugi.html">引継書の作成</a>から行えます。</li><li>目隠しシール。今年の目標の上に貼って使用します。1枚で1年分です。</li></ol></section>
<section id="jiki"><h2>お届け時期</h2><p>2026年12月26日から2027年1月7日まで</p></section>
<section id="fushin"><h2>不審な封筒にご注意ください</h2><ul class="d"><li>当庁の封筒は水色です。小さくて柄のある封筒は、お年玉袋の可能性があります。</li><li>差額、手数料、お供え物を求める書類は入っていません。</li><li>電話やメールで、封筒の中身をお尋ねすることはありません。</li></ul></section>
<section id="situmon"><h2>よくある質問</h2>{faqs(FQ)}</section>''',('hikitsugi.html','koutai.html',CHUI,'faq.html'),extra=f'<div><dt>分類</dt><dd>重要</dd></div><div><dt>発表番号</dt><dd>十二支発第{EN_["no"]}号</dd></div>',toc=(('futo','封筒の見た目'),('taio','必要な対応'),('taisho','対象となる方'),('dofu','同封されているもの'),('jiki','お届け時期'),('fushin','不審な封筒にご注意ください'),('situmon','よくある質問')))
