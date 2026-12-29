"""Printable planner engine shared by build_planners.py.

Every planner page is one sheet that people fill in on screen (click a line and
type, tap a box to tick it), that is saved in the browser and prints on one
page of A4 or US Letter. The sheet kinds:

    week     7 dated day boxes + priorities, to-do and notes (weekly planner)
    day      a time schedule for one day, as a list or a 24-hour circle
    grid     row labels x 7 dated days, plus extra boxes (study plan, meal plan)
    boxes    titled boxes with lines, several layouts (to-do list, reflection sheet)
    table    a log with columns (reading log)
    budget   income / expense sections with budget, actual and difference
    tracker  habits x days of a month (habit tracker)
"""
import html, json, re

E = html.escape
SITE = "https://www.bingocardgo.com"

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

FONT = {"ja": '"M PLUS Rounded 1c","Hiragino Maru Gothic ProN",system-ui,sans-serif'}
HFONT = {"ja": '"M PLUS Rounded 1c","Fredoka",sans-serif'}
GFONTS = {"ja": "family=Fredoka:wght@500;600;700&family=M+PLUS+Rounded+1c:wght@400;700;800"}

CSS = r'''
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
.lead{color:var(--muted);margin:0 0 20px;max-width:840px}
.lead a,.seo a{color:#1f3a5f}
label{display:block;font-size:13px;color:var(--muted);margin:10px 0 4px}
input,select,textarea{width:100%;padding:8px 10px;border:1px solid var(--line);border-radius:8px;font:inherit;font-size:14px;background:#fff;color:var(--ink)}
textarea{resize:vertical;line-height:1.5}
.btn{border:1px solid var(--line);background:#fff;border-radius:8px;padding:9px 13px;font-size:14px;font-weight:600;cursor:pointer;color:var(--ink)}
.btn:hover{border-color:#1f3a5f}.btn.primary{background:#1f3a5f;color:#fff;border-color:#1f3a5f}
.btn.link{border:0;background:none;color:var(--muted);text-decoration:underline;padding:4px 0;font-family:inherit;font-size:13px}
.hint{font-size:12px;color:var(--muted);margin-top:6px}
.row{display:flex;gap:8px;flex-wrap:wrap;margin-top:14px}
.toast{position:fixed;left:50%;bottom:24px;transform:translateX(-50%);background:#1f3a5f;color:#fff;padding:9px 16px;border-radius:9px;font-size:14px;opacity:0;transition:opacity .2s;pointer-events:none;z-index:99}
.toast.on{opacity:1}
section.seo{background:#fff;border:1px solid var(--line);border-radius:12px;padding:20px 22px;margin:24px 0}
section.seo h2{font-size:21px;margin:0 0 8px;color:#1f3a5f}section.seo h3{font-size:16px;margin:16px 0 4px}
section.seo table{border-collapse:collapse;width:100%;font-size:14px;margin:10px 0}
section.seo th,section.seo td{border:1px solid var(--line);padding:7px 9px;text-align:left;vertical-align:top}
section.seo th{background:#f3f6fa}
section.seo ul,section.seo ol{padding-left:1.3em}section.seo li{margin:0 0 4px}
footer{color:var(--muted);font-size:13px;text-align:center;padding:24px 0 40px}
#printArea{display:none}

/* tool layout */
.pl{display:grid;grid-template-columns:270px minmax(0,1fr);gap:20px;align-items:start}
.pl-opt{background:#fff;border:1px solid var(--line);border-radius:12px;padding:16px;position:sticky;top:12px}
.pl-opt h2{font-size:17px;margin:0 0 4px;color:#1f3a5f}
.pl-opt .two{display:grid;grid-template-columns:1fr 1fr;gap:0 10px}
.pl-stage{min-width:0}
.pl-tip{font-size:13px;color:var(--muted);margin:0 0 8px;display:flex;align-items:center;justify-content:space-between;gap:10px}
.pl-tip .btn{display:none;padding:6px 11px;font-size:13px;white-space:nowrap}
.pl-tip span{flex:1}

/* the sheet */
.sheet{--k:#1f3a5f;--l:#e8eef6;--g:#c9d3df;background:#fff;border:1px solid var(--line);border-radius:12px;padding:20px;display:flex;flex-direction:column;gap:10px;font-size:13px;line-height:1.35;color:#1d232b;box-shadow:0 4px 18px rgba(31,58,95,.06)}
.sh{display:flex;align-items:flex-end;justify-content:space-between;gap:12px;border-bottom:2.5px solid var(--k);padding-bottom:6px}
.sh-t{font-family:HFONT;font-weight:700;font-size:24px;color:var(--k);line-height:1.15}
.sh-m{font-weight:800;color:#5b6672;font-size:13px;text-align:right}
.sh-m b{color:var(--k)}
.hf{display:flex;gap:14px;flex-wrap:wrap;font-size:12px;color:#5b6672}
.hf span{display:flex;align-items:flex-end;gap:6px;flex:1;min-width:120px}
.hf .f{flex:1;border-bottom:1px solid var(--g);min-height:20px}
.f{outline:none;min-height:24px;padding:2px 4px;border-radius:3px;word-break:break-word;white-space:pre-wrap;cursor:text}
.f:hover{background:#f7f9fc}.f:focus{background:#fdf8ec;box-shadow:inset 0 0 0 1.5px #e8d7a6}
.f:empty::before{content:attr(data-ph);color:#a9b3bd}
.bx{border:1.5px solid var(--g);border-radius:8px;display:flex;flex-direction:column;min-width:0;overflow:hidden}
.bx>h3{margin:0;padding:5px 9px;background:var(--l);color:var(--k);font-size:13px;font-family:HFONT;font-weight:700;display:flex;justify-content:space-between;gap:8px;align-items:baseline}
.bx>h3 small{font-weight:600;color:#5b6672;font-size:11px;font-family:FONT}
.bx>.sub{font-size:11px;color:#6b7682;padding:4px 9px 0}
.ln{display:flex;align-items:flex-start;gap:6px;border-bottom:1px solid #e6ebf1;padding:0 6px;flex:1}
.ln:last-child{border-bottom:0}
.ln .f{flex:1}
.cb{display:inline-block;vertical-align:middle;flex:none;width:15px;height:15px;border:1.5px solid #9aa7b4;border-radius:4px;margin-top:5px;cursor:pointer;position:relative;background:#fff}
.cb.on{background:var(--k);border-color:var(--k)}
.cb.on::after{content:"";position:absolute;left:4px;top:1px;width:4px;height:8px;border:solid #fff;border-width:0 2px 2px 0;transform:rotate(45deg)}
.ln.done .f{text-decoration:line-through;color:#8a94a0}
.g2{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:10px}
.g3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.cols2{columns:2;column-gap:0}
.cols2 .ln{break-inside:avoid}
.grow{flex:1;display:flex;flex-direction:column;gap:10px;min-height:0}
.grow>*{flex:1}
.fill{flex:1;min-height:0}
.bx .lines{display:flex;flex-direction:column;flex:1}
.dh{display:flex;justify-content:space-between}
.we{color:#b45a2c}

table.tb{border-collapse:collapse;width:100%;table-layout:fixed}
table.tb th,table.tb td{border:1px solid var(--g);padding:0;vertical-align:top}
table.tb th{background:var(--l);color:var(--k);font-size:11.5px;font-weight:800;padding:4px 3px;text-align:center;line-height:1.2}
table.tb td .f{min-height:26px;font-size:12px}
table.tb td.rl{background:#f7f9fc;font-weight:800;color:var(--k);font-size:12px}
table.tb td.num{text-align:center;color:#8a94a0;font-size:11px;vertical-align:middle}
table.tb td.sum{text-align:right;font-weight:800;padding:3px 6px;vertical-align:middle}
.tbw{flex:1;display:flex;flex-direction:column}
.gd{display:grid;flex:1;border-top:1px solid var(--g);border-left:1px solid var(--g)}
.gd>div{border-right:1px solid var(--g);border-bottom:1px solid var(--g);min-width:0}
.gd .gh{background:var(--l);color:var(--k);font-size:11.5px;font-weight:800;padding:4px 3px;text-align:center;line-height:1.2}
.gd .gh.we{background:#fbf3ea}
.gd .gl{background:#f7f9fc;font-weight:800;color:var(--k);font-size:12px;padding:4px 6px;line-height:1.3}
.gd .gc{display:flex}.gd .gc .f{flex:1;font-size:12px}
.bx .lines.cols2{display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:minmax(24px,1fr);column-gap:0}
.bx .lines.cols2 .ln:nth-child(odd){border-right:1px solid #e6ebf1}
.tbw table{flex:1}
.st{display:flex;gap:1px;justify-content:center;padding-top:4px}
.st i{font-style:normal;color:#cfd6de;cursor:pointer;font-size:15px;line-height:1}
.st i.on{color:#d4a72c}
input.n{border:0;border-radius:3px;padding:3px 6px;text-align:right;font-size:12px;width:100%;background:transparent;min-height:24px}
input.n:focus{background:#fdf8ec;outline:0;box-shadow:inset 0 0 0 1.5px #e8d7a6}
td.df{text-align:right;padding:3px 6px;font-size:12px;vertical-align:middle;color:#2f6f4f;font-weight:700}
td.df.neg{color:#b33a3a}
tr.tot td{background:#f3f6fa;font-weight:800;vertical-align:middle}
.side .bx.bs{flex:none}
.sum4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px}
.sum4 div{border:1.5px solid var(--g);border-radius:8px;padding:5px 8px}
.sum4 small{display:block;font-size:11px;color:#5b6672;font-weight:700}
.sum4 b{font-size:16px;color:var(--k)}
.sum4 b.neg{color:#b33a3a}
.tr td.d{cursor:pointer;text-align:center;vertical-align:middle;height:24px}
.tr td.d.on::after{content:"";display:inline-block;width:11px;height:11px;border-radius:50%;background:var(--k)}
.tr th.we,.tr td.we{background:#fbf3ea}
.tr th{font-size:10px;padding:2px 0}
.tr td.cnt{text-align:center;font-weight:800;font-size:11px;vertical-align:middle;color:var(--k)}
.circ{display:flex;justify-content:center;align-items:center}
.circ svg{width:100%;max-width:360px;height:auto}
.dl{display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);gap:10px;flex:1;min-height:0}
.slots{display:flex;flex-direction:column;border:1.5px solid var(--g);border-radius:8px;overflow:hidden}
.slot{display:flex;border-bottom:1px solid #e6ebf1;flex:1;min-height:24px}
.slot:last-child{border-bottom:0}
.slot b{flex:none;width:48px;font-size:11px;color:#5b6672;padding:4px 6px;background:#f7f9fc;border-right:1px solid #e6ebf1}
.slot.hr b{color:var(--k)}
.slot.half{border-bottom-style:dashed}
.slot .f{flex:1;font-size:12px}
.side{display:flex;flex-direction:column;gap:10px;min-height:0}
.side .bx{flex:1}
.cd{font-family:HFONT;font-weight:700;color:#b45a2c}
@media (max-width:900px){
  .pl{grid-template-columns:1fr}.pl-opt{position:static}h1{font-size:25px}.pl-stage{order:-1}.pl-tip .btn{display:inline-block}
  .sheet{padding:12px;font-size:12px}.sh-t{font-size:19px}
  .g3{grid-template-columns:1fr 1fr}
}
@media (max-width:600px){
  .g2,.dl{grid-template-columns:1fr}.g3{grid-template-columns:1fr}.sum4{grid-template-columns:1fr 1fr}.cols2{columns:1}
  .tbx{overflow-x:auto}.tbx table.tb,.tbx .gd{min-width:560px}
}
@media print{
  @page{margin:9mm}
  body>*{display:none!important}
  #printArea{display:block!important}
  #printArea *{-webkit-print-color-adjust:exact;print-color-adjust:exact}
  #printArea .sheet{border:0;border-radius:0;box-shadow:none;padding:0;height:var(--ph,277mm);font-size:9.5pt;gap:3mm;overflow:hidden}
  #printArea .f:empty::before{content:""}
  #printArea .f{min-height:0}
  #printArea .slot,#printArea .ln{min-height:0}
  #printArea table.tb td .f{min-height:0}
  #printArea table.tb tr:first-child th{height:8mm}
  #printArea table.bud td{height:6.6mm}
  #printArea .tr table.tb tr:first-child th{height:9mm}
  #printArea .tr table.tb td{height:var(--rh,10mm)}
  #printArea .sh-t{font-size:17pt}
  #printArea .tbx{overflow:visible}#printArea .tbx table.tb,#printArea .tbx .gd{min-width:0}
  #printArea .gd{grid-template-rows:auto!important;grid-auto-rows:1fr}#printArea .bx .lines.cols2{grid-auto-rows:1fr}
  #printArea .g2{grid-template-columns:1fr 1fr!important}#printArea .g3{grid-template-columns:repeat(3,1fr)!important}
  #printArea .dl{grid-template-columns:1.35fr 1fr!important}#printArea .sum4{grid-template-columns:repeat(4,1fr)!important}#printArea .cols2{columns:2!important}
}
'''

JS = r'''
const $=id=>document.getElementById(id);
const store={get(k){try{return JSON.parse(localStorage.getItem(k))}catch(e){return null}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};
function esc(s){return String(s==null?"":s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]))}
function toast(m){const t=$("toast");t.textContent=m;t.classList.add("on");clearTimeout(toast.h);toast.h=setTimeout(()=>t.classList.remove("on"),1600)}
const C=DATA.cfg,L=DATA.t,LANG=DATA.lang;
let S=store.get(C.key);if(!S||typeof S!=="object")S={};S.o=S.o||{};S.f=S.f||{};S.c=S.c||{};
const save=()=>store.set(C.key,S);
/* ---------- dates ---------- */
const pad=n=>String(n).padStart(2,"0");
const iso=d=>d.getFullYear()+"-"+pad(d.getMonth()+1)+"-"+pad(d.getDate());
const parse=s=>{const m=/^(\d{4})-(\d{2})-(\d{2})$/.exec(s||"");return m?new Date(+m[1],+m[2]-1,+m[3]):null};
const addD=(d,n)=>{const x=new Date(d);x.setDate(x.getDate()+n);return x};
const DF=(o)=>new Intl.DateTimeFormat(LANG,o);
const wd=(d,len)=>DF({weekday:len||"long"}).format(d);
const md=d=>LANG==="ja"?(d.getMonth()+1)+"/"+d.getDate():DF({month:"short",day:"numeric"}).format(d);
const ym=(y,m)=>DF({year:"numeric",month:"long"}).format(new Date(y,m,1));
function weekStartOf(d,sun){const x=new Date(d.getFullYear(),d.getMonth(),d.getDate());const k=sun?x.getDay():(x.getDay()+6)%7;return addD(x,-k)}
function defWeek(){const t=new Date();return iso(weekStartOf(t,S.o.wk==="sun"))}
function curMonth(){const t=new Date();return t.getFullYear()<2027?"2027-01":t.getFullYear()+"-"+pad(t.getMonth()+1)}
/* ---------- field helpers ---------- */
const fv=k=>S.f[k]!=null?S.f[k]:"";
function F(k,ph,cls){return `<div class="f${cls?" "+cls:""}" contenteditable="true" spellcheck="false" data-k="${k}"${ph?` data-ph="${esc(ph)}"`:""}>${esc(fv(k))}</div>`}
function CK(k){return `<span class="cb${S.c[k]?" on":""}" data-c="${k}" role="checkbox" aria-checked="${!!S.c[k]}" tabindex="0"></span>`}
function LN(k,ck,ph){return `<div class="ln${ck&&S.c[k]?" done":""}">${ck?CK(k):""}${F(k,ph)}</div>`}
function lines(k,n,ck,ph){let h="";for(let i=0;i<n;i++)h+=LN(k+"_"+i,ck,i===0?ph:"");return `<div class="lines">${h}</div>`}
function BX(title,body,extra,small){return `<div class="bx"${extra||""}><h3><span>${title}</span>${small?`<small>${small}</small>`:""}</h3>${body}</div>`}
function NUM(k){const v=fv(k);return `<input class="n" inputmode="decimal" data-k="${k}" value="${esc(v)}" aria-label="amount">`}
function head(title,meta){return `<div class="sh"><div class="sh-t">${title}</div><div class="sh-m">${meta||""}</div></div>`}
function hf(arr){return `<div class="hf">${arr.map(([lab,k])=>`<span>${lab}${F(k)}</span>`).join("")}</div>`}
function countdown(){const d=parse(S.o.exam);if(!d)return "";const t=new Date();const n=Math.ceil((d-new Date(t.getFullYear(),t.getMonth(),t.getDate()))/864e5);return n>=0?` · <span class="cd">${L.cd(n)}</span>`:""}
/* ---------- renderers ---------- */
const R={};
R.week=function(){const st=parse(S.o.start)||parse(defWeek());const days=[...Array(7)].map((_,i)=>addD(st,i));
  const meta=`${md(days[0])} – ${md(days[6])}${LANG==="ja"?"":", "+days[6].getFullYear()}`;
  const nl=C.dayLines||6;let g="";
  days.forEach((d,i)=>{const we=d.getDay()===0||d.getDay()===6;g+=BX(`<span class="${we?"we":""}">${wd(d)}</span>`,lines("d"+i,nl,C.dayCk),"", md(d))});
  g+=BX(L.todo,lines("todo",nl,true));
  return head(C.sheetTitle,meta)+`<div class="g2" style="flex:none">${BX(L.top3,lines("top",3,true))}${BX(L.notes,lines("note",3,false))}</div>`+
    `<div class="g2 fill" style="grid-auto-rows:1fr">${g}</div>`};
function slotsList(a,b,step){const out=[];for(let m=a*60;m<b*60;m+=step)out.push(m);return out}
const hm=m=>pad(Math.floor(m/60)%24)+":"+pad(m%60);
R.day=function(){const d=parse(S.o.date);const meta=d?`${LANG==="ja"?(d.getMonth()+1)+"月"+d.getDate()+"日（"+wd(d,"short")+"）":DF({dateStyle:"full"}).format(d)}`:"";
  const circle=S.o.style==="circle";
  const side=`<div class="side">${BX(L.goal,lines("goal",3,true))}${BX(L.todo,lines("todo",circle?5:7,true))}${BX(L.notes,lines("note",circle?3:5,false))}${circle?"":BX(L.review,lines("rev",3,false))}</div>`;
  if(!circle){const a=+S.o.from,b=+S.o.to,step=+S.o.step;const sl=slotsList(a,b,step);
    const h=sl.map(m=>`<div class="slot${m%60?"":" hr"}${step===30&&m%60===0?" half":""}"><b>${m%60?"":hm(m)}</b>${F("t"+m)}</div>`).join("");
    return head(C.sheetTitle,meta)+`<div class="dl"><div class="slots">${h}</div>${side}</div>`}
  const sl=slotsList(0,24,60);const h=sl.map(m=>`<div class="slot hr"><b>${hm(m)}</b>${F("t"+m)}</div>`).join("");
  return head(C.sheetTitle,meta)+`<div class="dl"><div class="side"><div class="circ" id="circ">${circleSVG()}</div>${BX(L.goal,lines("goal",3,true))}${BX(L.notes,lines("note",3,false))}</div><div class="slots">${h}</div></div>`};
const PAL=["#dbe7f5","#fbe3c8","#dff0e2","#f5dcea","#ece3f7","#fff1bf","#d9f0f1","#f6dfd8"];
function circleSVG(){const R0=150,cx=170,cy=170;let segs=[],cur=null;
  for(let h=0;h<24;h++){const t=(fv("t"+h*60)||"").trim();if(cur&&t&&t===cur.t){cur.e=h+1}else{cur={t,s:h,e:h+1};segs.push(cur)}}
  if(segs.length>1&&segs[0].t&&segs[0].t===segs[segs.length-1].t){segs[segs.length-1].e=24+segs[0].e;segs.shift()}
  const pt=(h,r)=>{const a=(h/24)*2*Math.PI-Math.PI/2;return [cx+r*Math.cos(a),cy+r*Math.sin(a)]};
  let ci=0,out="";segs.forEach(sg=>{const [x1,y1]=pt(sg.s,R0),[x2,y2]=pt(sg.e,R0),big=(sg.e-sg.s)>12?1:0;
    const fill=sg.t?PAL[(ci++)%PAL.length]:"#fff";
    out+=sg.e-sg.s===24?`<circle cx="${cx}" cy="${cy}" r="${R0}" fill="${fill}" stroke="#9aa7b4" stroke-width="1.2"/>`:`<path d="M${cx},${cy} L${x1.toFixed(1)},${y1.toFixed(1)} A${R0},${R0} 0 ${big} 1 ${x2.toFixed(1)},${y2.toFixed(1)} Z" fill="${fill}" stroke="#9aa7b4" stroke-width="1.2"/>`;
    if(sg.t){const span=sg.e-sg.s,[tx,ty]=pt((sg.s+sg.e)/2,span>=3?R0*0.6:span===2?R0*0.68:R0*0.78);const fs=span>=3?13:span===2?11:9;const mx=span>=3?9:span===2?6:4;const txt=sg.t.length>mx?sg.t.slice(0,mx-1)+"…":sg.t;
      out+=`<text x="${tx.toFixed(1)}" y="${ty.toFixed(1)}" font-size="${fs}" text-anchor="middle" dominant-baseline="middle" fill="#1d232b" font-weight="700">${esc(txt)}</text>`}});
  for(let h=0;h<24;h++){const [x1,y1]=pt(h,R0),[x2,y2]=pt(h,R0+5),[tx,ty]=pt(h,R0+14);out+=`<line x1="${x1.toFixed(1)}" y1="${y1.toFixed(1)}" x2="${x2.toFixed(1)}" y2="${y2.toFixed(1)}" stroke="#5b6672" stroke-width="1"/><text x="${tx.toFixed(1)}" y="${ty.toFixed(1)}" font-size="${h%3?8.5:11}" font-weight="${h%3?400:800}" text-anchor="middle" dominant-baseline="middle" fill="#5b6672">${h}</text>`}
  return `<svg viewBox="0 0 340 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="24h">${out}<circle cx="${cx}" cy="${cy}" r="3" fill="#5b6672"/></svg>`}
function extraBox(x,pre){if(x.type==="table"){const th=x.heads.map((h,j)=>`<th${x.w&&x.w[j]?` style="width:${x.w[j]}"`:""}>${h}</th>`).join("");let rows="";
    for(let i=0;i<x.n;i++)rows+="<tr>"+x.heads.map((_,j)=>(x.ck||[]).includes(j)?`<td style="text-align:center;vertical-align:middle">${CK(pre+"r"+i+"c"+j)}</td>`:`<td>${F(pre+"r"+i+"c"+j)}</td>`).join("")+"</tr>";
    return BX(x.t,`<div class="tbw tbx"><table class="tb"><tr>${th}</tr>${rows}</table></div>`,"",x.small)}
  return BX(x.t,x.cols===2?`<div class="lines cols2">${[...Array(x.n)].map((_,i)=>LN(pre+"_"+i,x.ck)).join("")}</div>`:lines(pre,x.n,x.ck),"",x.small)}
R.grid=function(){const st=parse(S.o.start)||parse(defWeek());const days=[...Array(7)].map((_,i)=>addD(st,i));
  const rows=(S.o.rows!=null?S.o.rows:C.rows.join("\n")).split("\n").map(s=>s.trim()).filter(Boolean).slice(0,12);
  const meta=`${md(days[0])} – ${md(days[6])}`+(C.exam?countdown():"");
  let gd=`<div class="gh">${C.corner||""}</div>`+days.map(d=>`<div class="gh${d.getDay()%6===0?" we":""}">${wd(d,"short")}<br><span style="font-weight:600">${md(d)}</span></div>`).join("");
  rows.forEach((r,i)=>{gd+=`<div class="gl">${esc(r)}</div>`+days.map((_,j)=>`<div class="gc">${F("g"+i+"_"+j)}</div>`).join("")});
  const ex=(C.extra||[]).map((x,i)=>extraBox(x,"x"+i)).join("");
  return head(C.sheetTitle,meta)+(C.hf?hf(C.hf.map((l,i)=>[l,"h"+i])):"")+`<div class="tbx" style="flex:${C.gridFlex||1.3};display:flex;flex-direction:column"><div class="gd" style="grid-template-columns:${C.lw||"14%"} repeat(7,minmax(0,1fr));grid-template-rows:auto repeat(${rows.length},minmax(44px,1fr))">${gd}</div></div>`+
    (ex?`<div class="${(C.extra||[]).length>1?"g2 fill":"grow"}" style="flex:1">${ex}</div>`:"")};
R.boxes=function(){const lay=C.layouts.find(l=>l.id===S.o.layout)||C.layouts[0];const p=lay.id+"_";
  const d=parse(S.o.date);const meta=d?(LANG==="ja"?d.getFullYear()+"年"+(d.getMonth()+1)+"月"+d.getDate()+"日":DF({dateStyle:"long"}).format(d)):"";
  let h="";lay.boxes.forEach((b,i)=>{h+=`<div style="grid-column:span ${b.span||1};display:flex;flex-direction:column;flex:${b.grow||1}">`+BX(b.t,(b.sub?`<div class="sub">${b.sub}</div>`:"")+(b.cols===2?`<div class="lines cols2">${[...Array(b.n)].map((_,j)=>LN(p+i+"_"+j,b.ck)).join("")}</div>`:lines(p+i,b.n,b.ck)),' style="flex:1"',b.small)+"</div>"});
  const cols=lay.cols||2;
  return head(lay.title||C.sheetTitle,meta)+(lay.hf?hf(lay.hf.map((l,i)=>[l,p+"h"+i])):"")+
    `<div class="fill" style="display:grid;grid-template-columns:repeat(${cols},minmax(0,1fr));gap:10px;${lay.rows?`grid-template-rows:${lay.rows}`:"grid-auto-rows:minmax(0,1fr)"}">${h}</div>`};
R.table=function(){const lay=C.layouts.find(l=>l.id===S.o.layout)||C.layouts[0];const p=lay.id+"_";const n=+S.o.rows||lay.n;
  const th=`<th style="width:4%">#</th>`+lay.cols.map(c=>`<th style="width:${c.w}">${c.h}</th>`).join("");let tr="",sums={},done=0;
  for(let i=0;i<n;i++){tr+=`<tr><td class="num">${i+1}</td>`+lay.cols.map((c,j)=>{const k=p+i+"_"+j;
    if(c.type==="stars"){const v=+fv(k)||0;return `<td><div class="st" data-s="${k}">${[1,2,3,4,5].map(x=>`<i data-v="${x}" class="${x<=v?"on":""}">★</i>`).join("")}</div></td>`}
    if(c.type==="num"){const v=parseFloat(String(fv(k)).replace(/,/g,""));if(!isNaN(v))sums[j]=(sums[j]||0)+v;return `<td>${NUM(k)}</td>`}
    if(c.done&&String(fv(k)).trim())done++;return `<td>${F(k)}</td>`}).join("")+"</tr>"}
  const hasSum=lay.cols.some(c=>c.type==="num");
  const foot=hasSum?`<tr class="tot"><td></td>${lay.cols.map((c,j)=>c.type==="num"?`<td class="sum" data-sum="${j}">${(sums[j]||0).toLocaleString(LANG)}</td>`:`<td class="sum">${j===0?L.total:""}</td>`).join("")}</tr>`:"";
  const meta=lay.goal?`${L.finished} <b id="doneN">${done}</b>`:"";
  return head(lay.title||C.sheetTitle,meta)+(lay.hf?hf(lay.hf.map((l,i)=>[l,p+"h"+i])):"")+`<div class="tbw tbx"><table class="tb">${"<tr>"+th+"</tr>"+tr+foot}</table></div>`};
function money(v){if(isNaN(v))return "";const cur=S.o.cur!=null?S.o.cur:C.cur;const s=Math.abs(v).toLocaleString(LANG,{maximumFractionDigits:C.dec==null?2:C.dec,minimumFractionDigits:C.dec==null?(Math.round(v)===v?0:2):C.dec});
  return (v<0?"−":"")+(C.curAfter?s+cur:cur+s)}
const nv=k=>{const v=parseFloat(String(fv(k)).replace(/[^\d.\-]/g,""));return isNaN(v)?0:v};
function budgetTotals(){const t={};C.sections.forEach((sec,si)=>{let b=0,a=0;for(let i=0;i<sec.rows.length+(sec.extra||0);i++){b+=nv(`b${si}_${i}`);a+=nv(`a${si}_${i}`)}t[si]={b,a}});return t}
R.budget=function(){const [y,m]=(S.o.month||curMonth()).split("-").map(Number);const t=budgetTotals();
  const sec=(sec,si)=>{let r="";const n=sec.rows.length+(sec.extra||0);for(let i=0;i<n;i++){const lk=`l${si}_${i}`;if(S.f[lk]==null&&sec.rows[i]!=null)S.f[lk]=sec.rows[i];
      const b=nv(`b${si}_${i}`),a=nv(`a${si}_${i}`),has=String(fv(`a${si}_${i}`)).trim()!=="";const d=sec.inc?a-b:b-a;
      r+=`<tr><td>${F(lk)}</td><td>${NUM(`b${si}_${i}`)}</td><td>${NUM(`a${si}_${i}`)}</td><td class="df${has&&d<0?" neg":""}" data-df="${si}_${i}">${has?money(d):""}</td></tr>`}
    const d=sec.inc?t[si].a-t[si].b:t[si].b-t[si].a;
    r+=`<tr class="tot"><td><div style="padding:3px 6px">${L.total}</div></td><td class="sum" data-tb="${si}">${money(t[si].b)}</td><td class="sum" data-ta="${si}">${money(t[si].a)}</td><td class="df${d<0?" neg":""}" data-td="${si}">${money(d)}</td></tr>`;
    return `<div class="bx bs"><h3><span>${sec.t}</span></h3><div class="tbx"><table class="tb bud"><tr><th style="width:46%">${L.cat}</th><th>${L.bud}</th><th>${L.act}</th><th>${L.diff}</th></tr>${r}</table></div></div>`};
  const left=[],right=[];C.sections.forEach((s,si)=>(s.col===2?right:left).push(sec(s,si)));
  const ex=(C.extra||[]).map((x,i)=>extraBox(x,"x"+i)).join("");
  return head(C.sheetTitle,ym(y,m-1))+`<div class="sum4" id="sum4">${summary(t)}</div><div class="g2 fill"><div class="side">${left.join("")}${ex}</div><div class="side">${right.join("")}</div></div>`};
function summary(t){let inc=0,exp=0,sav=0,incB=0,expB=0,savB=0;C.sections.forEach((s,si)=>{if(s.inc){inc+=t[si].a;incB+=t[si].b}else if(s.sav){sav+=t[si].a;savB+=t[si].b}else{exp+=t[si].a;expB+=t[si].b}});
  const left=inc-exp-sav,leftB=incB-expB-savB;
  return [[L.inc,inc,incB],[L.exp,exp,expB],[L.sav,sav,savB],[L.left,left,leftB]].map(([l,a,b],i)=>`<div><small>${l}</small><b class="${i===3&&a<0?"neg":""}">${money(a)}</b><small>${L.bud} ${money(b)}</small></div>`).join("")}
R.tracker=function(){const [y,m]=(S.o.month||curMonth()).split("-").map(Number);const nd=new Date(y,m,0).getDate();const nh=+S.o.habits||C.habits;const pre=y+"-"+m+"_";
  let th=`<th style="width:22%">${L.habit}</th>`;for(let d=1;d<=nd;d++){const dt=new Date(y,m-1,d),we=dt.getDay()%6===0;th+=`<th class="${we?"we":""}">${d}<br>${wd(dt,"narrow")}</th>`}th+=`<th style="width:7%">${L.cnt}</th>`;
  let tr="";for(let h=0;h<nh;h++){const hk="hb"+h;if(S.f[hk]==null&&C.defHabits&&C.defHabits[h])S.f[hk]=C.defHabits[h];let c=0,cells="";
    for(let d=1;d<=nd;d++){const k=pre+h+"_"+d,on=!!S.c[k];if(on)c++;const we=new Date(y,m-1,d).getDay()%6===0;cells+=`<td class="d${on?" on":""}${we?" we":""}" data-c="${k}"></td>`}
    tr+=`<tr><td>${F(hk)}</td>${cells}<td class="cnt" data-cnt="${h}">${c}/${nd}</td></tr>`}
  return head(C.sheetTitle,ym(y,m-1))+`<div class="tbw tbx tr" style="flex:none;--rh:${Math.min(14,170/nh).toFixed(1)}mm"><table class="tb">${"<tr>"+th+"</tr>"+tr}</table></div>`+
    `<div class="g2 fill" style="flex:1">${BX(L.goal,lines(pre+"goal",3,false))}${BX(L.review,lines(pre+"rev",3,false))}</div>`};
/* ---------- options ---------- */
function opt(id){return S.o[id]!=null?S.o[id]:(typeof C.def[id]==="function"?C.def[id]():C.def[id])}
function initOpts(){Object.keys(C.def).forEach(id=>{if(S.o[id]==null){const v=C.def[id];S.o[id]=v==="WEEK"?defWeek():v==="TODAY"?iso(new Date()):v==="MONTH"?curMonth():v}})}
function bindOpts(){document.querySelectorAll("[data-o]").forEach(el=>{const id=el.dataset.o;if(el.tagName==="TEXTAREA")el.value=S.o[id]!=null?S.o[id]:(C.rows||[]).join("\n");else el.value=S.o[id];
  el.addEventListener(el.tagName==="TEXTAREA"||el.type==="text"?"input":"change",()=>{let v=el.value;if(id==="start"&&C.kind!=="day"){const d=parse(v);if(d){v=iso(weekStartOf(d,S.o.wk==="sun"));el.value=v}}
    S.o[id]=v;if(id==="wk"){S.o.start=iso(weekStartOf(parse(S.o.start)||new Date(),v==="sun"));const s=document.querySelector('[data-o="start"]');if(s)s.value=S.o.start}save();render();paper()})});
  vis()}
function vis(){document.querySelectorAll("[data-show]").forEach(el=>{const [k,v]=el.dataset.show.split("=");el.hidden=String(S.o[k])!==v})}
function paper(){let ps=$("pageSize");if(!ps){ps=document.createElement("style");ps.id="pageSize";document.head.appendChild(ps)}
  const a4=S.o.paper!=="letter";ps.textContent=`@media print{@page{size:${a4?"A4":"letter"} portrait;margin:9mm}#printArea .sheet{--ph:${a4?"278mm":"260mm"}}}`}
/* ---------- render + events ---------- */
function render(){$("sheet").innerHTML=R[C.kind]();vis()}
function refreshCalc(){if(C.kind==="budget"){const t=budgetTotals();C.sections.forEach((sec,si)=>{const n=sec.rows.length+(sec.extra||0);for(let i=0;i<n;i++){const el=document.querySelector(`[data-df="${si}_${i}"]`);if(!el)continue;
      const b=nv(`b${si}_${i}`),a=nv(`a${si}_${i}`),has=String(fv(`a${si}_${i}`)).trim()!=="",d=sec.inc?a-b:b-a;el.textContent=has?money(d):"";el.classList.toggle("neg",has&&d<0)}
    const d=sec.inc?t[si].a-t[si].b:t[si].b-t[si].a;document.querySelector(`[data-tb="${si}"]`).textContent=money(t[si].b);document.querySelector(`[data-ta="${si}"]`).textContent=money(t[si].a);
    const td=document.querySelector(`[data-td="${si}"]`);td.textContent=money(d);td.classList.toggle("neg",d<0)});$("sum4").innerHTML=summary(t)}
  if(C.kind==="table"){const lay=C.layouts.find(l=>l.id===S.o.layout)||C.layouts[0];const p=lay.id+"_",n=+S.o.rows||lay.n;
    lay.cols.forEach((c,j)=>{if(c.type==="num"){let s=0;for(let i=0;i<n;i++){const v=parseFloat(String(fv(p+i+"_"+j)).replace(/,/g,""));if(!isNaN(v))s+=v}const el=document.querySelector(`[data-sum="${j}"]`);if(el)el.textContent=s.toLocaleString(LANG)}});
    const dn=$("doneN");if(dn){let d=0;for(let i=0;i<n;i++)lay.cols.forEach((c,j)=>{if(c.done&&String(fv(p+i+"_"+j)).trim())d++});dn.textContent=d}}}
document.addEventListener("input",e=>{const el=e.target;if(!el.closest||!el.closest("#sheet"))return;const k=el.dataset.k;if(!k)return;
  if(el.classList.contains("n")){S.f[k]=el.value;el.setAttribute("value",el.value)}else S.f[k]=el.innerText.replace(/\n$/,"");
  save();refreshCalc();if(C.kind==="day"&&S.o.style==="circle"&&/^t\d+$/.test(k)){const c=$("circ");if(c)c.innerHTML=circleSVG()}});
document.addEventListener("paste",e=>{const el=e.target.closest&&e.target.closest('#sheet .f');if(!el)return;e.preventDefault();const t=(e.clipboardData||window.clipboardData).getData("text");document.execCommand("insertText",false,t)});
document.addEventListener("keydown",e=>{const el=e.target;if(el.classList&&el.classList.contains("f")&&e.key==="Enter"&&!e.shiftKey){e.preventDefault();
    const all=[...document.querySelectorAll("#sheet .f")];const i=all.indexOf(el);if(all[i+1])all[i+1].focus()}
  if(el.classList&&el.classList.contains("cb")&&(e.key===" "||e.key==="Enter")){e.preventDefault();el.click()}});
document.addEventListener("click",e=>{const c=e.target.closest("#sheet [data-c]");if(c){const k=c.dataset.c;S.c[k]=!S.c[k];if(!S.c[k])delete S.c[k];save();
    c.classList.toggle("on",!!S.c[k]);c.setAttribute("aria-checked",!!S.c[k]);const ln=c.closest(".ln");if(ln)ln.classList.toggle("done",!!S.c[k]);
    if(C.kind==="tracker"){const m=/_(\d+)_\d+$/.exec(k);if(m){const row=c.closest("tr");const on=row.querySelectorAll("td.d.on").length,all=row.querySelectorAll("td.d").length;row.querySelector(".cnt").textContent=on+"/"+all}}return}
  const s=e.target.closest("#sheet .st i");if(s){const k=s.parentNode.dataset.s,v=+s.dataset.v;S.f[k]=(+fv(k)===v)?"":String(v);save();
    [...s.parentNode.children].forEach((x,i)=>x.classList.toggle("on",i<+(S.f[k]||0)));return}});
function buildPrint(){$("printArea").innerHTML=`<div class="sheet">${$("sheet").innerHTML}</div>`}
$("print").addEventListener("click",()=>{buildPrint();window.print()});$("toOpt").addEventListener("click",()=>$("opt").scrollIntoView({behavior:"smooth"}));$("print2").addEventListener("click",()=>{buildPrint();window.print()});window.addEventListener("beforeprint",buildPrint);
$("clear").addEventListener("click",()=>{if(!confirm(L.clearQ))return;S.f={};S.c={};save();render();toast(L.cleared)});
const ex=$("example");if(ex)ex.addEventListener("click",()=>{const p=C.presets[$("o_preset").value];if(!p)return;
  if(Object.keys(S.f).some(k=>/^t\d+$/.test(k)&&S.f[k])&&!confirm(L.presetQ))return;Object.keys(S.f).forEach(k=>{if(/^t\d+$/.test(k))delete S.f[k]});
  Object.entries(p.t).forEach(([t,v])=>{const [h,mm]=t.split(":").map(Number);S.f["t"+(h*60+mm)]=v});if(p.from!=null){S.o.from=String(p.from);S.o.to=String(p.to);document.querySelector('[data-o="from"]').value=S.o.from;document.querySelector('[data-o="to"]').value=S.o.to}
  save();render();toast(L.presetDone)});
initOpts();bindOpts();paper();render();
'''


def header_html(lang, path, alts):
    home = {"ja": "/ja/", "fr": "/fr/"}.get(lang, "/")
    al = "bingocardgo ホーム" if lang == "ja" else "bingocardgo home" if lang == "en" else "Accueil bingocardgo"
    names = {"en": "EN", "fr": "FR", "ja": "日本語"}
    langs = "".join(f'<a href="{u}" hreflang="{l}"' + (' class="on"' if u == path else "") + f'>{names[l]}</a>'
                    for l, u in alts if l != "x-default")
    return (f'<body>\n<header><div class="wrap top"><a class="logo" href="{home}" aria-label="{al}">{LOGO}<span>bingocard<b>go</b></span></a>'
            f'<nav></nav>' + (f'<div class="langs">{langs}</div>' if len(alts) > 2 else '') + '</div></header>\n')


def head_html(lang, path, title, desc, alts, ld, css=""):
    font = FONT.get(lang, '"Nunito",system-ui,sans-serif')
    hfont = HFONT.get(lang, '"Fredoka",sans-serif')
    fonts = GFONTS.get(lang, "family=Fredoka:wght@500;600;700&family=Nunito:wght@400;600;700;800")
    alt = "".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{u}">\n' for l, u in alts)
    allcss = (CSS + css).replace("HFONT", hfont).replace("FONT", font)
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


UI = {
    "en": dict(opts="Your sheet", paper="Paper", a4="A4", letter="US Letter", print="Print / save as PDF", clear="Clear all",
               hint="Click any line on the sheet and type. Tap a box to tick it. Everything is saved in this browser.",
               tip="Click a line to write in it. Enter jumps to the next line.", faq="FAQ", print2="Print", toopt="Options ↓"),
    "fr": dict(opts="Ta feuille", paper="Papier", a4="A4", letter="US Letter", print="Imprimer / PDF", clear="Tout effacer",
               hint="Clique sur une ligne de la feuille et écris. Touche une case pour la cocher. Tout est enregistré dans ce navigateur.",
               tip="Clique sur une ligne pour écrire. Entrée passe à la ligne suivante.", faq="Questions fréquentes", print2="Imprimer", toopt="Options ↓"),
    "ja": dict(opts="シートの設定", paper="用紙", a4="A4", letter="レター", print="印刷する・PDFで保存", clear="すべて消す",
               hint="シートの行をクリックすると、そのまま書き込めます。□をタップするとチェック。内容はこのブラウザに保存されます。",
               tip="行をクリックして入力。Enterで次の行へ移動します。", faq="よくある質問", print2="印刷", toopt="設定 ↓"),
}

T_BASE = {
    "en": dict(todo="To do", top3="Top 3 this week", notes="Notes", goal="Today's top 3", review="How did today go?", total="Total", cat="Category",
               bud="Budget", act="Actual", diff="Difference", inc="Income", exp="Expenses", sav="Savings", left="Left over", habit="Habit", cnt="Done",
               goal2="Goal:", finished="Finished:", clearQ="Clear everything you wrote on this sheet?", cleared="Sheet cleared",
               presetQ="Replace your schedule with the example?", presetDone="Example added"),
    "fr": dict(todo="À faire", top3="Les 3 priorités de la semaine", notes="Notes", goal="Mes 3 priorités", review="Bilan de la journée", total="Total",
               cat="Poste", bud="Prévu", act="Réel", diff="Écart", inc="Revenus", exp="Dépenses", sav="Épargne", left="Reste", habit="Habitude", cnt="Fait",
               goal2="Objectif :", finished="Terminés :", clearQ="Effacer tout ce que tu as écrit sur cette feuille ?", cleared="Feuille effacée",
               presetQ="Remplacer ton planning par l'exemple ?", presetDone="Exemple ajouté"),
    "ja": dict(todo="やること", top3="今週の最優先3つ", notes="メモ", goal="今日の目標", review="今日のふりかえり", total="合計", cat="項目",
               bud="予算", act="実績", diff="差額", inc="収入", exp="支出", sav="貯金", left="残り", habit="習慣", cnt="達成",
               goal2="目標：", finished="読了：", clearQ="このシートに書いた内容をすべて消しますか？", cleared="シートを消しました",
               presetQ="今のスケジュールを例で置き換えますか？", presetDone="例を入れました"),
}


def control(c, lang):
    """c: dict(id, label, type, options?, show?)"""
    show = f' data-show="{c["show"]}"' if c.get("show") else ""
    if c["type"] == "select":
        opts = "".join(f'<option value="{E(str(v))}">{E(t)}</option>' for v, t in c["options"])
        inner = f'<select id="o_{c["id"]}" data-o="{c["id"]}">{opts}</select>'
    elif c["type"] == "date":
        inner = f'<input type="date" id="o_{c["id"]}" data-o="{c["id"]}">'
    elif c["type"] == "textarea":
        inner = f'<textarea id="o_{c["id"]}" data-o="{c["id"]}" rows="{c.get("rows", 5)}"></textarea>'
    else:
        inner = f'<input type="text" id="o_{c["id"]}" data-o="{c["id"]}">'
    h = f'<div{show}><label for="o_{c["id"]}">{c["label"]}</label>{inner}'
    if c.get("hint"):
        h += f'<div class="hint">{c["hint"]}</div>'
    return h + "</div>"


def faq_ld(qs):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": html.unescape(re.sub(r"<[^>]+>", "", q)),
         "acceptedAnswer": {"@type": "Answer", "text": html.unescape(re.sub(r"<[^>]+>", "", a))}} for q, a in qs]}


def page(p):
    """p: page dict, see planner_pages*.py"""
    lang, path = p["lang"], p["path"]
    alts = p.get("alts") or [(lang, path)] + ([("x-default", path)] if lang == "en" else [])
    ui = UI[lang]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebApplication", "name": p["app_name"], "applicationCategory": "LifestyleApplication", "operatingSystem": "Any",
         "inLanguage": lang, "offers": {"@type": "Offer", "price": "0", "priceCurrency": {"ja": "JPY", "fr": "EUR"}.get(lang, "USD")},
         "description": p["desc"]}, faq_ld(p["faq"])]}
    ctr = "".join(control(c, lang) for c in p["controls"])
    paper_def = "a4" if lang != "en" else "letter"
    ctr += control(dict(id="paper", label=ui["paper"], type="select", options=[("a4", ui["a4"]), ("letter", ui["letter"])]), lang)
    extra_btn = p.get("extra_btn", "")
    body = f'''<main class="wrap">
<h1>{p["h1"]}</h1>
<p class="lead">{p["lead"]}</p>
<div class="pl">
<div class="pl-opt" id="opt">
<h2>{ui["opts"]}</h2>
{ctr}{extra_btn}
<div class="row"><button class="btn primary" type="button" id="print">{ui["print"]}</button></div>
<div class="hint">{ui["hint"]}</div>
<button class="btn link" type="button" id="clear">{ui["clear"]}</button>
</div>
<div class="pl-stage"><p class="pl-tip"><span>{ui["tip"]}</span><button class="btn" type="button" id="toOpt">{ui["toopt"]}</button><button class="btn primary" type="button" id="print2">{ui["print2"]}</button></p><div class="sheet" id="sheet"></div></div>
</div>
{p["seo"]}
<section class="seo" id="faq">
<h2>{ui["faq"]}</h2>
''' + "".join(f"<h3>{q}</h3>\n<p>{a}</p>\n" for q, a in p["faq"]) + '''</section>
</main>
'''
    cfg = dict(p["cfg"])
    cfg.setdefault("def", {})
    cfg["def"].setdefault("paper", paper_def)
    t = dict(T_BASE[lang])
    t.update(p.get("t", {}))
    cd = {"en": "n=>n===0?\"Exam day\":n+\" day\"+(n>1?\"s\":\"\")+\" to go\"",
          "fr": "n=>n===0?\"Jour J\":\"J-\"+n",
          "ja": "n=>n===0?\"試験当日\":\"あと\"+n+\"日\""}[lang]
    data = json.dumps({"cfg": cfg, "t": t, "lang": lang}, ensure_ascii=False)
    js = f"const DATA={data};DATA.t.cd={cd};\n" + JS
    return (head_html(lang, path, p["title"], p["desc"], alts, ld, p.get("css", "")) + header_html(lang, path, alts) + body +
            f'<footer class="sf"></footer>\n<div id="printArea"></div>\n<div class="toast" id="toast"></div>\n<script>{js}</script>\n{ANALYTICS}\n</body>\n</html>\n')
