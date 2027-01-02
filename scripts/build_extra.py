"""Build /blank-bingo-card-template/ and /reading-bingo-2027/ (EN only).

    python3 scripts/build_extra.py . && python3 scripts/site_chrome.py .
"""
import html, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from build_newtools import head, header, tail, faq_ld, faq_html, COMMON_JS

E = html.escape
COLORS = [["#1f3a5f", "#e8eef6"], ["#b23a48", "#fbe9eb"], ["#2f6f4f", "#e7f3ec"], ["#6b3fa0", "#f0e9f8"], ["#d9772b", "#fdf0e4"], ["#222222", "#f2f2f2"]]

CARD_CSS = r'''
.cardwrap{background:#fff;border:1px solid var(--line);border-radius:12px;padding:18px;display:flex;justify-content:center}
.bc{width:100%;max-width:560px;--k:#1f3a5f;--l:#e8eef6;color:#1d232b}
.bc .bt{font-family:HFONT;font-weight:700;font-size:30px;text-align:center;color:var(--k);margin:0 0 10px;min-height:1px;line-height:1.2}
.bc .bl,.bc .bg{display:grid;gap:5px}
.bc .bl{margin-bottom:5px}
.bc .bl div{background:var(--k);color:#fff;font-family:"Fredoka",sans-serif;font-weight:700;font-size:28px;text-align:center;border-radius:7px;line-height:1.5}
.bc .bg div{aspect-ratio:1;border:2px solid var(--k);border-radius:7px;background:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:4px;font-size:13px;line-height:1.25;overflow:hidden;position:relative}
.bc .bg div.fr{background:var(--k);color:#fff;font-family:"Fredoka",sans-serif;font-weight:700;font-size:18px}
.sw{display:flex;gap:8px;flex-wrap:wrap;margin-top:4px}
.sw button{width:30px;height:30px;border-radius:50%;border:3px solid #fff;box-shadow:0 0 0 1.5px var(--line);cursor:pointer}
.sw button.on{box-shadow:0 0 0 2.5px #1d232b}
.opts{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:0 12px}
.ck{display:flex;align-items:center;gap:8px;font-size:14px;color:var(--ink);margin:12px 0 0}
.app2{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.25fr);gap:20px;align-items:start}
@media (max-width:900px){.app2{grid-template-columns:1fr}.bc .bt{font-size:22px}.bc .bl div{font-size:20px}.bc .bg div{font-size:11px;padding:2px}}
ul.pl{columns:2;column-gap:28px;padding-left:1.2em;margin:6px 0 0}ul.pl li{break-inside:avoid;margin:0 0 4px}
@media (max-width:700px){ul.pl{columns:1}}
'''


def card_html(cells, size, title, letters, free_idx):
    let = ('<div class="bl" style="grid-template-columns:repeat(5,minmax(0,1fr))">' + "".join(f"<div>{x}</div>" for x in "BINGO") + "</div>") if letters else ""
    g = "".join('<div class="fr">FREE</div>' if i == free_idx else f"<div>{c}</div>" for i, c in enumerate(cells))
    return (f'<div class="bc" id="card"><div class="bt">{E(title)}</div>{let}'
            f'<div class="bg" style="grid-template-columns:repeat({size},minmax(0,1fr))">{g}</div></div>')


# ---------------------------------------------------------------- blank template
BLANK_JS = r'''
const COLORS=DATA.colors;
let S=Object.assign({size:5,free:true,letters:true,title:"BINGO",color:0,per:1,paper:"letter"},store.get("blank_bingo")||{});
const save=()=>store.set("blank_bingo",S);
const hasFree=()=>S.free&&S.size%2===1;
function card(){const n=S.size*S.size,f=hasFree()?Math.floor(n/2):-1,[k,l]=COLORS[S.color];
  const lt=S.letters&&S.size===5?`<div class="bl" style="grid-template-columns:repeat(5,minmax(0,1fr))">${"BINGO".split("").map(x=>`<div>${x}</div>`).join("")}</div>`:"";
  return `<div class="bc" style="--k:${k};--l:${l}"><div class="bt">${esc(S.title)}</div>${lt}<div class="bg" style="grid-template-columns:repeat(${S.size},minmax(0,1fr))">${Array.from({length:n},(_,i)=>i===f?'<div class="fr">FREE</div>':`<div>${esc((S.cells||[])[i]||"")}</div>`).join("")}</div></div>`}
function render(){$("cardBox").innerHTML=card();
  $("size").value=S.size;$("free").checked=S.free;$("free").disabled=S.size%2===0;$("letters").checked=S.letters;$("letters").disabled=S.size!==5;
  $("title").value=S.title;$("per").value=S.per;$("paper").value=S.paper;
  document.querySelectorAll(".sw button").forEach((b,i)=>b.classList.toggle("on",i===S.color))}
$("sw").innerHTML=COLORS.map((c,i)=>`<button type="button" aria-label="Color ${i+1}" style="background:${c[0]}"></button>`).join("");
$("sw").addEventListener("click",e=>{const b=e.target.closest("button");if(!b)return;S.color=[...b.parentNode.children].indexOf(b);save();render()});
$("size").addEventListener("change",e=>{S.size=+e.target.value;save();render()});
$("free").addEventListener("change",e=>{S.free=e.target.checked;save();render()});
$("letters").addEventListener("change",e=>{S.letters=e.target.checked;save();render()});
$("title").addEventListener("input",e=>{S.title=e.target.value;save();$("cardBox").querySelector(".bt").textContent=S.title});
$("per").addEventListener("change",e=>{S.per=+e.target.value;save()});
$("paper").addEventListener("change",e=>{S.paper=e.target.value;save()});
function buildPrint(){const P=$("printArea");const W=S.paper==="a4"?190:195.9,H=S.paper==="a4"?277:259.4;
  let ps=document.getElementById("pageSize");if(!ps){ps=document.createElement("style");ps.id="pageSize";document.head.appendChild(ps)}
  ps.textContent=`@media print{@page{size:${S.paper==="a4"?"A4":"letter"} portrait;margin:10mm}}`;
  const rows=S.per===1?1:2,cols=S.per===4?2:1;const cw=W/cols,ch=H/rows;
  const hasT=S.title.trim()!=="",hasL=S.letters&&S.size===5;
  const cell=Math.min((cw-10)/S.size,(ch-10-(hasT?(S.per===1?16:11):0)-(hasL?(cw-10)/S.size*.55:0))/S.size);
  const w=cell*S.size;const fs=S.per===1?1:S.per===2?.7:.55;
  P.innerHTML=`<div class="pg bpp" style="grid-template-columns:repeat(${cols},${cw}mm);grid-template-rows:repeat(${rows},${ch}mm)">`+
    Array.from({length:S.per},()=>`<div class="pc"><div style="width:${w}mm;--fs:${fs}">${card()}</div></div>`).join("")+"</div>"}
$("print").addEventListener("click",()=>{buildPrint();window.print()});window.addEventListener("beforeprint",buildPrint);
$("png").addEventListener("click",async()=>{try{await document.fonts.ready}catch(e){}
  const n=S.size,f=hasFree()?Math.floor(n*n/2):-1,[k]=COLORS[S.color];const cs=200,gap=12,pad=70,hasT=S.title.trim()!=="",hasL=S.letters&&n===5;
  const W=pad*2+n*cs+(n-1)*gap,top=pad+(hasT?120:0)+(hasL?110:0),H=top+n*cs+(n-1)*gap+pad;
  const cv=document.createElement("canvas");cv.width=W;cv.height=H;const x=cv.getContext("2d");x.fillStyle="#fff";x.fillRect(0,0,W,H);
  x.textAlign="center";x.textBaseline="middle";
  if(hasT){x.fillStyle=k;x.font="700 78px Fredoka,Arial";x.fillText(S.title,W/2,pad+45)}
  let y=pad+(hasT?120:0);
  if(hasL){"BINGO".split("").forEach((c,i)=>{const X=pad+i*(cs+gap);rr(x,X,y,cs,96,16);x.fillStyle=k;x.fill();x.fillStyle="#fff";x.font="700 70px Fredoka,Arial";x.fillText(c,X+cs/2,y+50)});y+=110}
  for(let i=0;i<n*n;i++){const X=pad+(i%n)*(cs+gap),Y=y+Math.floor(i/n)*(cs+gap);rr(x,X+3,Y+3,cs-6,cs-6,16);
    if(i===f){x.fillStyle=k;x.fill();x.fillStyle="#fff";x.font="700 46px Fredoka,Arial";x.fillText("FREE",X+cs/2,Y+cs/2)}else{x.lineWidth=6;x.strokeStyle=k;x.stroke();const tx=(S.cells||[])[i]||"";
      if(tx){x.fillStyle="#1d232b";x.font="700 28px Nunito,Arial";const ls=wrapLines(x,tx,cs-30,4);ls.forEach((l,j)=>x.fillText(l,X+cs/2,Y+cs/2+(j-(ls.length-1)/2)*33))}
      if((S.hit||[]).includes(i))BP.ring(x,X+cs/2,Y+cs/2,cs*0.42)}}
  download(cv,`blank-bingo-card-${n}x${n}.png`)});
$("clearText").addEventListener("click",()=>{S.cells=[];S.hit=[];save();render()});
render();
'''

BLANK_PRINT = r'''
@media print{
  #printArea .bpp{display:grid;justify-content:center;align-content:center}
  #printArea .pc{display:flex;align-items:center;justify-content:center}
  #printArea .bc{max-width:none}
  #printArea .bc .bt{font-size:calc(26pt*var(--fs));margin-bottom:calc(3mm*var(--fs))}
  #printArea .bc .bl div{font-size:calc(24pt*var(--fs))}
  #printArea .bc .bg div.fr{font-size:calc(15pt*var(--fs))}
  #printArea .bc .bg div{border-width:1.5px}
}
'''


def blank_page():
    path = "/blank-bingo-card-template/"
    alts = [("en", path), ("x-default", path)]
    title = "Blank Bingo Card Template – Free Printable 5×5, 4×4 & 3×3"
    desc = ("Free blank bingo card template: 5×5, 4×4 or 3×3, with or without a free space. "
            "Print 1, 2 or 4 cards per page on Letter or A4, or download a PNG.")
    h1 = "Blank Bingo Card Template (Free Printable)"
    lead = ('Pick a size, pick a color, print. These blank bingo cards are ready for whatever you want to write in by hand: a classroom game, a baby shower, a party or your own goals. Looking for a 2027 bingo template with your goals already on it? Use the <a href="/">2027 goal bingo generator</a>, or try <a href="/reading-bingo-2027/">reading bingo</a>.')
    qs = [("How do I print a blank bingo card?", "Choose the size, color and how many cards per page, then press Print. Each layout fits on one page of US Letter or A4."),
          ("Which size should I use?", "5×5 is the classic card with 24 squares and a free space in the middle. 4×4 (16 squares) and 3×3 (9 squares) are quicker to fill and good for kids or short games."),
          ("Can I fill in the squares on screen?", "This page prints empty cards for writing by hand. To type words or goals into the squares, use the bingo card generator on the home page, which also prints and saves as an image."),
          ("Can I print several cards on one page?", "Yes. Choose 2 or 4 cards per page. Smaller cards save paper when you need one for every player."),
          ("Is it free?", "Yes. No sign-up, no watermark, free for home and classroom use.")]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebApplication", "name": h1, "applicationCategory": "LifestyleApplication", "operatingSystem": "Any",
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "description": desc}, faq_ld(qs)]}
    static = card_html([""] * 25, 5, "BINGO", True, 12)
    body = f'''<main class="wrap">
<h1>{h1}</h1>
<p class="lead">{lead}</p>
<div class="app2">
<div class="panel">
  <h2>Card options</h2>
  <div class="opts">
    <div><label for="size">Size</label><select id="size"><option value="5">5 × 5</option><option value="4">4 × 4</option><option value="3">3 × 3</option></select></div>
    <div><label for="per">Cards per page</label><select id="per"><option value="1">1 card</option><option value="2">2 cards</option><option value="4">4 cards</option></select></div>
  </div>
  <label for="title">Title (leave empty for none)</label><input id="title" maxlength="40">
  <label class="ck"><input type="checkbox" id="free"> Free space in the middle</label>
  <label class="ck"><input type="checkbox" id="letters"> B I N G O letters (5 × 5)</label>
  <label>Color</label><div class="sw" id="sw"></div>
  <label for="paper">Paper</label><select id="paper"><option value="letter">US Letter</option><option value="a4">A4</option></select>
  <div class="row"><button class="btn primary" type="button" id="print">Print</button><button class="btn" type="button" id="png">Download PNG</button></div>
  <div class="hint">Type in the squares on the card to fill them before printing, or leave them empty to write by hand. Your card is remembered in this browser.</div>
  <button class="btn link" type="button" id="clearText">Clear all text</button>
</div>
<div class="cardwrap" id="cardBox">{static}</div>
</div>
<section class="seo" id="how">
<h2>Ways to use a blank bingo card</h2>
<h3>Classroom bingo</h3>
<p>Print a 5×5 card for each student and have them write vocabulary words, sight words or answers to math facts in the squares. Call out definitions or questions, and students mark the matching square.</p>
<h3>Party and shower bingo</h3>
<p>For a baby shower or bridal shower, guests fill the squares with gifts they think will be opened. For a holiday party, use words from the season. Print 2 or 4 cards per page to save paper.</p>
<h3>Goal and habit bingo</h3>
<p>Write one goal in each square and cross it off when it is done. For 2027, the <a href="/">goal bingo generator</a> can fill the squares for you, and the <a href="/new-years-resolution-ideas/">resolution ideas list</a> has 150 goals to pick from.</p>
<h3>Number bingo</h3>
<p>For the classic game, write B 1–15, I 16–30, N 31–45, G 46–60 and O 61–75 in the columns of a 5×5 card with letters, with a different mix on each card.</p>
</section>
{faq_html("Blank bingo card FAQ", qs)}</main>
'''
    js = 'const T={copied:"Copied"};\n' + COMMON_JS.split("/* idea browser")[0] + BLANK_JS
    return path, head("en", path, title, desc, alts, ld, CARD_CSS + BLANK_PRINT) + header("en", path, alts) + body + tail(js, {"colors": COLORS})


# ---------------------------------------------------------------- reading bingo
PROMPTS = [
    "A book published in 2027", "A book you own but haven't read", "A book under 200 pages", "A book over 500 pages", "A classic",
    "A book by an author from another continent", "A translated book", "A memoir", "A biography", "A book of poetry",
    "A graphic novel", "A mystery", "A thriller", "A fantasy novel", "A science fiction novel", "A romance", "A historical novel",
    "A horror story", "A short story collection", "A debut novel", "A book a friend recommended", "A book from your childhood",
    "A book set in your city or country", "A book set somewhere you want to visit", "A book with a color in the title",
    "A book with a number in the title", "A book with a one-word title", "A book that became a film or series",
    "A book from the library", "A secondhand book", "An audiobook", "A book about food or cooking", "A book about science",
    "A book about history", "A book about money or work", "A self-help book", "A book about nature or animals",
    "A book about art or music", "A book about sport", "A book by an author over 70", "A book by an author under 30",
    "A book written before 1900", "A book published the year you were born", "A book with a blue cover", "A book with a map inside",
    "A prize-winning book", "A book everyone is talking about", "A book you started and never finished", "A re-read of a favorite",
    "A book in a genre you never read", "A book from a small publisher", "A book of letters or diaries", "A play",
    "A book about a real event", "A book with a female main character", "A book narrated by a child", "A book set in the future",
    "A book you finish in one day", "A book picked by its cover", "A book about travel",
]

READ_JS = r'''
const P=DATA.prompts;
let S=store.get("reading_bingo");
if(!S||!Array.isArray(S.cells)||S.cells.length!==25){S={cells:[...document.querySelectorAll("#card .bg div")].map(d=>d.dataset.p||"FREE"),books:Array(25).fill(""),done:Array(25).fill(false)}}
S.done[12]=true;const save=()=>store.set("reading_bingo",S);let sel=-1;
const shuffle=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
function lines(){const L=[];for(let r=0;r<5;r++)L.push([0,1,2,3,4].map(c=>r*5+c));for(let c=0;c<5;c++)L.push([0,1,2,3,4].map(r=>r*5+c));L.push([0,6,12,18,24],[4,8,12,16,20]);return L.filter(l=>l.every(i=>S.done[i])).length}
function render(){const g=$("card").querySelector(".bg");
  g.innerHTML=S.cells.map((p,i)=>i===12?'<div class="fr">FREE</div>':`<div data-i="${i}" class="rc${S.done[i]?" dn":""}${i===sel?" sl":""}"><span class="pp">${esc(p)}</span>${S.books[i]?`<span class="bk">${esc(S.books[i])}</span>`:""}</div>`).join("");
  const n=S.done.filter(Boolean).length-1;$("prog").textContent=`${n} / 24 read · ${lines()} bingo${lines()===1?"":"s"}`;
  const ed=$("ed");if(sel<0){ed.hidden=true;$("pick").hidden=false;return}ed.hidden=false;$("pick").hidden=true;
  $("edP").value=S.cells[sel];$("edB").value=S.books[sel];$("edD").checked=S.done[sel]}
$("card").addEventListener("click",e=>{const c=e.target.closest(".rc");if(!c)return;sel=+c.dataset.i;render();if(innerWidth<900)$("ed").scrollIntoView({behavior:"smooth",block:"center"});else $("edB").focus()});
$("edP").addEventListener("input",e=>{S.cells[sel]=e.target.value;save();const c=$("card").querySelector(`[data-i="${sel}"] .pp`);if(c)c.textContent=e.target.value});
$("edB").addEventListener("input",e=>{S.books[sel]=e.target.value;save();const c=$("card").querySelector(`[data-i="${sel}"]`);let b=c.querySelector(".bk");if(!b){b=document.createElement("span");b.className="bk";c.appendChild(b)}b.textContent=e.target.value});
$("edD").addEventListener("change",e=>{S.done[sel]=e.target.checked;save();render()});
$("edSwap").addEventListener("click",()=>{const used=new Set(S.cells);const pool=P.filter(p=>!used.has(p));if(!pool.length)return;S.cells[sel]=pool[Math.floor(Math.random()*pool.length)];S.books[sel]="";S.done[sel]=false;save();render()});
$("edClose").addEventListener("click",()=>{sel=-1;render()});
$("shuffle").addEventListener("click",()=>{if(S.done.filter(Boolean).length>1&&!confirm("Start a new card? Your books and ticks will be cleared."))return;
  const c=shuffle(P).slice(0,24);c.splice(12,0,"FREE");S={cells:c,books:Array(25).fill(""),done:c.map((_,i)=>i===12)};sel=-1;save();render()});
function buildPrint(){$("printArea").innerHTML=`<div class="pg rpp">${$("card").outerHTML.replace('id="card"','')}</div>`}
$("print").addEventListener("click",()=>{buildPrint();window.print()});window.addEventListener("beforeprint",buildPrint);
$("png").addEventListener("click",async()=>{try{await document.fonts.ready}catch(e){}
  const cs=230,gap=12,pad=70,W=pad*2+5*cs+4*gap,H=pad+130+110+5*cs+4*gap+pad;const cv=document.createElement("canvas");cv.width=W;cv.height=H;const x=cv.getContext("2d");
  x.fillStyle="#fff";x.fillRect(0,0,W,H);x.textAlign="center";x.textBaseline="middle";x.fillStyle="#1f3a5f";x.font="700 76px Fredoka,Arial";x.fillText("2027 Reading Bingo",W/2,pad+45);
  let y=pad+130;"BINGO".split("").forEach((c,i)=>{const X=pad+i*(cs+gap);rr(x,X,y,cs,96,16);x.fillStyle="#1f3a5f";x.fill();x.fillStyle="#fff";x.font="700 70px Fredoka,Arial";x.fillText(c,X+cs/2,y+50)});y+=110;
  S.cells.forEach((p,i)=>{const X=pad+(i%5)*(cs+gap),Y=y+Math.floor(i/5)*(cs+gap);rr(x,X+3,Y+3,cs-6,cs-6,16);
    if(i===12){x.fillStyle="#1f3a5f";x.fill();x.fillStyle="#fff";x.font="700 48px Fredoka,Arial";x.fillText("FREE",X+cs/2,Y+cs/2);return}
    x.fillStyle=S.done[i]?"#fbefcf":"#fff";x.fill();x.lineWidth=5;x.strokeStyle=S.done[i]?"#c9a24b":"#1f3a5f";x.stroke();
    x.fillStyle="#1d232b";x.font="700 25px Nunito,Arial";const ls=wrapLines(x,p,cs-30,4);const bk=S.books[i]?wrapLines(x,S.books[i],cs-30,2):[];
    const tot=ls.length*30+(bk.length?bk.length*28+10:0);let yy=Y+cs/2-tot/2+15;ls.forEach(l=>{x.fillText(l,X+cs/2,yy);yy+=30});
    if(bk.length){yy+=10;x.fillStyle="#7a5a12";x.font="italic 600 23px Nunito,Arial";bk.forEach(l=>{x.fillText(l,X+cs/2,yy);yy+=28})}
    if(S.done[i]){x.fillStyle="#c9a24b";x.font="800 32px Arial";x.fillText("✓",X+cs-28,Y+30)}});
  download(cv,"reading-bingo-2027.png")});
render();
'''

READ_CSS = r'''
.bc .bg div.rc{cursor:pointer;gap:4px}
.bc .bg div.rc:hover{background:var(--l)}
.bc .bg div.dn{background:#fbefcf;border-color:#c9a24b}
.bc .bg div.dn::after{content:"✓";position:absolute;top:2px;right:6px;color:#c9a24b;font-weight:800;font-size:15px}
.bc .bg div.sl{box-shadow:0 0 0 3px #c9a24b}
.bc .pp{font-weight:700}.bc .bk{font-style:italic;color:#7a5a12;font-size:.92em;line-height:1.2}
.bc .bg div{font-size:12px}
.prog{font-weight:800;color:#1f3a5f;margin:0 0 10px}
.ed{background:#fdf8ec;border:1.5px solid #e8d7a6;border-radius:10px;padding:12px;margin-top:12px}
.ed p{margin:0 0 6px;font-weight:800;color:#1f3a5f}
.app2.rb{grid-template-columns:1fr;max-width:820px;margin:0 auto}
.rb .tb{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px 16px}
.rb .tb .tbl h2{margin:0}.rb .tb .prog{margin:2px 0 0}.rb .tb .row{margin-top:0}
.rb .tb #pick,.rb .tb .ed{flex-basis:100%}.rb .tb .ed{margin-top:2px}
.rb .cardwrap .bc{max-width:700px}
@media (max-width:900px){.bc .bg div{font-size:9px;padding:2px 1px;hyphens:auto}.app2 .cardwrap{order:-1;padding:10px}.bc .bl,.bc .bg{gap:3px}}
@media (max-width:420px){.bc .bk{display:none}.bc .bg div{font-size:8.5px}}
@media print{
  @page{size:auto;margin:10mm}
  #printArea .rpp{display:flex;align-items:center;justify-content:center;height:250mm}
  #printArea .bc{max-width:178mm}
  #printArea .bc .bg div{font-size:9pt;border-width:1.5px}
  #printArea .bc .bg div.sl{box-shadow:none}
  #printArea .bc .bt{font-size:24pt}
}
'''


def reading_page():
    path = "/reading-bingo-2027/"
    alts = [("en", path), ("x-default", path)]
    title = "Reading Bingo 2027 – Free Printable Book Bingo Challenge"
    desc = ("Free 2027 reading bingo card with 24 book prompts. Swap any square, write in the books you read and track your bingos. "
            "Print it or save it as an image.")
    h1 = "2027 Reading Bingo Card"
    lead = ("A 2027 reading challenge, one book per square. Click a square to write in what you read and tick it off. "
            f"Don't like a prompt? Swap it for another from the list of {len(PROMPTS)}, or shuffle a whole new card. Your card is saved in this browser. "
            'Want other goals on a card? Use the <a href="/">goal bingo generator</a> or a <a href="/blank-bingo-card-template/">blank bingo card</a>.')
    qs = [("What is reading bingo?", "A reading challenge on a bingo card. Each square has a prompt, such as \"a book under 200 pages\". When you read a book that fits, you mark the square. Five in a row is a bingo."),
          ("Can one book count for two squares?", "That is up to you. Many readers allow it; for a harder challenge, use each book only once."),
          ("How do I change a prompt?", "Click the square and press \"Swap prompt\" to get a different one, or press \"New card\" to shuffle all 24."),
          ("Is my card saved?", "Yes, in this browser on this device. Print it or save it as an image to keep a copy."),
          ("Is it free?", "Yes, no sign-up and no watermark.")]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebApplication", "name": h1, "applicationCategory": "LifestyleApplication", "operatingSystem": "Any",
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "description": desc}, faq_ld(qs)]}
    first = PROMPTS[:24]
    cells = first[:12] + ["FREE"] + first[12:]
    g = "".join('<div class="fr">FREE</div>' if i == 12 else f'<div class="rc" data-i="{i}" data-p="{E(p)}"><span class="pp">{E(p)}</span></div>'
                for i, p in enumerate(cells))
    static = ('<div class="bc" id="card"><div class="bt">2027 Reading Bingo</div><div class="bl" style="grid-template-columns:repeat(5,minmax(0,1fr))">'
              + "".join(f"<div>{x}</div>" for x in "BINGO") + f'</div><div class="bg" style="grid-template-columns:repeat(5,minmax(0,1fr))">{g}</div></div>')
    plist = "".join(f"<li>{E(p)}</li>" for p in PROMPTS)
    body = f'''<main class="wrap">
<h1>{h1}</h1>
<p class="lead">{lead}</p>
<div class="app2 rb">
<div class="panel tb">
  <div class="tbl"><h2>Your reading challenge</h2><p class="prog" id="prog"></p></div>
  <div class="row"><button class="btn primary" type="button" id="print">Print (1 page)</button><button class="btn" type="button" id="png">Download PNG</button>
  <button class="btn" type="button" id="shuffle">New card</button></div>
  <div id="pick" class="hint" style="font-size:14px">Click a square on the card to add the book you read, tick it off or change the prompt.</div>
  <div class="ed" id="ed" hidden>
    <label for="edP">Prompt</label><input id="edP" maxlength="80">
    <label for="edB">Book title</label><input id="edB" maxlength="80" placeholder="Title – Author">
    <label class="ck"><input type="checkbox" id="edD"> Read it</label>
    <div class="row"><button class="btn" type="button" id="edSwap">Swap prompt</button><button class="btn link" type="button" id="edClose">Close</button></div>
  </div>
</div>
<div class="cardwrap">{static}</div>
</div>
<section class="seo" id="how">
<h2>How to do a reading bingo challenge</h2>
<p>Read one book for each square during 2027. When a book fits a prompt, write its title in the square and tick it. Get five in a row across, down or diagonally for a bingo, or keep going until the whole card is full: that is 24 books, about two a month.</p>
<p>Tips: start with the prompts you can do with books already on your shelf, keep one long book going alongside short ones, and use the library for the squares that need something new. Track daily reading time in the <a href="/habit-tracker/">habit tracker</a>.</p>
</section>
<section class="seo" id="prompts">
<h2>All {len(PROMPTS)} reading bingo prompts</h2>
<p>The card uses 24 of these. Press "New card" for a different mix, or use the list to make your own card on a <a href="/blank-bingo-card-template/">blank bingo template</a>.</p>
<ul class="pl">{plist}</ul>
</section>
{faq_html("Reading bingo FAQ", qs)}</main>
'''
    js = 'const T={copied:"Copied"};\n' + COMMON_JS.split("/* idea browser")[0] + READ_JS
    return path, head("en", path, title, desc, alts, ld, CARD_CSS + READ_CSS) + header("en", path, alts) + body + tail(js, {"prompts": PROMPTS})


if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    for path, s in [blank_page(), reading_page()]:
        d = os.path.join(root, path.strip("/"))
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(s)
        print("built", path)
