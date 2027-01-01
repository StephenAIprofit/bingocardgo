"""Build the four idea/list pages:

    /new-years-resolution-ideas/   /ja/kotoshi-no-houfu/
    /bucket-list-ideas/            /ja/yaritaikoto-list/

    python3 scripts/build_newtools.py . && python3 scripts/site_chrome.py .
"""
import html, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from newtools_data import RES_EN, HOUFU_PARTS, HOUFU_EXAMPLES, YOJI, BUCKET

SITE = "https://www.bingocardgo.com"
E = html.escape

LOGO = ('<svg viewBox="0 0 64 64" xmlns="http://www.w3.org/2000/svg"><rect width="64" height="64" rx="16" fill="#1f3a5f"/><g fill="#ffffff" fill-opacity=".9">'
        '<rect x="12" y="12" width="11" height="11" rx="3"/><rect x="26.5" y="12" width="11" height="11" rx="3"/><rect x="41" y="12" width="11" height="11" rx="3"/>'
        '<rect x="12" y="26.5" width="11" height="11" rx="3"/><rect x="41" y="26.5" width="11" height="11" rx="3"/><rect x="12" y="41" width="11" height="11" rx="3"/>'
        '<rect x="26.5" y="41" width="11" height="11" rx="3"/><rect x="41" y="41" width="11" height="11" rx="3"/></g><circle cx="32" cy="32" r="7" fill="#f2b544"/></svg>')

ANALYTICS = '''<script defer src="https://www.pvuv.ai/f.js"
        data-site="TRjdgaAN"
        data-api="https://in.pvuv.ai"></script>
<!-- Clarity tracking code for https://bingocardgo.com/ -->
<script>
    (function(c,l,a,r,i,t,y){
        c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};
        t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i+"?ref=bwt";
        y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);
    })(window, document, "clarity", "script", "zpsslwgmyq");
</script>'''

BASE_CSS = r'''
:root{--c1:#1f3a5f;--c2:#e8eef6;--acc:#c9a24b;--ink:#1d232b;--muted:#5b6672;--line:#d6dde6;--soft:#f3f6fa}
*{box-sizing:border-box}
body{margin:0;font-family:FONT;color:var(--ink);background:#f7f8fa;line-height:1.6}
header{background:#fff;border-bottom:1px solid var(--line)}
.wrap{max-width:1080px;margin:0 auto;padding:0 18px}
.top{display:flex;align-items:center;justify-content:space-between;height:56px}
.logo{display:flex;align-items:center;gap:9px;text-decoration:none;font-family:"Fredoka",sans-serif;font-weight:600;font-size:22px;color:#1f3a5f}.logo svg{width:32px;height:32px}.logo b{color:#e2a33b;font-weight:600}
.top nav{display:flex;align-items:center;margin-left:auto}
.top nav a{color:var(--muted);text-decoration:none;margin-left:16px;font-size:14px;font-weight:700}
.langs{display:flex;gap:2px;margin-left:16px;border:1.5px solid #d6dde6;border-radius:999px;padding:3px}
.langs a{font-family:"Fredoka","M PLUS Rounded 1c",sans-serif;font-weight:600;font-size:13px;text-decoration:none;color:#5b6672;border-radius:999px;padding:3px 9px}
.langs a.on{background:#1f3a5f;color:#fff}
h1,h2,h3,.btn{font-family:HFONT}
h1{font-size:34px;font-weight:600;margin:26px 0 6px;line-height:1.25;color:#1f3a5f}
.lead{color:var(--muted);margin:0 0 20px;max-width:820px}
.lead a,.seo a{color:#1f3a5f}
.app{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:20px;align-items:start}
.panel{background:#fff;border:1px solid var(--line);border-radius:12px;padding:16px;min-width:0}
.panel h2{font-size:18px;margin:0 0 8px;color:#1f3a5f}
label{display:block;font-size:13px;color:var(--muted);margin:10px 0 4px}
input,select,textarea{width:100%;padding:8px 10px;border:1px solid var(--line);border-radius:8px;font:inherit;font-size:14px;background:#fff;color:var(--ink)}
input[type=checkbox]{width:auto}
textarea{resize:vertical;line-height:1.6}
.row{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}
.btn{border:1px solid var(--line);background:#fff;border-radius:8px;padding:9px 13px;font-size:14px;font-weight:600;cursor:pointer;color:var(--ink)}
.btn:hover{border-color:#1f3a5f}.btn.primary{background:#1f3a5f;color:#fff;border-color:#1f3a5f}
.btn.gold{background:#c9a24b;border-color:#c9a24b;color:#fff}
.btn:disabled{opacity:.5;cursor:default}
.btn.link{border:0;background:none;color:var(--muted);text-decoration:underline;padding:4px 0;font-family:inherit;font-size:13px}
.hint{font-size:12px;color:var(--muted);margin-top:6px}
.chips{display:flex;flex-wrap:wrap;gap:6px;margin:4px 0 10px}
.chip{border:1.5px solid var(--line);background:#fff;border-radius:999px;padding:5px 12px;font:inherit;font-size:13px;font-weight:700;color:var(--muted);cursor:pointer}
.chip.on{background:#1f3a5f;border-color:#1f3a5f;color:#fff}
.ideas{max-height:520px;overflow:auto;border:1px solid var(--line);border-radius:10px;padding:0 10px 4px}
.ideas h3{font-size:14px;color:#1f3a5f;margin:0;position:sticky;top:0;background:#fff;padding:12px 0 6px;z-index:1;border-bottom:1px solid #eef1f5}
.ideas ul{list-style:none;margin:0;padding:0}
.idea{display:flex;align-items:center;gap:8px;padding:7px 0;border-bottom:1px solid #eef1f5;font-size:14px}
.idea:last-child{border-bottom:0}
.idea span{flex:1;min-width:0}
.ab{flex:none;width:34px;height:30px;border:1.5px solid var(--line);border-radius:8px;background:#fff;color:#1f3a5f;font-size:16px;font-weight:800;cursor:pointer;line-height:1}
.ab:hover{border-color:#1f3a5f}.ab.in{background:#1f3a5f;border-color:#1f3a5f;color:#fff}
.pick{background:#fdf8ec;border:1.5px solid #e8d7a6;border-radius:10px;padding:8px 12px;margin:0 0 12px}
.pick:empty{display:none}
.pick .idea{border-color:#f1e6c6}
.pick p{margin:4px 0;font-size:12px;color:#8a6d22}
.stage{position:sticky;top:12px}
.count{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap;margin:0 0 8px;font-size:13px;color:var(--muted)}
.count b{font-family:"Fredoka",sans-serif;font-size:26px;color:#1f3a5f;line-height:1}
.bar{height:8px;border-radius:99px;background:#eef1f5;overflow:hidden;margin:0 0 12px}.bar i{display:block;height:100%;background:#c9a24b;width:0}
.add{display:flex;gap:6px}.add input{flex:1}
ol.my{list-style:none;margin:10px 0 0;padding:0;max-height:560px;overflow:auto}
ol.my li{display:flex;align-items:center;gap:6px;padding:5px 0;border-bottom:1px solid #eef1f5;background:#fff}
ol.my li.drag{opacity:.85;box-shadow:0 4px 14px rgba(31,58,95,.18);border-radius:8px}
ol.my .hd{flex:none;width:22px;text-align:center;color:#9aa4ae;cursor:grab;touch-action:none;user-select:none;font-size:15px;letter-spacing:-2px}
ol.my .no{flex:none;width:26px;text-align:right;font-weight:800;color:#1f3a5f;font-size:13px}
ol.my .tx{flex:1;min-width:0;border-color:transparent;padding:6px 7px}
ol.my .tx:focus{border-color:var(--line)}
ol.my li.done .tx{text-decoration:line-through;color:var(--muted)}
ol.my .dt{flex:none;font-size:11px;color:#8a94a0;white-space:nowrap}
ol.my .rm{flex:none;border:0;background:none;color:#9aa4ae;font-size:18px;cursor:pointer;padding:0 4px}
ol.my .rm:hover{color:#b33}
.empty{color:var(--muted);font-size:14px;text-align:center;padding:18px 6px}
.toast{position:fixed;left:50%;bottom:24px;transform:translateX(-50%);background:#1f3a5f;color:#fff;padding:9px 16px;border-radius:9px;font-size:14px;opacity:0;transition:opacity .2s;pointer-events:none;z-index:99}
.toast.on{opacity:1}
section.seo{background:#fff;border:1px solid var(--line);border-radius:12px;padding:20px 22px;margin:24px 0}
section.seo h2{font-size:21px;margin:0 0 8px;color:#1f3a5f}section.seo h3{font-size:16px;margin:16px 0 4px}
footer{color:var(--muted);font-size:13px;text-align:center;padding:24px 0 40px}footer a{color:var(--muted)}
#printArea{display:none}
@media (max-width:900px){.app{grid-template-columns:1fr}.stage{position:static}h1{font-size:25px}.ideas{max-height:420px}}
'''

PRINT_CSS = r'''
@media print{
  @page{size:A4 portrait;margin:10mm}
  body>*{display:none!important}
  #printArea{display:block!important;font-family:FONT;color:#1d232b}
  #printArea *{-webkit-print-color-adjust:exact;print-color-adjust:exact}
  #printArea .pg{break-after:page}
  #printArea .pg:last-child{break-after:auto}
}
'''


def head(lang, path, title, desc, alts, ld, css):
    font = '"M PLUS Rounded 1c","Hiragino Maru Gothic ProN",system-ui,sans-serif' if lang == "ja" else '"Nunito",system-ui,sans-serif'
    hfont = '"M PLUS Rounded 1c","Fredoka",sans-serif' if lang == "ja" else '"Fredoka",sans-serif'
    fonts = ("family=Fredoka:wght@500;600;700&family=M+PLUS+Rounded+1c:wght@400;700;800" if lang == "ja"
             else "family=Fredoka:wght@500;600;700&family=Nunito:wght@400;600;700;800")
    alt = "".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{u}">\n' for l, u in alts)
    allcss = (BASE_CSS + css + PRINT_CSS).replace("HFONT", hfont).replace("FONT", font)
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-K22ZLTQ5"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
</script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{SITE}{path}">
{alt}<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}{path}">
<meta name="theme-color" content="#1f3a5f">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{fonts}&display=swap" rel="stylesheet">
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False)}
</script>
<style>{allcss}</style>
</head>
'''


def header(lang, path, alts):
    home = "/ja/" if lang == "ja" else "/"
    al = "bingocardgo ホーム" if lang == "ja" else "bingocardgo home"
    langs = "".join(
        f'<a href="{u}" hreflang="{l}"' + (' class="on"' if u == path else "") + f'>{"日本語" if l == "ja" else "EN"}</a>'
        for l, u in alts if l != "x-default")
    return (f'<body>\n<header><div class="wrap top"><a class="logo" href="{home}" aria-label="{al}">{LOGO}<span>bingocard<b>go</b></span></a>'
            f'<nav></nav>' + (f'<div class="langs">{langs}</div>' if len(alts) > 2 else '') + '</div></header>\n')


def tail(js, data):
    return (f'<footer class="sf"></footer>\n<div id="printArea"></div>\n<div class="toast" id="toast"></div>\n'
            f'<script>const DATA={json.dumps(data, ensure_ascii=False)};\n{js}\n</script>\n{ANALYTICS}\n</body>\n</html>\n')


def faq_ld(qs):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qs]}


def faq_html(title, qs):
    return f'<section class="seo" id="faq">\n<h2>{title}</h2>\n' + "".join(f"<h3>{E(q)}</h3>\n<p>{a}</p>\n" for q, a in qs) + "</section>\n"


def ideas_html(groups, btn_label):
    out = ['<div class="ideas" id="ideas">']
    for ci, (cat, items) in enumerate(groups.items()):
        out.append(f'<div class="grp" data-c="{ci}"><h3>{E(cat)}</h3><ul>')
        for t in items:
            out.append(f'<li class="idea"><span>{E(t)}</span><button class="ab" type="button" aria-label="{btn_label}">＋</button></li>')
        out.append("</ul></div>")
    out.append("</div>")
    return "".join(out)


def chips_html(groups, all_label):
    return ('<div class="chips" id="chips"><button class="chip on" type="button" data-c="all">' + all_label + '</button>' +
            "".join(f'<button class="chip" type="button" data-c="{i}">{E(c)}</button>' for i, c in enumerate(groups)) + "</div>")


# ---------------------------------------------------------------- shared JS
COMMON_JS = r'''
const $=id=>document.getElementById(id);
const store={get(k){try{return JSON.parse(localStorage.getItem(k))}catch(e){return null}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};
function toast(m){const t=$("toast");t.textContent=m;t.classList.add("on");clearTimeout(toast.h);toast.h=setTimeout(()=>t.classList.remove("on"),1600)}
function copyText(s){const ok=()=>toast(T.copied);if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(s).then(ok,()=>fallback())}else fallback();
  function fallback(){const a=document.createElement("textarea");a.value=s;document.body.appendChild(a);a.select();try{document.execCommand("copy");ok()}catch(e){}a.remove()}}
function esc(s){return String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]))}
function wrapLines(x,text,maxW,maxLines){const cjk=/[　-鿿＀-￯]/.test(text);const parts=cjk?[...text]:text.split(" ");const lines=[];let cur="";
  for(const p of parts){const t=cur?(cjk?cur+p:cur+" "+p):p;if(x.measureText(t).width>maxW&&cur){lines.push(cur);cur=p}else cur=t}if(cur)lines.push(cur);
  if(lines.length>maxLines){lines.length=maxLines;let l=lines[maxLines-1];while(x.measureText(l+"…").width>maxW&&l.length>1)l=l.slice(0,-1);lines[maxLines-1]=l+"…"}return lines}
function rr(x,X,Y,w,h,r){x.beginPath();x.moveTo(X+r,Y);x.arcTo(X+w,Y,X+w,Y+h,r);x.arcTo(X+w,Y+h,X,Y+h,r);x.arcTo(X,Y+h,X,Y,r);x.arcTo(X,Y,X+w,Y,r);x.closePath()}
function download(cv,name){const a=document.createElement("a");a.download=name;a.href=cv.toDataURL("image/png");document.body.appendChild(a);a.click();a.remove()}
/* idea browser: category chips (multi-select), random picks without repeats, add buttons */
const IB={sel:new Set(),seen:new Set()};
function ibInit(onAdd,isIn){
  const chips=$("chips"),box=$("ideas");
  chips.addEventListener("click",e=>{const b=e.target.closest(".chip");if(!b)return;const c=b.dataset.c;
    if(c==="all")IB.sel.clear();else if(IB.sel.has(c))IB.sel.delete(c);else IB.sel.add(c);
    chips.querySelectorAll(".chip").forEach(x=>x.classList.toggle("on",x.dataset.c==="all"?IB.sel.size===0:IB.sel.has(x.dataset.c)));
    box.querySelectorAll(".grp").forEach(g=>g.hidden=IB.sel.size>0&&!IB.sel.has(g.dataset.c));IB.seen.clear()});
  document.addEventListener("click",e=>{const b=e.target.closest(".ab");if(!b)return;const t=b.parentNode.querySelector("span").textContent;onAdd(t);ibMark(isIn)});
  $("rand").addEventListener("click",()=>{
    const all=[...box.querySelectorAll(".grp")].filter(g=>!g.hidden).flatMap(g=>[...g.querySelectorAll(".idea span")].map(s=>s.textContent));
    let pool=all.filter(t=>!IB.seen.has(t)&&!isIn(t));let note="";
    if(pool.length<5){IB.seen.clear();pool=all.filter(t=>!isIn(t));note=T.again}
    const out=[];while(out.length<5&&pool.length){const i=Math.floor(Math.random()*pool.length);out.push(pool.splice(i,1)[0])}
    out.forEach(t=>IB.seen.add(t));
    $("pick").innerHTML=(note?`<p>${note}</p>`:"")+out.map(t=>`<div class="idea"><span>${esc(t)}</span><button class="ab" type="button" aria-label="${T.addAria}">＋</button></div>`).join("");
    ibMark(isIn)});
}
function ibMark(isIn){document.querySelectorAll(".ab").forEach(b=>{const t=b.parentNode.querySelector("span").textContent;const on=isIn(t);b.classList.toggle("in",on);b.textContent=on?T.inMark:T.addMark})}
'''

# ---------------------------------------------------------------- bucket list (EN + JA)
BUCKET_JS = r'''
const MAX=100;
let S=store.get(T.key);if(!S||!Array.isArray(S.items))S={title:T.defTitle,items:[]};
const save=()=>store.set(T.key,S);
const today=()=>{const d=new Date();return d.getFullYear()+"-"+String(d.getMonth()+1).padStart(2,"0")+"-"+String(d.getDate()).padStart(2,"0")};
const fmt=s=>{if(!s)return"";const [y,m,d]=s.split("-").map(Number);return T.lang==="ja"?`${y}/${m}/${d}`:new Date(y,m-1,d).toLocaleDateString("en-US",{month:"short",day:"numeric",year:"numeric"})};
const isIn=t=>S.items.some(x=>x.t===t);
function addItem(t){t=t.trim();if(!t)return;const i=S.items.findIndex(x=>x.t===t);
  if(i>=0){S.items.splice(i,1)}else{if(S.items.length>=MAX){toast(T.full);return}S.items.push({t,d:""})}save();render()}
function render(){
  const L=$("my");const n=S.items.length,done=S.items.filter(x=>x.d).length;
  $("cDone").textContent=done;$("cAll").textContent=n;$("cLeft").textContent=T.left(MAX-n);
  $("barI").style.width=(n?done/n*100:0)+"%";
  L.innerHTML=n?S.items.map((x,i)=>`<li data-i="${i}" class="${x.d?"done":""}"><span class="hd" title="${T.drag}">⋮⋮</span><span class="no">${i+1}</span><input type="checkbox" class="ck" aria-label="${T.doneAria}"${x.d?" checked":""}><input class="tx" value="${esc(x.t)}" maxlength="120"><span class="dt">${fmt(x.d)}</span><button class="rm" type="button" aria-label="${T.remove}">×</button></li>`).join(""):`<li class="empty">${T.empty}</li>`;
  $("addBtn").disabled=n>=MAX;$("own").disabled=n>=MAX;$("own").placeholder=n>=MAX?T.full:T.ownPh;
  ibMark(isIn)}
const L=$("my");
L.addEventListener("change",e=>{const li=e.target.closest("li[data-i]");if(!li)return;const x=S.items[+li.dataset.i];
  if(e.target.classList.contains("ck")){x.d=e.target.checked?today():"";save();render()}});
L.addEventListener("input",e=>{const li=e.target.closest("li[data-i]");if(li&&e.target.classList.contains("tx")){S.items[+li.dataset.i].t=e.target.value;save()}});
L.addEventListener("focusout",e=>{if(e.target.classList&&e.target.classList.contains("tx"))ibMark(isIn)});
L.addEventListener("click",e=>{const b=e.target.closest(".rm");if(!b)return;S.items.splice(+b.closest("li").dataset.i,1);save();render()});
let drag=null;
L.addEventListener("pointerdown",e=>{const h=e.target.closest(".hd");if(!h)return;e.preventDefault();drag=h.closest("li");drag.classList.add("drag");try{h.setPointerCapture(e.pointerId)}catch(_){}});
L.addEventListener("pointermove",e=>{if(!drag)return;const y=e.clientY;let before=null;
  for(const x of L.children){if(x===drag)continue;const r=x.getBoundingClientRect();if(y<r.top+r.height/2){before=x;break}}
  if(before!==drag.nextSibling)L.insertBefore(drag,before);
  const r=L.getBoundingClientRect();if(y<r.top+30)L.scrollTop-=12;else if(y>r.bottom-30)L.scrollTop+=12;
  [...L.children].forEach((x,i)=>{const n=x.querySelector(".no");if(n)n.textContent=i+1})});
const endDrag=()=>{if(!drag)return;drag.classList.remove("drag");const order=[...L.children].map(x=>+x.dataset.i);S.items=order.map(i=>S.items[i]);drag=null;save();render()};
L.addEventListener("pointerup",endDrag);L.addEventListener("pointercancel",endDrag);
$("addBtn").addEventListener("click",()=>{const v=$("own").value;if(v.trim()&&!isIn(v.trim()))addItem(v);$("own").value=""});
$("own").addEventListener("keydown",e=>{if(e.key==="Enter"){e.preventDefault();$("addBtn").click()}});
$("title").value=S.title;$("title").addEventListener("input",e=>{S.title=e.target.value;save()});
$("clear").addEventListener("click",()=>{if(S.items.length&&confirm(T.confirmClear)){S.items=[];save();render()}});
$("copy").addEventListener("click",()=>copyText((S.title||T.defTitle)+"\n"+S.items.map((x,i)=>`${i+1}. ${x.d?"☑":"☐"} ${x.t}${x.d?" ("+fmt(x.d)+")":""}`).join("\n")));
function buildPrint(){const P=$("printArea");const rows=[];for(let i=0;i<100;i++)rows.push(S.items[i]||null);
  const col=(a,b)=>`<table class="bt"><thead><tr><th class="n">${T.pNo}</th><th class="c">✓</th><th>${T.pItem}</th><th class="d">${T.pDate}</th></tr></thead><tbody>`+
    rows.slice(a,b).map((x,k)=>`<tr><td class="n">${a+k+1}</td><td class="c"><i class="${x&&x.d?"on":""}"></i></td><td class="t">${x?esc(x.t):""}</td><td class="d">${x&&x.d?fmt(x.d):""}</td></tr>`).join("")+"</tbody></table>";
  const done=S.items.filter(x=>x.d).length;
  P.innerHTML=[0,50].map(s=>`<div class="pg bpg"><div class="bh"><h1>${esc(S.title||T.defTitle)}</h1><span>${s===0?T.pSub(done,S.items.length):"51–100"}</span></div><div class="cols">${col(s,s+25)}${col(s+25,s+50)}</div><div class="bf">bingocardgo.com</div></div>`).join("")}
$("print").addEventListener("click",()=>{buildPrint();window.print()});
window.addEventListener("beforeprint",buildPrint);
$("png").addEventListener("click",async()=>{try{await document.fonts.ready}catch(e){}
  const W=1080,H=1920,cv=document.createElement("canvas");cv.width=W;cv.height=H;const x=cv.getContext("2d");
  x.fillStyle="#f3f6fa";x.fillRect(0,0,W,H);x.fillStyle="#1f3a5f";x.textAlign="center";x.textBaseline="middle";
  x.font=`700 64px ${T.cFont}`;const tl=wrapLines(x,S.title||T.defTitle,900,2);tl.forEach((l,i)=>x.fillText(l,W/2,250+i*76));
  const n=S.items.length,done=S.items.filter(i=>i.d).length;let y=250+tl.length*76+20;
  x.font=`600 36px ${T.cFont}`;x.fillStyle="#5b6672";x.fillText(T.pSub(done,n),W/2,y);y+=50;
  rr(x,140,y,800,18,9);x.fillStyle="#dfe5ee";x.fill();if(n){rr(x,140,y,Math.max(18,800*done/n),18,9);x.fillStyle="#c9a24b";x.fill()}y+=70;
  x.textAlign="left";const top20=S.items.slice(0,20);const rh=Math.min(66,(H-y-170)/Math.max(top20.length,1));
  top20.forEach((it,i)=>{const Y=y+i*rh;x.beginPath();x.arc(150,Y+rh/2,17,0,Math.PI*2);x.lineWidth=3;x.strokeStyle="#1f3a5f";x.stroke();
    if(it.d){x.fillStyle="#1f3a5f";x.fill();x.strokeStyle="#fff";x.lineWidth=4;x.beginPath();x.moveTo(142,Y+rh/2);x.lineTo(149,Y+rh/2+7);x.lineTo(160,Y+rh/2-7);x.stroke()}
    x.fillStyle=it.d?"#8a94a0":"#1d232b";x.font=`700 30px ${T.cFont}`;x.fillText(String(i+1)+".",190,Y+rh/2);
    x.font=`600 32px ${T.cFont}`;const l=wrapLines(x,it.t,760,1)[0]||"";x.fillText(l,250,Y+rh/2);
    if(it.d){const w=x.measureText(l).width;x.strokeStyle="#8a94a0";x.lineWidth=2;x.beginPath();x.moveTo(250,Y+rh/2+2);x.lineTo(250+w,Y+rh/2+2);x.stroke()}});
  if(n>20){x.fillStyle="#5b6672";x.font=`600 28px ${T.cFont}`;x.textAlign="center";x.fillText(T.more(n-20),W/2,y+20*rh+30)}
  x.fillStyle="#9aa4ae";x.font=`600 26px ${T.cFont}`;x.textAlign="center";x.fillText("bingocardgo.com",W/2,H-80);
  download(cv,T.pngName)});
ibInit(addItem,isIn);render();
'''

BUCKET_CSS = r'''
@media print{
  #printArea .bpg{height:276mm;display:flex;flex-direction:column}
  #printArea .bh{display:flex;align-items:baseline;justify-content:space-between;border-bottom:2px solid #1f3a5f;margin:0 0 3mm;padding-bottom:1.5mm}
  #printArea .bh h1{font-family:HFONT;font-size:19pt;color:#1f3a5f;margin:0}
  #printArea .bh span{font-size:9pt;color:#5b6672}
  #printArea .cols{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:5mm;flex:1}
  #printArea table.bt{width:100%;border-collapse:collapse;table-layout:fixed;font-size:9pt;height:100%}
  #printArea table.bt th{font-size:7.5pt;color:#5b6672;text-align:left;border-bottom:1px solid #1f3a5f;padding:0 1mm 1mm;height:5mm}
  #printArea table.bt td{border-bottom:1px solid #c9d2dc;padding:0 1mm;height:9.4mm;vertical-align:middle;overflow:hidden;white-space:nowrap;text-overflow:ellipsis}
  #printArea .n{width:8mm;text-align:right;color:#1f3a5f;font-weight:800}
  #printArea .c{width:7mm;text-align:center}
  #printArea .c i{display:inline-block;width:3.6mm;height:3.6mm;border:1.2px solid #1f3a5f;border-radius:1mm;vertical-align:middle}
  #printArea .c i.on{background:#1f3a5f}
  #printArea .d{width:19mm;font-size:7.5pt;color:#5b6672}
  #printArea .bf{text-align:center;font-size:7pt;color:#9aa4ae;margin-top:2mm}
}
'''


def bucket_page(lang):
    if lang == "en":
        path, pair = "/bucket-list-ideas/", "/ja/yaritaikoto-list/"
        alts = [("en", path), ("ja", pair), ("x-default", path)]
    else:
        path, pair = "/ja/yaritaikoto-list/", "/bucket-list-ideas/"
        alts = [("en", pair), ("ja", path), ("x-default", pair)]
    groups = BUCKET[lang]
    total = sum(len(v) for v in groups.values())
    if lang == "en":
        title = f"Bucket List Ideas: {total} Ideas + Free Bucket List Maker & Printable"
        desc = f"{total} bucket list ideas in 10 categories. Build your own list of up to 100, tick items off with the date, then print it or save it as a phone wallpaper."
        h1 = f"{total} Bucket List Ideas + Make Your Own List of 100"
        lead = (f"Browse {total} bucket list ideas, tap <b>＋</b> on the ones you want, or write your own. Your list is numbered up to 100, you can drag to reorder, "
                "and ticking an item records the date you did it. Print it on two pages or save the first 20 as a phone wallpaper. "
                'Your list stays in this browser. Planning the year instead? Try the <a href="/new-years-resolution-ideas/">resolution ideas list</a> or the <a href="/">goal bingo card maker</a>.')
        T = dict(lang="en", key="bucket_en", defTitle="My Bucket List", copied="Copied", again="You've seen every idea in these categories, so the picks start over.",
                 addAria="Add to my list", inMark="✓", addMark="＋", full="Your list has 100 items", left="__LEFT__", drag="Drag to reorder", doneAria="Done",
                 remove="Remove", empty="Tap ＋ on an idea, or type your own below.", ownPh="Write your own…", confirmClear="Remove every item from your list?",
                 pNo="#", pItem="Bucket list", pDate="Done on", pSub="__PSUB__", cFont="Nunito,Arial,sans-serif", more="__MORE__", pngName="bucket-list-wallpaper.png")
        ui = dict(browse="1. Pick ideas", all="All", rand="Give me 5 random ideas", my="2. My bucket list", done="done", of="items", add="Add",
                  title="List title", print="Print (2 pages, A4)", png="Phone wallpaper (PNG)", copy="Copy as text", clear="Clear list",
                  hint="Drag ⋮⋮ to reorder. Saved in this browser only.")
        seo_title = f"All {total} bucket list ideas"
        tips = '''<section class="seo" id="how">
<h2>How to write a bucket list you will actually use</h2>
<h3>Mix big and small</h3>
<p>A list with only once-in-a-lifetime trips can sit untouched for years. Put a few things you could do this month next to the big ones, such as a sunrise walk, a new recipe or a concert, so you keep ticking items off.</p>
<h3>Be specific</h3>
<p>"Travel more" is hard to tick. "Take an overnight train" or "Visit Iceland's hot springs" has a clear finish line. Edit any idea on your list to make it your own.</p>
<h3>Put the next one on the calendar</h3>
<p>Pick one item each season and give it a date. Turn this year's picks into <a href="/">a goal bingo card</a>, or track the small steps in the <a href="/habit-tracker/">habit tracker</a>.</p>
<h3>Look back</h3>
<p>Ticking an item saves the date. Over time the list becomes a record of what you did, not only what you want to do.</p>
</section>
'''
        faq_t = "Bucket list FAQ"
        qs = [("What is a bucket list?", "A list of things you want to do, see or learn in your life. Some people write exactly 100 items; you can keep it shorter."),
              ("How many items should a bucket list have?", "Any number works. This maker numbers your list up to 100, which is a common target. Start with 20 and add more as ideas come."),
              ("Is my list saved?", "Yes, in this browser on this device. Nothing is sent to a server. To move it to another device, copy it as text or print it."),
              ("Can I print a blank bucket list template?", "Yes. Print with an empty list and you get a numbered 1–100 template on two A4 pages, with a tick box and a date column."),
              ("Is it free?", "Yes, no sign-up and no watermark.")]
    else:
        title = f"やりたいことリスト100｜例{total}個から選んで作れる無料テンプレート（印刷・スマホ保存）"
        desc = f"やりたいことリスト100を無料で作成。旅行・体験・学び・お金など10ジャンル{total}個の例から＋で追加、自分で書くことも。達成日つきでチェックでき、A4で印刷（100行テンプレート）やスマホ壁紙として保存できます。登録不要。"
        h1 = f"やりたいことリスト100｜例{total}個から選んで作れる無料テンプレート"
        lead = (f"10ジャンル{total}個の例から、気になるものを<b>＋</b>で追加するか、自分で書き足してください。リストは1〜100まで自動で番号がつき、ドラッグで並べ替えできます。"
                "チェックすると達成日が記録されます。A4で2枚の100行テンプレートとして印刷したり、最初の20個をスマホの壁紙として保存したりできます。"
                'データはこのブラウザにだけ保存されます。今年の目標を立てるなら<a href="/ja/kotoshi-no-houfu/">今年の抱負 例文</a>や<a href="/ja/mandala-chart/">マンダラチャート</a>もどうぞ。')
        T = dict(lang="ja", key="yaritai_ja", defTitle="やりたいことリスト100", copied="コピーしました", again="このジャンルの例をひと通り表示したので、最初から選び直します。",
                 addAria="リストに追加", inMark="✓", addMark="＋", full="リストが100個になりました", left="__LEFT__", drag="ドラッグで並べ替え", doneAria="達成",
                 remove="削除", empty="例の＋を押すか、下の欄に自分で書いて追加してください。", ownPh="自分のやりたいことを書く…", confirmClear="リストをすべて削除しますか？",
                 pNo="No.", pItem="やりたいこと", pDate="達成日", pSub="__PSUB__", cFont='"M PLUS Rounded 1c",sans-serif', more="__MORE__", pngName="yaritaikoto-list.png")
        ui = dict(browse="1. 例から選ぶ", all="すべて", rand="ランダムに5つ表示", my="2. わたしのやりたいことリスト", done="達成", of="個", add="追加",
                  title="タイトル", print="印刷する（A4・2枚）", png="スマホ壁紙で保存（PNG）", copy="テキストでコピー", clear="リストを消す",
                  hint="⋮⋮ をドラッグして並べ替え。このブラウザにだけ保存されます。")
        seo_title = f"やりたいことリストの例{total}個"
        tips = '''<section class="seo" id="how">
<h2>やりたいことリスト100の書き方</h2>
<h3>大きなことと小さなことを混ぜる</h3>
<p>「世界一周」のような大きな夢だけだと、何年も進まないことがあります。「ホタルを見に行く」「ひとりで映画館に行く」など、今月できることも混ぜると、チェックが増えて続けやすくなります。</p>
<h3>具体的に書く</h3>
<p>「旅行をする」より「寝台列車に乗る」「屋久島の縄文杉に会いに行く」のほうが、達成したかどうかがはっきりします。追加した例は、クリックして自由に書き換えられます。</p>
<h3>100個出なくても大丈夫</h3>
<p>最初は20〜30個で十分です。思いついたときに書き足していけば、自然と増えていきます。</p>
<h3>今年やることを決める</h3>
<p>リストから今年やることを選んだら、<a href="/ja/mandala-chart/">マンダラチャート</a>で行動に分けたり、<a href="/ja/vision-board/">ビジョンボード</a>にして毎日目に入るようにしたりするのもおすすめです。</p>
</section>
'''
        faq_t = "よくある質問"
        qs = [("やりたいことリストは何個書けばいいですか？", "決まりはありませんが、100個を目標にする人が多いです。このページでは最大100個まで番号つきで管理できます。"),
              ("データはどこに保存されますか？", "お使いのブラウザ内にだけ保存され、サーバーには送られません。別の端末に移すときは、テキストでコピーするか印刷してください。"),
              ("空欄のテンプレートだけ印刷できますか？", "はい。リストが空のまま印刷すると、1〜100の番号・チェック欄・達成日欄のついたA4・2枚の記入用テンプレートになります。"),
              ("スマホでも使えますか？", "はい。スマホでも追加・チェック・並べ替えができ、壁紙用の画像として保存できます。"),
              ("無料ですか？", "はい、登録不要で無料です。")]
    js_T = json.dumps(T, ensure_ascii=False)
    if lang == "en":
        js_T = js_T.replace('"__LEFT__"', 'n=>n+" spots left"').replace('"__PSUB__"', '(d,n)=>d+" of "+n+" done"').replace('"__MORE__"', 'n=>"+ "+n+" more on my list"')
    else:
        js_T = js_T.replace('"__LEFT__"', 'n=>"あと"+n+"個追加できます"').replace('"__PSUB__"', '(d,n)=>n+"個中 "+d+"個 達成"').replace('"__MORE__"', 'n=>"ほか"+n+"個"')
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebApplication", "name": h1, "applicationCategory": "LifestyleApplication", "operatingSystem": "Any",
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD" if lang == "en" else "JPY"}, "description": desc}, faq_ld(qs)]}
    body = f'''<main class="wrap">
<h1>{h1}</h1>
<p class="lead">{lead}</p>
<div class="app">
<div class="panel">
  <h2>{ui["browse"]}</h2>
  {chips_html(groups, ui["all"])}
  <button class="btn gold" type="button" id="rand">{ui["rand"]}</button>
  <div class="pick" id="pick" style="margin-top:10px"></div>
  {ideas_html(groups, T["addAria"])}
</div>
<div class="panel stage">
  <h2>{ui["my"]}</h2>
  <label for="title">{ui["title"]}</label><input id="title" maxlength="60">
  <div class="count" style="margin-top:12px"><span><b id="cDone">0</b> / <span id="cAll">0</span> {ui["done"]}</span><span id="cLeft"></span></div>
  <div class="bar"><i id="barI"></i></div>
  <div class="add"><input id="own" maxlength="120"><button class="btn primary" type="button" id="addBtn">{ui["add"]}</button></div>
  <ol class="my" id="my"></ol>
  <div class="hint">{ui["hint"]}</div>
  <div class="row"><button class="btn primary" type="button" id="print">{ui["print"]}</button><button class="btn" type="button" id="png">{ui["png"]}</button>
  <button class="btn" type="button" id="copy">{ui["copy"]}</button><button class="btn link" type="button" id="clear">{ui["clear"]}</button></div>
</div>
</div>
{tips}{faq_html(faq_t, qs)}</main>
'''
    js = "const T=" + js_T + ";\n" + COMMON_JS + BUCKET_JS
    return path, head(lang, path, title, desc, alts, ld, BUCKET_CSS) + header(lang, path, alts) + body + tail(js, {})


# ---------------------------------------------------------------- resolution ideas (EN)
RES_JS = r'''
const MAX=10;
let S=store.get(T.key);if(!S||!Array.isArray(S.items))S={title:T.defTitle,items:[]};
const save=()=>store.set(T.key,S);
const isIn=t=>S.items.some(x=>x.t===t);
function addItem(t){t=t.trim();if(!t)return;const i=S.items.findIndex(x=>x.t===t);
  if(i>=0)S.items.splice(i,1);else{if(S.items.length>=MAX){toast(T.full);return}S.items.push({t})}save();render()}
function lc(s){return s?s[0].toLowerCase()+s.slice(1):s}
function render(){const L=$("my"),n=S.items.length;$("cAll").textContent=n;
  L.innerHTML=n?S.items.map((x,i)=>`<li data-i="${i}"><div class="r1"><span class="no">${i+1}</span><input class="tx" value="${esc(x.t)}" maxlength="140"><button class="sp btn link" type="button">${T.spec}</button><button class="rm" type="button" aria-label="Remove">×</button></div>
    <div class="spec" hidden><span>I will</span><input class="sa" value="${esc(lc(x.t))}"><span>every</span><input class="sb" placeholder="day / week / Monday"><span>until</span><input class="sc" placeholder="Dec 31 / June"><button class="btn primary ap" type="button">Use this</button></div></li>`).join(""):`<li class="empty">${T.empty}</li>`;
  $("addBtn").disabled=n>=MAX;$("own").disabled=n>=MAX;$("own").placeholder=n>=MAX?T.full:"Write your own…";ibMark(isIn)}
const L=$("my");
L.addEventListener("input",e=>{const li=e.target.closest("li[data-i]");if(li&&e.target.classList.contains("tx")){S.items[+li.dataset.i].t=e.target.value;save()}});
L.addEventListener("focusout",e=>{if(e.target.classList&&e.target.classList.contains("tx"))ibMark(isIn)});
L.addEventListener("click",e=>{const li=e.target.closest("li[data-i]");if(!li)return;const i=+li.dataset.i;
  if(e.target.closest(".rm")){S.items.splice(i,1);save();render()}
  else if(e.target.closest(".sp")){const s=li.querySelector(".spec");s.hidden=!s.hidden;if(!s.hidden)li.querySelector(".sb").focus()}
  else if(e.target.closest(".ap")){const a=li.querySelector(".sa").value.trim(),b=li.querySelector(".sb").value.trim(),c=li.querySelector(".sc").value.trim();
    if(!a)return;S.items[i].t="I will "+a+(b?" every "+b:"")+(c?" until "+c:"");save();render()}});
$("addBtn").addEventListener("click",()=>{const v=$("own").value;if(v.trim()&&!isIn(v.trim()))addItem(v);$("own").value=""});
$("own").addEventListener("keydown",e=>{if(e.key==="Enter"){e.preventDefault();$("addBtn").click()}});
$("title").value=S.title;$("title").addEventListener("input",e=>{S.title=e.target.value;save()});
$("copy").addEventListener("click",()=>copyText((S.title||T.defTitle)+"\n"+S.items.map((x,i)=>`${i+1}. ${x.t}`).join("\n")));
function bingoUrl(){const g=S.items.map(x=>x.t.trim()).filter(Boolean);const size=g.length<=9?3:4;const cells=Array.from({length:size*size},(_,i)=>g[i]||"");
  const s={t:S.title||T.defTitle,s:size,c:cells,d:"0".repeat(size*size),k:0,l:1};return "/#"+btoa(unescape(encodeURIComponent(JSON.stringify(s))))}
$("bingo").addEventListener("click",()=>{if(!S.items.length){toast(T.empty);return}window.dataLayer=window.dataLayer||[];window.dataLayer.push({event:"res_to_bingo",n:S.items.length});location.href=bingoUrl()});
function buildPrint(){const rows=[];for(let i=0;i<10;i++)rows.push(S.items[i]?S.items[i].t:"");
  $("printArea").innerHTML=`<div class="pg rpg"><h1>${esc(S.title||T.defTitle)}</h1><ol>${rows.map(t=>`<li><span>${esc(t)}</span></li>`).join("")}</ol><div class="sig"><span>Signed</span><span>Date</span></div><div class="rf">bingocardgo.com</div></div>`}
$("print").addEventListener("click",()=>{buildPrint();window.print()});window.addEventListener("beforeprint",buildPrint);
$("png").addEventListener("click",async()=>{try{await document.fonts.ready}catch(e){}
  const W=1080,H=1350,cv=document.createElement("canvas");cv.width=W;cv.height=H;const x=cv.getContext("2d");
  x.fillStyle="#1f3a5f";x.fillRect(0,0,W,H);x.fillStyle="#fff";rr(x,50,50,W-100,H-100,36);x.fill();
  x.fillStyle="#1f3a5f";x.textAlign="center";x.textBaseline="middle";x.font='600 66px Fredoka,Arial';x.fillText(S.title||T.defTitle,W/2,170);
  x.fillStyle="#c9a24b";x.fillRect(W/2-60,225,120,6);
  const g=S.items.length?S.items:[{t:""}];const top=290,rh=Math.min(92,(H-top-170)/Math.max(g.length,1));x.textAlign="left";
  g.forEach((it,i)=>{const Y=top+i*rh;x.fillStyle="#c9a24b";x.font='600 40px Fredoka,Arial';x.fillText(String(i+1),130,Y+rh/2);
    x.fillStyle="#1d232b";x.font='700 34px Nunito,Arial';const ls=wrapLines(x,it.t,760,2);ls.forEach((l,k)=>x.fillText(l,195,Y+rh/2+(k-(ls.length-1)/2)*40))});
  x.fillStyle="#9aa4ae";x.font='600 26px Nunito,Arial';x.textAlign="center";x.fillText("bingocardgo.com",W/2,H-100);download(cv,"my-2027-resolutions.png")});
ibInit(addItem,isIn);render();
'''

RES_CSS = r'''
ol.my li{flex-direction:column;align-items:stretch;gap:0}
ol.my .r1{display:flex;align-items:center;gap:6px}
ol.my .sp{flex:none;font-size:12px}
ol.my li .spec[hidden]{display:none}
.spec{display:grid;grid-template-columns:auto minmax(0,1fr);align-items:center;gap:6px 8px;font-size:13px;color:var(--muted);padding:6px 0 8px 32px}
.spec input{padding:5px 7px;font-size:13px}
.spec .btn{padding:5px 11px;grid-column:2;justify-self:start}
.bingo-note{font-size:12px;color:var(--muted);margin-top:6px}
@media print{
  @page{size:auto;margin:14mm}
  #printArea .rpg{display:flex;flex-direction:column;min-height:255mm}
  #printArea .rpg h1{font-family:HFONT;font-size:28pt;color:#1f3a5f;text-align:center;margin:4mm 0 8mm}
  #printArea .rpg ol{margin:0;padding:0 0 0 12mm;flex:1;font-size:13pt}
  #printArea .rpg li{border-bottom:1px solid #c9d2dc;height:19mm;display:list-item;padding-top:9mm;color:#1d232b}
  #printArea .rpg li::marker{color:#c9a24b;font-weight:800}
  #printArea .sig{display:flex;gap:12mm;margin-top:10mm;font-size:10pt;color:#5b6672}
  #printArea .sig span{flex:1;border-top:1px solid #1d232b;padding-top:1.5mm}
  #printArea .rf{text-align:center;font-size:8pt;color:#9aa4ae;margin-top:5mm}
}
'''


def res_page():
    path = "/new-years-resolution-ideas/"
    alts = [("en", path), ("ja", "/ja/kotoshi-no-houfu/"), ("x-default", path)]
    total = sum(len(v) for v in RES_EN.values())
    title = f"New Year's Resolution Ideas 2027: {total} Ideas + Free Printable List"
    desc = (f"{total} New Year's resolution ideas for 2027 in 10 categories. Get 5 random picks, save your top 10, "
            "then print them or turn them into a bingo card. Free.")
    h1 = f"{total} New Year's Resolution Ideas for 2027"
    lead = ("Filter by category or get 5 random ideas, then tap <b>♡</b> to save the ones you like. Edit any idea, use the <b>I will … every … until …</b> "
            'helper to make it specific, and print your list on one page, save it as an image, or send it straight to the <a href="/">goal bingo card maker</a>.')
    T = dict(key="res_en", defTitle="My 2027 Resolutions", copied="Copied", again="You've seen every idea in these categories, so the picks start over.",
             addAria="Save to my resolutions", inMark="♥", addMark="♡", full="You have 10 resolutions. Remove one to add another.",
             empty="Tap ♡ on an idea, or type your own below.", spec="Make it specific")
    qs = [("How many New Year's resolutions should I make?", "Fewer is easier to keep. Three to five is a good number; this list holds up to 10."),
          ("How do I make a resolution I'll keep?", "Make it specific and measurable: say what you will do, how often, and until when. \"I will walk 30 minutes every weekday until June\" is easier to check than \"get fit\"."),
          ("Can I turn my resolutions into a bingo card?", "Yes. Tap \"Make a bingo card\" and your resolutions open in the goal bingo maker: up to 9 on a 3×3 card, 10 on a 4×4 card with spaces left for your own goals."),
          ("Is my list saved?", "Yes, in this browser on this device. Nothing is sent to a server."),
          ("Is it free?", "Yes, no sign-up and no watermark.")]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebApplication", "name": h1, "applicationCategory": "LifestyleApplication", "operatingSystem": "Any",
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "description": desc}, faq_ld(qs)]}
    tips = '''<section class="seo" id="how">
<h2>How to pick New Year's resolutions you'll keep</h2>
<h3>Choose a few</h3>
<p>Ten resolutions at once is a lot to keep track of. Pick the three to five that matter most this year and keep the rest for later.</p>
<h3>Make each one specific</h3>
<p>Write what you will do, how often and until when: "I will read 20 pages every night until the end of March". You can tell each week whether you did it.</p>
<h3>Plan the first step</h3>
<p>Decide what you will do in the first week of January. Booking a class, buying running shoes or setting up an automatic transfer gets a resolution moving.</p>
<h3>Track it and review it</h3>
<p>Tick the days in the <a href="/habit-tracker/">habit tracker</a>, turn your list into a <a href="/">goal bingo card</a>, or score the areas of your life on the <a href="/wheel-of-life/">wheel of life</a> before you choose. If one resolution stops fitting your life in March, change it rather than drop it.</p>
</section>
'''
    body = f'''<main class="wrap">
<h1>{h1}</h1>
<p class="lead">{lead}</p>
<div class="app">
<div class="panel">
  <h2>1. Find ideas</h2>
  {chips_html(RES_EN, "All")}
  <button class="btn gold" type="button" id="rand">Give me 5 ideas</button>
  <div class="pick" id="pick" style="margin-top:10px"></div>
  {ideas_html(RES_EN, T["addAria"])}
</div>
<div class="panel stage">
  <h2>2. My 2027 resolutions</h2>
  <label for="title">Title</label><input id="title" maxlength="60">
  <div class="count" style="margin-top:12px"><span><b id="cAll">0</b> / 10</span></div>
  <div class="add"><input id="own" maxlength="140"><button class="btn primary" type="button" id="addBtn">Add</button></div>
  <ol class="my" id="my"></ol>
  <div class="hint">Click a resolution to edit it. Saved in this browser only.</div>
  <div class="row"><button class="btn gold" type="button" id="bingo">Make a bingo card</button><button class="btn primary" type="button" id="print">Print (1 page)</button>
  <button class="btn" type="button" id="png">Save as image</button><button class="btn" type="button" id="copy">Copy as text</button></div>
  <div class="bingo-note">The bingo card opens with your resolutions filled in: 3×3 for up to 9, 4×4 for 10.</div>
</div>
</div>
{tips}{faq_html("New Year's resolution FAQ", qs)}</main>
'''
    js = "const T=" + json.dumps(T, ensure_ascii=False) + ";\n" + COMMON_JS + RES_JS
    return path, head("en", path, title, desc, alts, ld, RES_CSS) + header("en", path, alts) + body + tail(js, {})


# ---------------------------------------------------------------- 今年の抱負 (JA)
HOUFU_JS = r'''
const P=DATA.parts;const TPL={
 intro:{w:p=>`今年の抱負は「${p[0]}」です。`,s:p=>`今年の抱負は、${p[1]}ことです。`,l:p=>`〇〇です。今年の抱負は「${p[0]}」です。昨年は${p[3]}。そこで今年は、${p[1]}ことを目標にします。具体的には、${p[2]}を続けていきます。どうぞよろしくお願いします。`},
 nenga:{w:p=>`今年は「${p[0]}」の一年にします。`,s:p=>`本年は${p[1]}一年にしたいと思います。`,l:p=>`新年あけましておめでとうございます。旧年中は大変お世話になりました。昨年は${p[3]}。本年は「${p[0]}」を抱負に、${p[1]}一年にしたいと思います。本年もどうぞよろしくお願いいたします。`},
 sns:{w:p=>`2027年の抱負は「${p[0]}」。`,s:p=>`2027年の目標は${p[1]}こと。まずは${p[2]}から始めます。`,l:p=>`2027年の抱負は「${p[0]}」。去年は${p[3]}。今年は${p[1]}ことを目標に、${p[2]}を続けます。1年後にここで振り返ります。#今年の抱負 #2027年の目標`},
 speech:{w:p=>`私の今年の抱負は「${p[0]}」です。`,s:p=>`今年の抱負は「${p[0]}」です。${p[1]}ために、${p[2]}を続けます。`,l:p=>`私の今年の抱負は「${p[0]}」です。昨年は${p[3]}。そこで今年は、${p[1]}ことを目標にします。具体的には、${p[2]}を続けていきます。一年後に「やってよかった」と言えるよう、一日一日を大切にしていきます。`}};
let last=-1;
function gen(){const f=$("gField").value,list=P[f];let i;do{i=Math.floor(Math.random()*list.length)}while(list.length>1&&i===last);last=i;
  const p=list[i];const s=TPL[$("gScene").value][$("gLen").value](p);$("gOut").value=s;$("gOut").dataset.short=p[0];count()}
function count(){const n=[...$("gOut").value.replace(/\s/g,"")].length;$("gCnt").textContent=`${n}文字・読み上げ約${Math.max(1,Math.round(n/5))}秒`}
["gScene","gLen","gField"].forEach(id=>$(id).addEventListener("change",gen));
$("gNew").addEventListener("click",gen);$("gOut").addEventListener("input",count);
$("gCopy").addEventListener("click",()=>copyText($("gOut").value));
$("gUse").addEventListener("click",()=>{setWord($("gOut").dataset.short||"");document.getElementById("sheet").scrollIntoView({behavior:"smooth",block:"start"})});
document.addEventListener("click",e=>{const li=e.target.closest(".ex li");if(li){copyText(li.textContent)}const y=e.target.closest("[data-yoji]");if(y){setWord(y.dataset.yoji);document.getElementById("sheet").scrollIntoView({behavior:"smooth",block:"start"})}});
/* sheet */
const F=["sName","sWord","sG1","sG2","sG3","sWhy","sAct"];
let S=store.get("houfu_ja")||{};
F.forEach(id=>{$(id).value=S[id]||"";$(id).addEventListener("input",()=>{S[id]=$(id).value;store.set("houfu_ja",S);draw()})});
function setWord(w){if(!w)return;$("sWord").value=w;S.sWord=w;store.set("houfu_ja",S);draw();toast("シートに入れました")}
function sheetHTML(){const v=id=>esc($(id).value);const lines=s=>esc(s).split("\n").map(l=>`<div class="ln">${l}</div>`).join("");
  return `<div class="sh"><div class="sh-y">2027</div><div class="sh-t">今年の抱負</div><div class="sh-n">${v("sName")?"名前　"+v("sName"):"名前"}</div>
  <div class="sh-w">${v("sWord")}</div>
  <div class="sh-h">今年の3つの目標</div><ol class="sh-g"><li>${v("sG1")}</li><li>${v("sG2")}</li><li>${v("sG3")}</li></ol>
  <div class="sh-h">そう決めた理由</div><div class="sh-b">${lines($("sWhy").value)}<div class="ln"></div><div class="ln"></div></div>
  <div class="sh-h">そのためにやること</div><div class="sh-b">${lines($("sAct").value)}<div class="ln"></div><div class="ln"></div></div>
  <div class="sh-f">bingocardgo.com</div></div>`}
function draw(){$("prev").innerHTML=sheetHTML();fit()}
function fit(){const w=$("prevBox").clientWidth;$("prev").style.transform=`scale(${w/794})`;$("prevBox").style.height=(1123*w/794)+"px"}
window.addEventListener("resize",fit);
function buildPrint(){$("printArea").innerHTML=`<div class="pg">${sheetHTML()}</div>`}
$("sPrint").addEventListener("click",()=>{buildPrint();window.print()});window.addEventListener("beforeprint",buildPrint);
$("sClear").addEventListener("click",()=>{F.forEach(id=>$(id).value="");S={};store.set("houfu_ja",S);draw()});
$("sPng").addEventListener("click",async()=>{try{await document.fonts.ready}catch(e){}
  const W=1240,H=1754,cv=document.createElement("canvas");cv.width=W;cv.height=H;const x=cv.getContext("2d");const k=W/794;const F2='"M PLUS Rounded 1c",sans-serif';
  x.fillStyle="#fff";x.fillRect(0,0,W,H);x.strokeStyle="#1f3a5f";x.lineWidth=6;rr(x,40,40,W-80,H-80,20);x.stroke();
  x.textBaseline="middle";x.fillStyle="#c9a24b";x.font=`800 ${34}px ${F2}`;x.textAlign="left";x.fillText("2027",110,140);
  x.fillStyle="#1f3a5f";x.font=`800 ${70}px ${F2}`;x.textAlign="center";x.fillText("今年の抱負",W/2,150);
  x.fillStyle="#5b6672";x.font=`700 26px ${F2}`;x.textAlign="right";x.fillText($("sName").value?"名前　"+$("sName").value:"",W-110,240);
  x.strokeStyle="#c9a24b";x.lineWidth=3;rr(x,110,280,W-220,260,16);x.stroke();
  const wd=$("sWord").value;x.fillStyle="#1f3a5f";x.textAlign="center";let fs=wd.length<=4?150:wd.length<=8?96:60;x.font=`800 ${fs}px ${F2}`;
  wrapLines(x,wd,W-300,2).forEach((l,i,a)=>x.fillText(l,W/2,410+(i-(a.length-1)/2)*(fs+10)));
  let y=610;const hd=t=>{x.textAlign="left";x.fillStyle="#1f3a5f";x.font=`800 32px ${F2}`;x.fillText(t,110,y);x.fillStyle="#c9a24b";x.fillRect(110,y+28,70,5);y+=70};
  const ln=(t,n)=>{x.font=`700 30px ${F2}`;x.fillStyle="#1d232b";const ls=[];(t||"").split("\n").forEach(p=>wrapLines(x,p,W-260,3).forEach(l=>ls.push(l)));
    for(let i=0;i<n;i++){x.textAlign="left";if(ls[i])x.fillText(ls[i],130,y+i*62);x.strokeStyle="#c9d2dc";x.lineWidth=2;x.beginPath();x.moveTo(110,y+i*62+28);x.lineTo(W-110,y+i*62+28);x.stroke()}y+=n*62+40};
  hd("今年の3つの目標");["sG1","sG2","sG3"].forEach((id,i)=>{x.textAlign="left";x.fillStyle="#c9a24b";x.font=`800 32px ${F2}`;x.fillText(String(i+1),118,y);
    x.fillStyle="#1d232b";x.font=`700 30px ${F2}`;x.fillText(wrapLines(x,$(id).value,W-300,1)[0]||"",165,y);x.strokeStyle="#c9d2dc";x.lineWidth=2;x.beginPath();x.moveTo(110,y+28);x.lineTo(W-110,y+28);x.stroke();y+=66});y+=40;
  hd("そう決めた理由");ln($("sWhy").value,4);hd("そのためにやること");ln($("sAct").value,4);
  x.fillStyle="#9aa4ae";x.font=`600 22px ${F2}`;x.textAlign="center";x.fillText("bingocardgo.com",W/2,H-80);download(cv,"kotoshi-no-houfu-2027.png")});
gen();draw();
'''

HOUFU_CSS = r'''
.gen{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
#gOut{min-height:130px;font-size:16px;margin-top:12px}
.cnt{font-size:12px;color:var(--muted);margin-top:4px}
.ex{columns:2;column-gap:28px;padding-left:1.4em;margin:6px 0 0}
.ex li{break-inside:avoid;margin:0 0 6px;cursor:pointer}
.ex li:hover{color:#1f3a5f;text-decoration:underline}
table.yj{width:100%;border-collapse:collapse;font-size:14px}
table.yj td{border-bottom:1px solid #eef1f5;padding:7px 6px;vertical-align:top}
table.yj td:first-child{font-weight:800;color:#1f3a5f;white-space:nowrap;font-size:16px}
table.yj td:last-child{width:1%;white-space:nowrap}
table.yj .btn{padding:4px 9px;font-size:12px}
.sform{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:20px;align-items:start}
.prevBox{position:relative;overflow:hidden;border:1px solid var(--line);border-radius:6px;background:#fff}
#prev{width:794px;height:1123px;transform-origin:0 0;position:absolute;left:0;top:0}
.sh{width:794px;height:1123px;padding:56px 64px;position:relative;font-family:"M PLUS Rounded 1c",sans-serif;color:#1d232b;border:4px solid #1f3a5f;border-radius:14px;background:#fff}
.sh-y{position:absolute;left:64px;top:62px;color:#c9a24b;font-weight:800;font-size:22px}
.sh-t{text-align:center;font-weight:800;font-size:46px;color:#1f3a5f;line-height:1.2}
.sh-n{text-align:right;color:#5b6672;font-weight:700;font-size:16px;margin:14px 0 10px;border-bottom:1px solid #c9d2dc;padding-bottom:4px;width:300px;margin-left:auto}
.sh-w{border:2px solid #c9a24b;border-radius:12px;height:170px;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:64px;color:#1f3a5f;text-align:center;line-height:1.15;padding:0 16px;word-break:auto-phrase}
.sh-h{font-weight:800;font-size:20px;color:#1f3a5f;margin:26px 0 8px;padding-bottom:4px;background:linear-gradient(#c9a24b,#c9a24b) left bottom/46px 3px no-repeat}
.sh-g{margin:0;padding-left:0;list-style-position:inside;font-size:18px}
.sh-g li{border-bottom:1px solid #c9d2dc;height:42px;line-height:42px;overflow:hidden;white-space:nowrap;text-overflow:ellipsis}
.sh-g li::marker{color:#c9a24b;font-weight:800}
.sh-b{font-size:17px}.sh-b .ln{border-bottom:1px solid #c9d2dc;height:38px;line-height:38px;overflow:hidden;white-space:nowrap}
.sh-b .ln:nth-child(n+5){display:none}
.sh-f{position:absolute;bottom:26px;left:0;right:0;text-align:center;font-size:12px;color:#9aa4ae}
@media (max-width:900px){.gen{grid-template-columns:1fr 1fr}.sform{grid-template-columns:1fr}.ex{columns:1}}
@media print{
  @page{size:A4 portrait;margin:0}
  #printArea .pg{width:210mm;height:296mm;display:flex;align-items:center;justify-content:center}
  #printArea .sh{transform:scale(.98);transform-origin:center}
}
'''


def houfu_page():
    path = "/ja/kotoshi-no-houfu/"
    alts = [("en", "/new-years-resolution-ideas/"), ("ja", path), ("x-default", "/new-years-resolution-ideas/")]
    nex = sum(len(v) for v in HOUFU_EXAMPLES.values())
    title = f"今年の抱負 例文{nex}｜一言・自己紹介・年賀状に使える例文と2027年テンプレート"
    desc = (f"今年の抱負の例文を場面（自己紹介・年賀状・SNS・スピーチ）と長さ（一言・一文・30秒）に合わせて自動で作成。社会人・学生・子ども向けの例文{nex}個、"
            "抱負に使える四字熟語30選、A4の抱負シート（印刷・画像保存）も無料で使えます。")
    h1 = f"今年の抱負 例文ジェネレーター＆例文{nex}（2027年）"
    lead = ("場面・長さ・分野を選ぶと、そのまま使える今年の抱負の例文ができます。気に入らなければ「別の例文」で作り直せます。"
            f"下には社会人・学生・子ども向けの例文{nex}個と、抱負に使える四字熟語、A4の抱負シートがあります。"
            '目標を細かく分けたいときは<a href="/ja/mandala-chart/">マンダラチャート</a>、毎日目に入れたいときは<a href="/ja/vision-board/">ビジョンボード</a>もどうぞ。')
    fields = list(HOUFU_PARTS)
    qs = [("今年の抱負とは何ですか？", "新しい年に「こうしたい」「これをやり遂げたい」と心に決めることです。一言（漢字や四字熟語）で表すことも、目標と行動をあわせて文章にすることもあります。"),
          ("今年の抱負を一言で言うには？", "「挑戦」「継続」などの二字熟語や漢字一字、「一意専心」などの四字熟語がよく使われます。このページの四字熟語30選から選ぶこともできます。"),
          ("自己紹介で今年の抱負を話すコツは？", "「抱負（一言）→昨年の振り返り→今年の目標→具体的な行動」の順に話すとまとまります。30秒なら150文字前後が目安です。"),
          ("年賀状に抱負を書くときの注意点は？", "目上の方には「本年は〜一年にしたいと思います」のように丁寧な表現にし、「去る」「失う」などの忌み言葉は避けましょう。"),
          ("抱負シートは無料ですか？", "はい、登録不要で無料です。A4で印刷するか、画像として保存できます。")]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebApplication", "name": h1, "applicationCategory": "LifestyleApplication", "operatingSystem": "Any",
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "JPY"}, "description": desc}, faq_ld(qs)]}
    ex_html = "".join(f'<h3>{E(cat)}の例文</h3><ol class="ex">' + "".join(f"<li>{E(t)}</li>" for t in items) + "</ol>"
                      for cat, items in HOUFU_EXAMPLES.items())
    yj = "".join(f'<tr><td>{a}</td><td>{E(b)}</td><td><button class="btn" type="button" data-yoji="{a}">シートに使う</button></td></tr>' for a, b in YOJI)
    opts = "".join(f'<option value="{E(f)}">{E(f)}</option>' for f in fields)
    body = f'''<main class="wrap">
<h1>{h1}</h1>
<p class="lead">{lead}</p>
<div class="panel" id="gen">
  <h2>今年の抱負 例文ジェネレーター</h2>
  <div class="gen">
    <div><label for="gScene">場面</label><select id="gScene"><option value="intro">自己紹介（学校・職場）</option><option value="nenga">年賀状</option><option value="sns">SNS</option><option value="speech">スピーチ・朝礼</option></select></div>
    <div><label for="gLen">長さ</label><select id="gLen"><option value="w">一言</option><option value="s" selected>一文</option><option value="l">30秒スピーチ</option></select></div>
    <div><label for="gField">分野</label><select id="gField">{opts}</select></div>
  </div>
  <textarea id="gOut" aria-label="例文"></textarea>
  <div class="cnt" id="gCnt"></div>
  <div class="row"><button class="btn gold" type="button" id="gNew">別の例文をつくる</button><button class="btn primary" type="button" id="gCopy">コピー</button>
  <button class="btn" type="button" id="gUse">抱負シートに入れる</button></div>
  <div class="hint">「〇〇」の部分は自分の名前に変えてください。例文は自由に書き換えられます。</div>
</div>
<section class="seo" id="rei">
<h2>今年の抱負 例文{nex}選</h2>
<p>クリックするとコピーできます。そのままでも、言葉を少し変えて自分らしくしても使えます。</p>
{ex_html}
</section>
<section class="seo" id="yoji">
<h2>今年の抱負に使える四字熟語30選</h2>
<p>一言で抱負を表したいときに。「シートに使う」を押すと、下の抱負シートに入ります。</p>
<table class="yj"><tbody>{yj}</tbody></table>
</section>
<section class="seo" id="sheet">
<h2>今年の抱負シート（A4・無料テンプレート）</h2>
<p>入力した内容がそのままシートに入ります。空欄のまま印刷すれば、手書き用のテンプレートになります。</p>
<div class="sform">
  <div>
    <label for="sName">名前（任意）</label><input id="sName" maxlength="20">
    <label for="sWord">今年の抱負（一言・漢字・四字熟語）</label><input id="sWord" maxlength="16" placeholder="例：挑戦　／　一意専心">
    <label for="sG1">今年の3つの目標</label><input id="sG1" maxlength="40" placeholder="1つめ"><input id="sG2" maxlength="40" placeholder="2つめ" style="margin-top:6px"><input id="sG3" maxlength="40" placeholder="3つめ" style="margin-top:6px">
    <label for="sWhy">そう決めた理由</label><textarea id="sWhy" rows="3" maxlength="200"></textarea>
    <label for="sAct">そのためにやること</label><textarea id="sAct" rows="3" maxlength="200" placeholder="例：毎朝30分の勉強"></textarea>
    <div class="row"><button class="btn primary" type="button" id="sPrint">印刷する（A4）</button><button class="btn" type="button" id="sPng">画像で保存（PNG）</button><button class="btn link" type="button" id="sClear">入力を消す</button></div>
    <div class="hint">入力内容はこのブラウザにだけ保存されます。</div>
  </div>
  <div class="prevBox" id="prevBox"><div id="prev"></div></div>
</div>
</section>
<section class="seo" id="eki">
<h2>抱負に迷ったら、易にも聞いてみる</h2>
<p>何を目標にするか決めきれないときは、気になっていることを一つの問いにして、易の言葉を手がかりに考える方法もあります。同じ作者のサイト「結の易」では、六本の水引を結んで、無料で占えます。</p>
<div class="row"><a class="btn" style="text-decoration:none" href="https://ichingyui.com/?utm_source=bingocardgo&amp;utm_medium=referral&amp;utm_campaign=sister-site&amp;utm_content=kotoshi-no-houfu" target="_blank" rel="noopener">結の易で占ってみる →</a></div>
<div class="hint">別のサイトが開きます。18歳以上の方向けです。最初の問いは登録なしで占えます。</div>
</section>
<section class="seo" id="how">
<h2>今年の抱負の書き方</h2>
<h3>1. 一言で決める</h3>
<p>まず「挑戦」「継続」などの一言を決めると、文章にするときの軸になります。漢字一字や四字熟語でもかまいません。</p>
<h3>2. 去年を振り返る</h3>
<p>「去年はできなかったこと」「もっとやりたかったこと」を一つ思い出すと、抱負に理由が生まれ、聞く人にも伝わりやすくなります。</p>
<h3>3. 具体的な行動を一つ入れる</h3>
<p>「頑張ります」だけで終わらせず、「毎朝30分」「週に2回」のように、何をどれくらいやるかを一つ入れましょう。</p>
<h3>4. 目に入る場所に貼る</h3>
<p>抱負シートを印刷して机や冷蔵庫に貼ったり、スマホに保存したりして、ときどき見返すと続けやすくなります。年末に<a href="/ja/yaritaikoto-list/">やりたいことリスト100</a>と一緒に振り返るのもおすすめです。</p>
</section>
{faq_html("よくある質問", qs)}</main>
'''
    js = "const T={copied:\"コピーしました\"};\n" + COMMON_JS.split("/* idea browser")[0] + HOUFU_JS
    return path, head("ja", path, title, desc, alts, ld, HOUFU_CSS) + header("ja", path, alts) + body + tail(js, {"parts": HOUFU_PARTS})


def main(root):
    for path, s in [res_page(), houfu_page(), bucket_page("en"), bucket_page("ja")]:
        d = os.path.join(root, path.strip("/"))
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(s)
        print("built", path)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
