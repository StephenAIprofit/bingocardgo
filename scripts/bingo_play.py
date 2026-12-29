"""Edit squares + mark squares on every bingo card page (except the home
pages, which have it built in).

Writes <style id="bp-css">, <script id="bp-js"> and a per-page
<script id="bp-init"> into each page listed in PAGES. Idempotent.
Run after the page builds and before site_chrome.py:

    python3 scripts/bingo_play.py .
"""
import os, re, sys

CSS = r"""<style id="bp-css">
.bp-wrap{min-width:0}
.bp-bar{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin:0 0 10px}
.bp-modes{display:inline-flex;border:1.5px solid #d6dde6;border-radius:999px;padding:3px;background:#fff}
.bp-modes button{border:0;background:none;border-radius:999px;padding:6px 13px;font:inherit;font-size:13px;font-weight:700;color:#5b6672;cursor:pointer}
.bp-modes button.on{background:#1f3a5f;color:#fff}
.bp-st{font-size:13px;font-weight:800;color:#1f3a5f}
.bp-st.win{color:#b8860b}
.bp-clr{border:0;background:none;color:#5b6672;text-decoration:underline;font:inherit;font-size:13px;cursor:pointer;padding:4px 0;margin-left:auto}
.bp-hint{font-size:12px;color:#5b6672;margin:-4px 0 10px}
.bp-on .grid .cell,.bp-on .bg>div{position:relative}
.bp-mark .grid .cell,.bp-mark .bg>div{cursor:pointer;user-select:none;-webkit-tap-highlight-color:transparent}
.bp-r::after{content:"";position:absolute;inset:9%;border:3px solid #c9a24b;border-radius:50%;pointer-events:none;opacity:.9}
.bp-l{box-shadow:inset 0 0 0 2px #c9a24b}
.bp-edit .grid .cell[contenteditable],.bp-edit .bg>div[contenteditable]{cursor:text;outline:none;background-image:linear-gradient(#fff8,#fff8)}
.bp-edit .grid .cell[contenteditable]:focus,.bp-edit .bg>div[contenteditable]:focus{box-shadow:inset 0 0 0 2px #c9a24b}
@media print{.bp-bar,.bp-hint{display:none!important}}
</style>"""

JS = r"""<script id="bp-js">
window.BP=(function(){
const T={en:{mark:"Mark squares",edit:"Edit text",clear:"Clear marks",hintM:"Tap a square to circle it. Tap again to undo.",hintE:"Click a square and type. Changes are saved in this browser.",
  line:n=>`BINGO! ${n} line${n>1?"s":""}`,full:"Full card! 🎉",cnt:(d,a)=>`${d}/${a} marked`,confirm:"Make new cards? Your edits and marks will be lost."},
 fr:{mark:"Marquer",edit:"Modifier le texte",clear:"Effacer les marques",hintM:"Touche une case pour l'entourer. Touche-la encore pour annuler.",hintE:"Clique sur une case et écris. Les changements sont enregistrés dans ce navigateur.",
  line:n=>`BINGO ! ${n} ligne${n>1?"s":""}`,full:"Carton plein ! 🎉",cnt:(d,a)=>`${d}/${a} cochées`,confirm:"Créer de nouvelles cartes ? Tes modifications et tes marques seront perdues."},
 ja:{mark:"マークする",edit:"文字を編集",clear:"マークを消す",hintM:"マスをタップすると丸がつきます。もう一度タップで取り消し。",hintE:"マスをクリックして文字を入力。内容はこのブラウザに保存されます。",
  line:n=>`ビンゴ！ ${n}列`,full:"全部埋まりました！🎉",cnt:(d,a)=>`${d}/${a} マス`,confirm:"新しいカードを作りますか？ 編集内容とマークは消えます。"}};
function ring(x,cx,cy,r){x.save();x.beginPath();x.arc(cx,cy,r,0,Math.PI*2);x.lineWidth=Math.max(4,r*0.09);x.strokeStyle="rgba(201,162,75,.95)";x.stroke();x.restore()}
let last=null;
function ok(){return !last||!last.dirty||!last.dirty()||confirm(last.msg)}
function init(o){
  const L=T[o.lang||"en"],root=o.root;last={dirty:o.dirty,msg:L.confirm};let mode=o.mode||"mark",tm=null;
  const bar=document.createElement("div");bar.className="bp-bar";
  bar.innerHTML=`<div class="bp-modes" role="group"><button type="button" data-m="mark"${mode==="mark"?' class="on"':""}>⭕ ${L.mark}</button><button type="button" data-m="edit"${mode==="edit"?' class="on"':""}>✏️ ${L.edit}</button></div><span class="bp-st" aria-live="polite"></span><button type="button" class="bp-clr">${L.clear}</button>`;
  const hint=document.createElement("p");hint.className="bp-hint";hint.textContent=mode==="mark"?L.hintM:L.hintE;
  if(o.clear===false)bar.querySelector(".bp-clr").remove();
  const wrap=document.createElement("div");wrap.className="bp-wrap";root.parentNode.insertBefore(wrap,root);wrap.append(bar,hint,root);
  root.classList.add("bp-on","bp-"+mode);
  const cellsEl=()=>[...root.querySelectorAll(o.cellSel||".grid .cell")];
  const N=()=>Math.round(Math.sqrt(o.cells().length));
  const isFree=i=>o.isFree?o.isFree(i):o.cells()[i]==="FREE";
  const hit=i=>isFree(i)||o.hits().includes(i);
  function lines(){const n=N(),A=[];for(let r=0;r<n;r++)A.push([...Array(n)].map((_,k)=>r*n+k));for(let k=0;k<n;k++)A.push([...Array(n)].map((_,r)=>r*n+k));
    A.push([...Array(n)].map((_,i)=>i*n+i));A.push([...Array(n)].map((_,i)=>i*n+n-1-i));return A.filter(l=>l.every(hit))}
  function status(){const done=lines(),cs=o.cells(),all=cs.filter((_,i)=>!isFree(i)).length,d=o.hits().filter(i=>!isFree(i)).length,st=bar.querySelector(".bp-st");
    if(!o.after){st.textContent=d===all&&all?L.full:done.length?L.line(done.length):d?L.cnt(d,all):"";st.classList.toggle("win",done.length>0)}
    const onl=new Set(done.flat());cellsEl().forEach((el,i)=>{el.classList.toggle(o.hitClass||"bp-r",!isFree(i)&&o.hits().includes(i));el.classList.toggle("bp-l",onl.has(i))});
    if(o.after)o.after()}
  function deco(){if(!o.cells().length)return;cellsEl().forEach((el,i)=>{el.dataset.bp=i;
      if(mode==="edit"&&!isFree(i)){el.contentEditable="true";el.spellcheck=false}else el.removeAttribute("contenteditable")});status()}
  new MutationObserver(m=>{if(m.some(r=>r.type==="childList"))deco()}).observe(root,{childList:true});
  root.addEventListener("click",e=>{if(mode!=="mark")return;const el=e.target.closest("[data-bp]");if(!el||!root.contains(el))return;const i=+el.dataset.bp;if(isFree(i))return;
    const h=o.hits().slice(),p=h.indexOf(i);if(p<0)h.push(i);else h.splice(p,1);o.setHits(h);o.save();status()});
  root.addEventListener("input",e=>{const el=e.target.closest("[data-bp]");if(!el)return;o.setCell(+el.dataset.bp,el.innerText.replace(/\s+/g," ").trim().slice(0,80));clearTimeout(tm);tm=setTimeout(o.save,250)});
  root.addEventListener("keydown",e=>{const el=e.target.closest("[contenteditable]");if(el&&e.key==="Enter"){e.preventDefault();el.blur()}});
  root.addEventListener("paste",e=>{if(!e.target.closest("[contenteditable]"))return;e.preventDefault();const t=(e.clipboardData||window.clipboardData).getData("text");document.execCommand("insertText",false,t.replace(/\s+/g," "))});
  root.addEventListener("focusout",e=>{if(e.target.closest&&e.target.closest("[contenteditable]")){o.save();if(o.refresh)o.refresh()}});
  bar.querySelector(".bp-modes").addEventListener("click",e=>{const b=e.target.closest("button");if(!b)return;mode=b.dataset.m;
    bar.querySelectorAll(".bp-modes button").forEach(x=>x.classList.toggle("on",x===b));root.classList.toggle("bp-mark",mode==="mark");root.classList.toggle("bp-edit",mode==="edit");
    hint.textContent=mode==="mark"?L.hintM:L.hintE;deco()});
  if(o.clear!==false)bar.querySelector(".bp-clr").addEventListener("click",()=>{o.setHits([]);o.save();status()});
  if(o.make){const mk=document.getElementById(o.make);if(mk)mk.addEventListener("click",e=>{if(o.dirty&&o.dirty()&&!confirm(L.confirm)){e.stopImmediatePropagation();e.preventDefault()}},true)}
  deco();
  return {status,deco};
}
function sel(id,fn){const el=document.getElementById(id);let prev=el.value;el.addEventListener("focus",()=>{prev=el.value});
  el.addEventListener("change",()=>{if(!ok()){el.value=prev;return}prev=el.value;fn()})}
return {init,ring,ok,sel};
})();
</script>"""

# per-page init code
INIT = {
 "new-years-eve-bingo/index.html": ("en", """BP.init({root:$("preview"),make:"make",
  cells:()=>cards[cur]?cards[cur].cells:[],setCell:(i,t)=>{cards[cur].cells[i]=t;cards[cur].ed=1},
  hits:()=>(cards[cur]&&cards[cur].hit)||[],setHits:h=>{cards[cur].hit=h},save:()=>save(),
  dirty:()=>cards.some(c=>c.ed||(c.hit||[]).length)});"""),
 "fr/bingo-nouvel-an/index.html": ("fr", """BP.init({root:$("preview"),make:"make",
  cells:()=>cards[cur]?cards[cur].cells:[],setCell:(i,t)=>{cards[cur].cells[i]=t;cards[cur].ed=1},
  hits:()=>(cards[cur]&&cards[cur].hit)||[],setHits:h=>{cards[cur].hit=h},save:()=>save(),
  dirty:()=>cards.some(c=>c.ed||(c.hit||[]).length)});"""),
 "valentines-bingo/index.html": ("en", """BP.init({root:$("preview"),make:"make",
  cells:()=>cards[cur]?cards[cur].cells:[],setCell:(i,t)=>{cards[cur].cells[i]=t;cards[cur].ed=1},
  hits:()=>(cards[cur]&&cards[cur].hit)||[],setHits:h=>{cards[cur].hit=h},save:()=>save(),
  dirty:()=>cards.some(c=>c.ed||(c.hit||[]).length)});"""),
 "st-patricks-day-bingo/index.html": ("en", """BP.init({root:$("preview"),make:"make",
  cells:()=>cards[cur]?cards[cur].cells:[],setCell:(i,t)=>{cards[cur].cells[i]=t;cards[cur].ed=1},
  hits:()=>(cards[cur]&&cards[cur].hit)||[],setHits:h=>{cards[cur].hit=h},save:()=>save(),
  dirty:()=>cards.some(c=>c.ed||(c.hit||[]).length)});"""),
 "easter-bingo/index.html": ("en", """BP.init({root:$("preview"),make:"make",
  cells:()=>cards[cur]?cards[cur].cells:[],setCell:(i,t)=>{cards[cur].cells[i]=t;cards[cur].ed=1},
  hits:()=>(cards[cur]&&cards[cur].hit)||[],setHits:h=>{cards[cur].hit=h},save:()=>save(),
  dirty:()=>cards.some(c=>c.ed||(c.hit||[]).length)});"""),
 "couples-bingo/index.html": ("en", """BP.init({root:$("preview"),make:"make",clear:false,hitClass:"hit",after:()=>status(),
  cells:()=>cards[cur]?cards[cur].cells:[],setCell:(i,t)=>{cards[cur].cells[i]=t;cards[cur].ed=1},
  hits:()=>(cards[cur]&&cards[cur].hit)||[],setHits:h=>{cards[cur].hit=h},save:()=>save(),
  dirty:()=>cards.some(c=>c.ed||(c.hit||[]).length)});"""),
 "ja/bonenkai-bingo/index.html": ("ja", """(function(){let MK={};try{MK=JSON.parse(localStorage.getItem("bonenkai-marks"))||{}}catch(e){}
 const msave=()=>{try{localStorage.setItem("bonenkai-marks",JSON.stringify(MK))}catch(e){}};
 window.bpReset=()=>{MK={};msave()};
 BP.init({root:$("preview"),make:"make",isFree:i=>cards[cur]&&cards[cur][i]===0,
  cells:()=>cards[cur]||[],setCell:(i,t)=>{cards[cur][i]=t||" ";MK["e"+cur]=1},
  hits:()=>MK[cur]||[],setHits:h=>{MK[cur]=h},save:()=>{save();msave()},
  dirty:()=>Object.keys(MK).some(k=>k[0]==="e"||(MK[k]||[]).length)})})();"""),
 "blank-bingo-card-template/index.html": ("en", """BP.init({root:$("cardBox"),mode:"edit",cellSel:".bg>div",isFree:i=>hasFree()&&i===Math.floor(S.size*S.size/2),
  cells:()=>{const n=S.size*S.size;S.cells=(S.cells||[]).slice(0,n);while(S.cells.length<n)S.cells.push("");return S.cells},
  setCell:(i,t)=>{S.cells[i]=t},hits:()=>S.hit||[],setHits:h=>{S.hit=h},save:()=>save()});"""),
}


def run(root):
    for rel, (lang, init) in INIT.items():
        p = os.path.join(root, rel)
        s = open(p, encoding="utf-8").read()
        s = re.sub(r'<style id="bp-css">.*?</style>\n?', "", s, flags=re.S)
        s = re.sub(r'<script id="bp-js">.*?</script>\n?', "", s, flags=re.S)
        s = re.sub(r'<script id="bp-init">.*?</script>\n?', "", s, flags=re.S)
        s = s.replace("</head>", CSS + "\n</head>", 1)
        block = JS + "\n" + '<script id="bp-init">\n' + init.replace("'en'", f"'{lang}'") + "\n</script>\n"
        block = block.replace("BP.init({", f'BP.init({{lang:"{lang}",', 1)
        s = s.replace("</body>", block + "</body>", 1)
        open(p, "w", encoding="utf-8").write(s)
        print("bingo play:", rel)


if __name__ == "__main__":
    run(sys.argv[1] if len(sys.argv) > 1 else ".")
