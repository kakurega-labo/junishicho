/* 十二支庁 共通スクリプト */
/* 職員用：アドレスの後ろに ?preview を付けると、時計を進めて確認できる */
const PREVIEW=!!window.SHISHA||(()=>{try{if(location.search==='?preview')sessionStorage.setItem('jc-preview','1');return sessionStorage.getItem('jc-preview')==='1'}catch(e){return false}})();
/* このページから見た、いちばん上の階層 */
const R=document.currentScript.getAttribute('src').replace(/js\/site\.js.*$/,'');

const $=i=>document.getElementById(i),$$=(q,r=document)=>[...r.querySelectorAll(q)];
const MIN=60000,HR=36e5,DAY=864e5;
const jst=(y,m,d,h,i=0)=>Date.UTC(y,m-1,d,h-9,i);
const F=t=>{const d=new Date(t+9*HR);return{y:d.getUTCFullYear(),m:d.getUTCMonth()+1,d:d.getUTCDate(),h:d.getUTCHours(),i:d.getUTCMinutes(),s:d.getUTCSeconds()}};
const W=s=>s.replaceAll('｜','<wbr>'); // ｜は折り返してよい位置
const p2=n=>String(n).padStart(2,'0'),hm=t=>{const f=F(t);return f.h+':'+p2(f.i)},md=t=>{const f=F(t);return f.m+'月'+f.d+'日'};
const T={first:jst(2026,12,31,19),b0:jst(2026,12,31,22,12),mid:jst(2027,1,1,0),s0:jst(2027,1,1,5,27),s1:jst(2027,1,1,7,32),last:jst(2027,1,1,20),end:jst(2027,1,7,18)};
const store=(k,v,s=localStorage)=>{try{if(v===undefined)return JSON.parse(s.getItem(k));s.setItem(k,JSON.stringify(v))}catch(e){return null}};
/* 時計。ふだんは端末の時計そのもの。確認中だけ、指定した時刻から進む */
let ck=PREVIEW&&store('jc-clock',undefined,sessionStorage)||{sp:0};
const now=()=>ck.sp?ck.sim+(Date.now()-ck.real)*ck.sp:Date.now();
/* 保存（この端末だけ） */
const S=Object.assign({name:'',done:'',todo:'',note:'',pp:'0',bn:[]},store('junishicho-2027')||{}),save=()=>store('junishicho-2027',S);
const bellN=t=>Math.max(0,Math.min(108,Math.floor((t-T.b0)/MIN)));

/* 1秒・1分・鐘ごとの更新。各ページが登録する */
const on={sec:[],min:[],bell:[]};let L={};
function tick(){const t=now(),s=Math.floor(t/1000),m=Math.floor(t/MIN),b=bellN(t);
  document.documentElement.classList.toggle('mi',t>=T.mid);
  if(L.s!==s){L.s=s;on.sec.forEach(f=>f(t))}
  if(L.m!==m){L.m=m;on.min.forEach(f=>f(t))}
  if(L.b!==b){const st=L.b!=null&&b===L.b+1;L.b=b;on.bell.forEach(f=>f(t,b,st))}}

/* お知らせ：時刻になったものだけを出す */
const NEWS=typeof D==='undefined'?[]:D.news;
const newsLi=x=>`<li><time>${F(x.t).y}年${md(x.t)}</time><span class="tag${x.c==='重要'?' juyo':''}">${x.c}</span><a href="${R+x.u}">${x.h}</a></li>`;
const published=t=>NEWS.filter(x=>x.t<=t).sort((a,b)=>b.t-a.t);

/* 共通部品 */
{
  const big=on=>{document.documentElement.classList.toggle('big',on);$$('.size').forEach(g=>$$('button',g).forEach((b,i)=>b.setAttribute('aria-pressed',!!i===on)))};
  big(store('jc-size')===1);$$('.size').forEach(g=>$$('button',g).forEach((b,i)=>b.addEventListener('click',()=>{store('jc-size',i);big(!!i)})));
  $$('form.srch').forEach(f=>f.addEventListener('submit',e=>{e.preventDefault();const q=f.querySelector('input').value.trim();store('jc-q',q,sessionStorage);if($('sf')){$('q').value=q;window.runSearch();$('q').scrollIntoView({block:'center'})}else location.href=R+'sitemap.html'}));
  $$('.fb button').forEach(b=>b.addEventListener('click',()=>{b.closest('.fb').innerHTML='<p role="status">ご回答ありがとうございます。担当者がうなずきました。</p>'}));
  const g=$('gate');if(g)on.min.push(t=>{const wait=+g.dataset.t>t;g.hidden=!wait;$('body').hidden=wait});
  const nl=$('newslist');if(nl){const sel=$('cat');const draw=t=>{const v=published(t).filter(x=>!sel.value||x.c===sel.value);let k='';nl.innerHTML=v.map(x=>{const f=F(x.t),mm=`${f.y}年${f.m}月`,h=mm!==k?`${k?'</ul>':''}<h2>${mm}</h2><ul class="news">`:'';k=mm;return h+newsLi(x)}).join('')+(k?'</ul>':'<p>該当する発表はありません。</p>')};sel.addEventListener('change',()=>draw(now()));on.min.push(draw)}
}

/* スマートフォンのメニュー */
if($('hb')){const b=$('hb'),m=$('hbm'),k=$('hbk'),root=document.documentElement,hd=document.querySelector('header'),mq=matchMedia('(min-width:761px)');
  const size=()=>root.style.setProperty('--hh',hd.offsetHeight+'px');size();new ResizeObserver(size).observe(hd);
  const set=o=>{b.setAttribute('aria-expanded',o);m.hidden=k.hidden=!o;root.classList.toggle('nav-open',o);b.lastElementChild.textContent=o?'閉じる':'メニュー'};
  b.addEventListener('click',()=>set(m.hidden));k.addEventListener('click',()=>set(false));mq.addEventListener('change',()=>set(false));addEventListener('pageshow',()=>set(false));
  m.addEventListener('click',e=>{if(e.target.closest('a'))set(false)});
  document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!m.hidden){set(false);b.focus()}});
  /* 開いている間は、後ろのページを動かさない（iPhoneは overflow だけでは止まらないことがある） */
  document.addEventListener('touchmove',e=>{if(!m.hidden&&!(m.contains(e.target)&&m.scrollHeight>m.clientHeight+1))e.preventDefault()},{passive:false})}

/* 受付状況：窓口の期間を過ぎたら、煩悩の提出を締め切る */
on.min.push(t=>{const o=t<T.end;$$('[data-uke]').forEach(e=>e.innerHTML=`<span class="st ${o?'ok':'no'}">${o?'受付中':'受付終了'}</span>`);const b=$('b-go');if(b){b.disabled=!o;b.textContent=o?'提出する':'本年の受付は終了しました'}});

/* ホーム */
if($('home-h')){
  const P=[[-Infinity,'年の｜干支の｜交代は、｜1月1日｜午前0時です。','午｜（うま）から｜未｜（ひつじ）へ、｜業務を｜引き継ぎます。｜引継書の｜作成と、｜煩悩の｜提出を｜受け付けています。','日本の交代まで',T.mid],
  [T.first,'世界の｜交代を｜開始しました。','キリスィマスィ島｜（キリバス）から｜順に、｜年の｜干支を｜未に｜変更しています。','煩悩の処理開始まで',T.b0+MIN],
  [T.b0+MIN,'煩悩を｜処理しています。','1分に｜1件ずつ｜鐘を｜つき、｜108件を｜処理します。｜第108号は｜新年に｜処理します。','日本の交代まで',T.mid],
  [T.mid,'年の｜干支は、｜未に｜交代しました。','本年も｜よろしく｜お願いいたします。｜世界の｜交代は｜継続中です。','国内最初の日の出まで',T.s0],
  [T.s0,'初日の出を｜実施しています。','南鳥島から｜順に、｜日の出を｜迎えています。','国内最後の日の出まで',T.s1],
  [T.s1,'国内の｜交代業務は｜完了しました。','初日の出も｜終了しました。｜世界の｜交代は｜継続中です。','世界の交代完了まで',T.last],
  [T.last,'本年の｜交代は｜完了しました。','旧暦の｜地域では、｜2月まで｜午が｜続投します。','次の交代（未から申）まで',jst(2028,1,1,0)],
  [T.end,'本年の｜窓口は｜終了しました。','ご利用｜ありがとうございました。｜次回は、｜未から｜申への｜交代です。','次の交代（未から申）まで',jst(2028,1,1,0)]];
  let pi=-1;
  on.sec.push(t=>{const i=P.findLastIndex(p=>t>=p[0]),p=P[i];if(i!==pi){pi=i;$('home-h').innerHTML=W(p[1]);$('home-s').innerHTML=W(p[2]);$('cd-l').textContent=p[3]}
    const r=Math.max(0,Math.ceil((p[4]-t)/1000)),d=Math.floor(r/86400);$('cd').innerHTML=(d?`${d}<small>日</small>`:'')+`${p2(Math.floor(r%86400/3600))}:${p2(Math.floor(r%3600/60))}:${p2(r%60)}`});
  on.min.push(t=>{$('home-news').innerHTML=published(t).slice(0,6).map(newsLi).join('');
    $$('[data-day]').forEach(e=>e.classList.toggle('today',md(t)===e.dataset.day))});
  on.bell.push((t,b)=>{$('home-b').innerHTML=b?b===108?W('全108件の｜処理を｜完了しました。'):`第${b}号まで処理しました。`:W('12月31日｜22時13分に｜開始します。')});
}

/* 世界の交代 */
if($('dial')){
  const ETO=[...'子丑寅卯辰巳午未申酉戌亥'],sn=a=>Math.sin(a*Math.PI/180),cs=a=>Math.cos(a*Math.PI/180);
  $('dial').innerHTML=`<defs><clipPath id="sw"><path id="swp"/></clipPath><clipPath id="disc"><circle r="292"/></clipPath></defs>
  <circle r="344" fill="#fff" stroke="#13294f" stroke-width="3"/><circle r="292" fill="#d5e0f0"/><g clip-path="url(#disc)"><circle r="292" fill="#fff" clip-path="url(#sw)"/><path d="${WORLD}" fill="#1c3a6e" fill-rule="evenodd"/><path d="${WORLD}" fill="#c02c1a" fill-rule="evenodd" clip-path="url(#sw)"/></g><circle r="292" fill="none" stroke="#13294f" stroke-width="3"/>
  ${ETO.map((c,i)=>`<text x="${(318*sn(i*30)).toFixed(1)}" y="${(-318*cs(i*30)+11).toFixed(1)}" text-anchor="middle" font-size="31" font-family="BIZ UDPMincho,Yu Mincho,serif" fill="${c==='未'?'#c02c1a':'#13294f'}">${c}</text><path d="M0-344V-334" transform="rotate(${i*30+15})" stroke="#13294f" stroke-width="2"/>`).join('')}
  <g id="dots"></g><g id="ndl"><path d="M0 0V-292" stroke="#c02c1a" stroke-width="5"/><circle r="8" fill="#c02c1a" stroke="#fff" stroke-width="2"/></g>
  <g id="who"><circle r="27" fill="#fff" stroke="#c02c1a" stroke-width="5"/><text y="12" text-anchor="middle" font-size="34" font-weight="700" font-family="BIZ UDPMincho,Yu Mincho,serif" fill="#c02c1a">未</text></g><g id="lab"></g>`;
  const sel=$('city');
  const draw=t=>{const a=Math.max(0,Math.min(360,(t-jst(2026,12,31,21))/HR*15)),e=Math.min(a,359.99),k=sel?+sel.value:D.city.findIndex(c=>c.n==='東京');
    $('swp').setAttribute('d',a<=0?'':`M0 0V-400A400 400 0 ${e>180?1:0} 1 ${400*sn(e)} ${-400*cs(e)}Z`);$('ndl').setAttribute('transform',`rotate(${a})`);$('who').setAttribute('transform',`translate(${312*sn(a)} ${-312*cs(a)})`);
    $('dots').innerHTML=D.city.map((c,i)=>{const d=t>=c.t&&!c.late;return`<circle cx="${c.x}" cy="${c.y}" r="${i===k?8:4.2}" fill="${d?'#fff':c.late&&t>=c.t?'#f0b93a':'#fff'}" stroke="${d?'#c02c1a':'#13294f'}" stroke-width="${i===k?4:2.2}"/>`}).join('');
    const c=D.city[k],w=c.n.length*19+18,x=Math.max(-280,Math.min(280-w,c.x-w/2)),y=c.y<-230?c.y+16:c.y-46;
    $('lab').innerHTML=`<rect x="${x}" y="${y}" width="${w}" height="30" fill="#13294f"/><text x="${x+w/2}" y="${y+22}" text-anchor="middle" font-size="19" font-weight="700" fill="#fff">${c.n}</text>`;
    if($('cityOut'))$('cityOut').innerHTML=c.late?`<b>${c.late}</b>に交代します。旧暦の<wbr>地域の<wbr>ため、<wbr>それまでは<wbr>午が<wbr>続投します。`:`日本時間 <b class="num">${md(c.t)} ${hm(c.t)}</b> ${t>=c.t?'に交代しました。':'に交代します。'}`;
    if($('nDone')){const v=D.city.filter(c=>!c.late);$('nDone').textContent=v.filter(c=>t>=c.t).length;$$('#ct tbody tr').forEach(r=>{const c=D.city[r.dataset.i],s=r.lastElementChild,q=c.late&&t>=c.t?['no','午が続投']:t>=c.t?['ed','交代済み']:c.t-t<HR?['no','まもなく']:['ok','予定'];s.innerHTML=`<span class="st ${q[0]}">${q[1]}</span>`})}};
  on.min.push(draw);sel?.addEventListener('change',()=>draw(now()));
  $('reg')?.addEventListener('change',e=>$$('#ct tbody tr').forEach(r=>r.hidden=!!e.target.value&&r.dataset.r!==e.target.value));
}

/* 初日の出 */
if($('board')||$('home-sun')){
  const rad=Math.PI/180,sin=x=>Math.sin(x*rad),cos=x=>Math.cos(x*rad),tan=x=>Math.tan(x*rad),NOON=Date.UTC(2027,0,1);
  const sun=ms=>{const t=(ms/DAY+2440587.5-2451545)/36525,Q=280.46646+t*36000.76983,M=357.52911+t*35999.05029,e=.016708634,l=Q+1.914602*sin(M)+.019993*sin(2*M)-.00569,ep=23.4365,d=Math.asin(sin(ep)*sin(l))/rad,y=tan(ep/2)**2;return{d,E:4/rad*(y*sin(2*Q)-2*e*sin(M)+4*e*y*sin(M)*cos(2*Q)-.5*y*y*sin(4*Q)-1.25*e*e*sin(2*M))}};
  const lon=(la,t)=>{const s=sun(t);return(720-s.E-(t-NOON)/MIN)/4-Math.acos(cos(90.8546)/(cos(la)*cos(s.d))-tan(la)*tan(s.d))/rad};
  const px=lo=>(lo-122)*16.2,py=la=>(46-la)*20,line=t=>{const o=[];for(let la=46.4;la>=23;la-=.8)o.push(px(lon(la,t)).toFixed(1)+' '+py(la).toFixed(1));return o.join('L')};
  let cloud=null,sample=PREVIEW&&!!store('jc-wx',undefined,sessionStorage),pick=D.stn.findIndex(s=>s.n==='犬吠埼');
  const SMP=[20,95,5,15,30,10,55,25,60,92,85,90,70,98],cl=i=>sample?SMP[i]:cloud?.[i];
  const stat=(i,t)=>{const s=D.stn[i],c=cl(i),d=s.t-t;return d<=-3*MIN?['ed',c>=80?'雲の上で実施済み':'実施済み']:c>=80?['no','雲の上で実施']:d<=0?['no','ただいま日の出']:d<=20*MIN?['no','まもなく日の出']:c>=45?['no','雲の切れ間から']:['ok','予定どおり']};
  const paths=()=>typeof JP==='undefined'?'':JP.split('|').map(p=>'M'+p.split(' ').map(q=>{const[a,b]=q.split(',');return px(+a).toFixed(1)+' '+py(+b).toFixed(1)}).join('L')+'Z').join('');const land=paths();
  function map(t){if(!$('jp'))return;const live=t>T.s0-20*MIN&&t<T.s1+5*MIN,m=live?t:D.stn[pick].t,q=line(m);
    $('jp').innerHTML=`<defs><clipPath id="lit"><path d="M${q}L900 470L900-10Z"/></clipPath><clipPath id="fr"><path d="M0 0H430V450H0Z"/></clipPath></defs><g clip-path="url(#fr)"><path d="M0 0H430V450H0Z" fill="#8fa4c9"/><path d="M0 0H430V450H0Z" fill="#fdf0c4" clip-path="url(#lit)"/><path d="${land}" fill="#1c3a6e"/><path d="${land}" fill="#fff" stroke="#1c3a6e" clip-path="url(#lit)"/>
    ${[[jst(2027,1,1,7),29.6],[jst(2027,1,1,7,20),38.6]].map(([k,la])=>`<path d="M${line(k)}" fill="none" stroke="#13294f" stroke-dasharray="3 4"/><text x="${(px(lon(la,k))+6).toFixed(0)}" y="${py(la)}" font-size="13">${hm(k)}</text>`).join('')}<path d="M${q}" fill="none" stroke="#c02c1a" stroke-width="4"/></g>
    ${[['犬吠埼',8,5],['納沙布岬',38,24,'end'],['東京',-6,16,'end'],['福岡',-7,-6,'end'],['那覇',8,12],['与那国島',4,-9],['札幌',-8,-6,'end'],['父島',7,5]].map(([n,dx,dy,an])=>{const s=D.stn.find(q=>q.n===n),x=px(s.lo),y=py(s.la);return`<circle cx="${x}" cy="${y}" r="4.5" fill="#c02c1a" stroke="#fff" stroke-width="1.5"/><text x="${x+dx}" y="${y+dy}" text-anchor="${an||'start'}" font-size="13" font-weight="700" fill="#1a1c22" stroke="#fff" stroke-width="3.5" paint-order="stroke" stroke-linejoin="round">${n}</text>`}).join('')}<text x="12" y="27" font-size="17" font-weight="700">${hm(m)}${live?' 現在':' の予定図'}</text>`}
  const upd=t=>{$$('[data-stn]').forEach(r=>{const[c,x]=stat(+r.dataset.stn,t),e=r.querySelector('.st');e.className='st '+c;e.textContent=x;r.classList.toggle('sel',!!$('board')&&+r.dataset.stn===pick)});map(t);
    if($('wx'))$('wx').innerHTML=W(sample?'天候は｜表示確認用の｜見本です。':cloud?'低い雲の｜予報から｜判定しています。':'雲の｜予報を｜確認しています。｜確認が｜終わるまで、｜予定どおりと｜表示します。');
    const s=$('pref');if(s){const p=D.pref[s.value],d=p.t-t;$('pt').textContent=hm(p.t);$('pi').innerHTML=W(`方角は｜東南東｜（真東から｜南へ｜約${Math.round(p.a-90)}度）。｜`)+(d>DAY?`あと${Math.floor(d/DAY)}日です。`:d>0?`あと${d>=HR?Math.floor(d/HR)+'時間':''}${Math.floor(d%HR/MIN)}分です。`:'終了しました。')}};
  on.min.push(upd);$('pref')?.addEventListener('change',()=>upd(now()));
  $$('#board button').forEach(b=>b.addEventListener('click',()=>{pick=+b.closest('tr').dataset.stn;upd(now())}));
  /* 雲の予報。取れなければ、すべて「予定どおり」 */
  const wx=async()=>{if(Date.now()>T.s1)return;try{const u='https://api.open-meteo.com/v1/forecast?latitude='+D.stn.map(s=>s.la)+'&longitude='+D.stn.map(s=>s.lo)+'&hourly=cloud_cover_low&timezone=Asia%2FTokyo&start_date=2027-01-01&end_date=2027-01-01',r=await fetch(u);if(!r.ok)return;const j=await r.json(),o={};D.stn.forEach((s,i)=>{const h=j[i]?.hourly,v=h?.cloud_cover_low[h.time.indexOf('2027-01-01T'+p2(F(s.t+30*MIN).h)+':00')];if(typeof v==='number')o[i]=v});if(Object.keys(o).length){cloud=o;upd(now())}}catch(e){}};wx();setInterval(wx,30*MIN);
}

/* 引継書 */
if($('doc')){
  const EX={name:'自分',done:'大掃除（見えるところ）',todo:'大掃除（見えないところ）',note:'無理はしなくてよい。返信だけは早めに。'},v=k=>(S[k]||'').trim()||EX[k];
  const hash=s=>{let h=2166136261;for(const c of s){h^=c.codePointAt(0);h=Math.imul(h,16777619)}return(h^h>>>13)>>>0};
  function draw(t){const g=$('doc').getContext('2d'),G='"BIZ UDPGothic","Hiragino Sans","Yu Gothic",Meiryo,sans-serif',M='"BIZ UDPMincho","Yu Mincho","Hiragino Mincho ProN",serif',ink='#1a1c22',red='#c8321f',f=F(t);
    g.textBaseline='alphabetic';g.fillStyle=['#fff','#fbe3e6','#fdf3c9'][+S.pp];g.fillRect(0,0,1080,1440);
    const tx=(s,x,y,z,o={})=>{g.font=`${o.w||400} ${z}px ${o.f||G}`;g.textAlign=o.a||'left';g.fillStyle=o.c||ink;g.fillText(s,x,y,o.m)},box=(x,y,w,h,l=3)=>{g.strokeStyle=ink;g.lineWidth=l;g.strokeRect(x,y,w,h)};
    const wrap=(s,w)=>{const o=[];for(const a of s.split('\n')){let l='';for(const c of a){if(g.measureText(l+c).width>w&&!'、。」）！？ー'.includes(c)){o.push(l);l=c}else l+=c}o.push(l)}return o};
    tx('様式第1号（第5条関係）',80,92,24);tx(`十二支引第${hash(v('name')+v('done')+v('todo')+v('note'))%9000+1000}号`,1000,92,26,{a:'right'});tx(`令和${f.y-2018}年${f.m}月${f.d}日`,1000,132,26,{a:'right'});
    tx('引　継　書',540,252,88,{a:'center',f:M});tx('前任',80,352,28);tx(`2026年の${v('name')}`,165,354,42,{w:700,m:355});tx('後任',560,352,28);tx(`2027年の${v('name')}`,645,354,42,{w:700,m:355});
    const top=404,H=[212,212,238];let y=top;box(80,top,920,662,5);
    [['完了した','事項','done'],['未完了の','事項','todo'],['申し送り','','note']].forEach(([a,b,k],i)=>{const h=H[i];if(i){g.lineWidth=3;g.beginPath();g.moveTo(80,y);g.lineTo(1000,y);g.stroke()}tx(a,180,y+h/2+(b?-4:11),30,{a:'center'});if(b)tx(b,180,y+h/2+36,30,{a:'center'});
      let z=48,Q;do{g.font=`700 ${z}px ${G}`;Q=wrap(v(k),660);z-=3}while(Q.length*(z+3)*1.36>h-30&&z>22);z+=3;const lh=z*1.36,y0=y+h/2-(Q.length-1)*lh/2+z*.36;Q.forEach((s,j)=>tx(s,310,y0+j*lh,z,{w:700}));y+=h});
    g.lineWidth=3;g.beginPath();g.moveTo(280,top);g.lineTo(280,top+662);g.stroke();
    tx('確認欄',80,1126,26);const cw=920/12;[...'子丑寅卯辰巳午未申酉戌亥'].forEach((e,i)=>{const x=80+cw*i;box(x,1142,cw,38,2);box(x,1180,cw,86,2);tx(e,x+cw/2,1171,26,{a:'center'});
      if(i===6||(i===7&&t>=T.mid)){g.save();g.translate(x+cw/2,1223);g.rotate(i===6?-.12:.09);g.globalAlpha=.9;g.strokeStyle=red;g.lineWidth=4;g.beginPath();g.arc(0,0,32,0,7);g.stroke();tx(e,0,16,44,{a:'center',c:red,f:M,w:700});g.restore()}else tx(i===7?'着任前':'非番',x+cw/2,1232,i===7?21:24,{a:'center',c:'#77727f'})});
    tx('上記のとおり引き継ぎます。',80,1336,30);tx('十二支庁',860,1336,34,{a:'right',w:700});g.save();g.translate(925,1322);g.rotate(-.05);g.globalAlpha=.88;g.strokeStyle=red;g.lineWidth=5;g.strokeRect(-46,-54,92,108);['十二支','庁之印'].forEach((s,i)=>[...s].forEach((q,j)=>tx(q,21-i*42,-20+j*33,33,{a:'center',c:red,f:M,w:700})));g.restore();
    tx('この引継書に法的な効力はありません。',80,1390,22,{c:'#5d5966'})}
  for(const k of['name','done','todo','note']){const e=$('h-'+k);e.value=S[k];e.placeholder='例：'+EX[k];e.addEventListener('input',()=>{S[k]=e.value;save();draw(now())})}
  $$('[name=pp]').forEach(r=>{r.checked=r.value===S.pp;r.addEventListener('change',()=>{S.pp=r.value;save();draw(now())})});
  $('hf').addEventListener('submit',e=>e.preventDefault());const say=s=>$('hmsg').textContent=s;
  $('save').addEventListener('click',()=>$('doc').toBlob(async b=>{const n='引継書_2027.png';try{if(window.SAVE)return say(await SAVE(n,b));
    const fl=new File([b],n,{type:'image/png'});if(matchMedia('(pointer:coarse)').matches&&navigator.canShare?.({files:[fl]})){await navigator.share({files:[fl]});return}const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=n;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),4000);say('保存しました。')}catch(e){say('保存を中止しました。')}},'image/png'));
  $('copy').addEventListener('click',async()=>{try{await navigator.clipboard.writeText(`【引継書】2026年の自分から2027年の自分へ\n完了：${v('done')}\n未完了：${v('todo')}\n申し送り：${v('note')}\n#十二支庁`);say('投稿文をコピーしました。')}catch(e){say('コピーできませんでした。')}});
  $('clr').addEventListener('click',()=>{for(const k of['name','done','todo','note']){S[k]='';$('h-'+k).value=''}save();draw(now());say('入力内容を消去しました。')});
  let k='';on.min.push(t=>{const n=F(t).d+(t>=T.mid?'a':'b');if(n!==k){k=n;draw(t)}});
  document.fonts?.load&&Promise.all(['400 40px "BIZ UDPMincho"','700 40px "BIZ UDPGothic"','400 40px "BIZ UDPGothic"'].map(f=>document.fonts.load(f,'引継書未午十二支庁之印').catch(()=>0))).then(()=>draw(now()));
}

/* 煩悩の提出・処理状況 */
const RT=[['眼','見る','画面を伏せると軽減できます。',/見|観|スマホ|動画|画面|漫画|マンガ|ゲーム|推し|ドラマ|アニメ|sns|youtube|映画/],['耳','聞く','聞こえないふりでも処理できます。',/聞|聴|音楽|ライブ|噂|褒め|ほめ/],['鼻','かぐ','風向きによって再発します。',/匂|臭|香|におい/],['舌','味わう','三が日中の再発が見込まれます。',/食|飲|酒|ラーメン|甘|ケーキ|おやつ|肉|寿司|餅|もち|ビール|チョコ|アイス|おかわり/],['身','触れる','こたつの近くでは効果が下がります。',/寝|眠|布団|ふとん|こたつ|だら|ごろ|服|痩|やせ|ダイエット|筋|サボ|休み|温泉/],['意','思う','考えすぎないでください。',/金|宝くじ|出世|嫉|比べ|怒|モテ|勝ち|自慢|後悔|承認|いいね/]],FE=['好','悪','平'],PU=['染','浄'],TM=['過去','現在','未来'];
function judge(x,tm){const s=x.normalize('NFKC').toLowerCase().replace(/[\s。、！!？?「」・]/g,'');let h=2166136261;for(const c of s){h^=c.codePointAt(0);h=Math.imul(h,16777619)}h^=h>>>15;h=Math.imul(h,2246822507);h=(h^h>>>13)>>>0;let r=RT.findIndex(q=>q[3].test(s));if(r<0)r=h%6;const a=(h>>>5)%3,b=(h>>>11)%2;return{r,a,b,tm,n:r*18+a*6+b*3+tm+1}}
if($('bf'))$('bf').addEventListener('submit',e=>{e.preventDefault();const x=$('b-text').value.trim(),er=$('b-err');er.textContent='';if(!x){$('b-text').focus();return}if(/煩悩.*(なく|無く|消|断)/.test(x)){er.textContent='この煩悩は、処理すると矛盾が生じるため、お取り扱いできません。';$('b-text').focus();return}const tm=+document.querySelector('[name=bt]:checked').value,t=now(),j=judge(x,tm),co=bellN(t)>=j.n?1:0,bt=T.b0+j.n*MIN;
  S.bn=S.bn.filter(q=>q.x!==x||q.tm!==tm);S.bn.unshift({x,tm,co,at:t});S.bn.length=Math.min(S.bn.length,8);save();
  const row=(a,b)=>`<div><dt>${a}</dt><dd>${b}</dd></div>`,o=$('rcpt');o.hidden=false;$('r-n').textContent=j.n;
  $('r-d').innerHTML=row('内容','<span id="r-x"></span>')+row('分類',`${RT[j.r][0]}（${RT[j.r][1]}）・${FE[j.a]}・${PU[j.b]}・${TM[tm]}`)+row('受付日時',`${md(t)} ${hm(t)}`)+row('処理予定',co?'次回の大晦日（翌年へ繰越）':`${md(bt)} ${hm(bt)}`)+row('取扱い上の注意',RT[j.r][2]);$('r-x').textContent=x;$('b-text').value='';o.scrollIntoView({block:'center'});$('r-h').focus()});
if($('beads')){
  const sn=a=>Math.sin(a*Math.PI/180),cs=a=>Math.cos(a*Math.PI/180);let ac=null,son=false;
  $('beads').innerHTML='<g id="bd"></g><g class="bell" id="bell"><path d="M-14-100a14 14 0 1 1 28 0v10h-28z" fill="none" stroke="#1a1c22" stroke-width="7"/><path d="M-62 74Q-60-30-52-58-44-88 0-88T52-58Q60-30 62 74z" fill="#4f6f63"/><path d="M22-84q24 6 30 26 8 28 10 132H34Q36-40 22-84z" fill="#3b564c"/><path d="M-68 70H68v14H-68z" fill="#2c4139"/><g stroke="#2c4139" stroke-width="3" fill="none"><path d="M-55-42H55M-60 22H60M-61 34H61M0-86V-42M0 34V70"/></g><g fill="#2c4139"><circle cx="-38" cy="-30" r="4"/><circle cx="-24" cy="-30" r="4"/><circle cx="24" cy="-30" r="4"/><circle cx="38" cy="-30" r="4"/><circle cx="-39" cy="-17" r="4"/><circle cx="-24" cy="-17" r="4"/><circle cx="24" cy="-17" r="4"/><circle cx="39" cy="-17" r="4"/></g><circle cy="28" r="13" fill="#d9c27c" stroke="#2c4139" stroke-width="3"/></g>';
  const gong=()=>{if(!son||!ac)return;const t=ac.currentTime,o=ac.createGain();o.gain.value=.32;o.connect(ac.destination);[[92,1,9],[92.7,.7,9],[184,.55,6],[221,.5,5],[276,.35,3.6],[388,.25,2.4],[532,.16,1.5],[741,.1,.9],[1040,.06,.5]].forEach(([f,v,d])=>{const s=ac.createOscillator(),g=ac.createGain();s.frequency.value=f;g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v*.5,t+.012);g.gain.exponentialRampToValueAtTime(.0004,t+d);s.connect(g).connect(o);s.start(t);s.stop(t+d)})};
  const strike=()=>{const b=$('bell');b.classList.remove('hit');b.getBoundingClientRect();b.classList.add('hit');gong()};
  const draw=(t,k)=>{const my=new Set(S.bn.filter(q=>!q.co).map(q=>judge(q.x,q.tm).n));let o='';for(let i=1;i<=108;i++){const a=(i-1)*360/108,m=my.has(i);o+=`<circle cx="${(180*sn(a)).toFixed(1)}" cy="${(-180*cs(a)).toFixed(1)}" r="${m?9:i===108?7:4.9}" fill="${i<=k?'#c8321f':'#fff'}" stroke="#1a1c22" stroke-width="${m?3.5:1.5}"/>`}$('bd').innerHTML=o;
    $('b-now').textContent=k===0?'処理開始前':k===108?'処理完了':`第${k}号を処理中`;$('b-left').textContent=`${108-k}件`;$('b-next').textContent=k>=108?'なし':`第${k+1}号（${hm(T.b0+(k+1)*MIN)}）`;
    $('mine').innerHTML=S.bn.length?'<div class="tb"><table><thead><tr><th>番号</th><th>内容</th><th>処理</th><th>状況</th><th>控え</th></tr></thead><tbody>'+S.bn.map((q,i)=>{const j=judge(q.x,q.tm);return`<tr><th class="num">${j.n}</th><td data-x="${i}"></td><td class="num">${q.co?'次回':hm(T.b0+j.n*MIN)}</td><td><span class="st ${q.co?'no':k>=j.n?'ed':'ok'}">${q.co?'翌年へ繰越':k>=j.n?'処理済み':'受付済み'}</span></td><td><button class="lk" type="button" data-d="${i}">削除</button></td></tr>`}).join('')+'</tbody></table></div>':'<p>この端末から提出された煩悩はありません。<a href="'+R+'tetsuzuki/bonno.html">煩悩を提出する</a></p>';
    $$('[data-x]').forEach(e=>e.textContent=S.bn[e.dataset.x].x);$$('#cls tbody tr').forEach((r,i)=>r.classList.toggle('done',i<k))};
  on.bell.push((t,k,st)=>{draw(t,k);if(st)strike()});
  $('mine').addEventListener('click',e=>{const d=e.target.dataset.d;if(d!=null){S.bn.splice(+d,1);save();draw(now(),bellN(now()))}});
  $('snd').addEventListener('click',()=>{son=!son;try{ac=ac||new(window.AudioContext||window.webkitAudioContext)();ac.resume()}catch(e){}$('snd').setAttribute('aria-pressed',son);$('snd').textContent=son?'鐘の音を止める':'鐘の音を出す';if(son)strike()});
}

/* サイト内検索 */
if($('sr')&&typeof IDX!=='undefined'){const i=$('q'),run=window.runSearch=()=>{const q=i.value.trim().normalize('NFKC').toLowerCase(),w=q.split(/\s+/).filter(Boolean),o=$('sr');o.textContent='';if(!w.length)return;const t=now(),r=IDX.filter(p=>(!p.t||p.t<=t)&&w.every(k=>(p.h+p.b).normalize('NFKC').toLowerCase().includes(k)));
  const c=document.createElement('p');c.textContent=r.length?`「${i.value.trim()}」の検索結果：${r.length}件`:`「${i.value.trim()}」に一致するページはありません。`+(q.includes('猫')?'':'別の言葉でお試しください。');o.append(c);const u=document.createElement('ul');u.className='res';r.forEach(p=>{const l=document.createElement('li'),a=document.createElement('a'),d=document.createElement('p');a.href=p.u;a.textContent=p.h;const n=p.b.normalize('NFKC').toLowerCase().indexOf(w[0]),s=Math.max(0,n-30);d.textContent=(s?'…':'')+p.b.slice(s,s+96)+'…';d.className='s';l.append(a,d);u.append(l)});o.append(u)};
  /* ヘッダーの検索から来たときだけ、その言葉で検索する */
  i.value=store('jc-q',undefined,sessionStorage)||'';store('jc-q','',sessionStorage);run();i.addEventListener('input',()=>{if(!i.value.trim())$('sr').textContent=''})}

/* 職員用の時計 */
if(PREVIEW){const P=[['いま',0],['大晦日19時',T.first+30*MIN],['鐘',T.b0+37*MIN-4000],['年越し直前',T.mid-12000],['年越し後',T.mid+2*HR],['日の出',jst(2027,1,1,6,46)],['交代完了',T.last+HR],['窓口終了後',T.end+HR]],d=document.createElement('details');d.id='pv';d.innerHTML='<summary>試写</summary><div><p><b>試写用の時計</b> <span class="num" id="pvt"></span></p>'+P.map((p,i)=>`<button type="button" data-p="${i}">${p[0]}</button>`).join('')+'<button type="button" data-p="f">60倍速</button><button type="button" data-p="w">天候の見本</button></div>';document.body.append(d);d.open=!!store('jc-pv',undefined,sessionStorage);d.addEventListener('toggle',()=>store('jc-pv',d.open?1:0,sessionStorage));
  const mk=()=>$$('#pv button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.p==='f'?ck.sp===60:b.dataset.p==='w'?!!store('jc-wx',undefined,sessionStorage):+b.dataset.p===(ck.i||0)));mk();
  d.addEventListener('click',e=>{const p=e.target.dataset?.p;if(!p)return;if(p==='w'){store('jc-wx',store('jc-wx',undefined,sessionStorage)?0:1,sessionStorage);location.reload();return}
    if(p==='f'){const t=now();ck={sim:t,real:Date.now(),sp:ck.sp===60?1:60,i:ck.i}}else ck=+p?{sim:P[p][1],real:Date.now(),sp:1,i:+p}:{sp:0,i:0};store('jc-clock',ck,sessionStorage);L={};mk();tick()});
  on.sec.push(t=>{const f=F(t);$('pvt').textContent=`${f.y}年${f.m}月${f.d}日 ${f.h}:${p2(f.i)}:${p2(f.s)}`})}
tick();setInterval(tick,200);
