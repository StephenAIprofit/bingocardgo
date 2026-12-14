"""JA /ja/otoshidama/ (お年玉 相場 + 計算) and EN /word-of-the-year-generator/.

    python3 scripts/build_newyear_pages.py .

Then run site_chrome.py as usual.

お年玉の相場の出典: 株式会社インテージ「2026年お年玉調査」（2025年12月22日発表、全国15〜79歳の男女5,000人、
調査期間2025年11月19日〜25日）。学年別「1人あたりの予算」で最も回答が多かった金額帯を使っています。
「何歳まで」: 株式会社マルアイ「2026年お年玉に関する実態調査」（2025年12月16日発表）。
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from page_shell import page, faq_ld, faq_html, esc  # noqa: E402

# ------------------------------------------------------------------ お年玉

# (key, label, default yen, survey band, share note)
GROUPS = [
    ("pre", "未就学児", 1000, "1〜1,000円", ""),
    ("e1", "小学校低学年（1〜3年）", 3000, "2,001〜3,000円", "31.6%"),
    ("e2", "小学校高学年（4〜6年）", 5000, "4,001〜5,000円", "39.5%"),
    ("jh", "中学生", 5000, "4,001〜5,000円", "5割以上"),
    ("hs", "高校生", 10000, "9,001〜10,000円", "約半数"),
    ("un", "大学生・専門学校生", 10000, "9,001〜10,000円", "約3人に2人"),
]
AMOUNTS = [500, 1000, 2000, 3000, 5000, 6000, 7000, 8000, 10000, 15000, 20000, 30000]

OTO_CSS = """
.app{display:grid;grid-template-columns:minmax(0,1fr) 330px;gap:20px;align-items:start}
.rows{background:#fff;border:1px solid var(--line);border-radius:12px;overflow:hidden}
.r{display:grid;grid-template-columns:minmax(0,1fr) 128px 132px;gap:10px;align-items:center;padding:12px 14px;border-top:1px solid #eef1f5}
.r:first-child{border-top:0}
.r .nm{font-weight:800;line-height:1.35}.r .nm small{display:block;font-weight:400;font-size:12px;color:var(--muted)}
.st{display:flex;align-items:center;border:1px solid var(--line);border-radius:9px;overflow:hidden;background:#fff}
.st button{width:36px;height:38px;border:0;background:#f3f6fa;font-size:20px;font-weight:800;color:var(--c1);cursor:pointer}
.st input{width:100%;border:0;text-align:center;font:inherit;font-size:16px;font-weight:800;padding:0;-moz-appearance:textfield}
.st input::-webkit-inner-spin-button{display:none}
.r select{padding:9px 8px;font-weight:700}
.sum{background:#fff;border:2px solid var(--c1);border-radius:12px;padding:16px;position:sticky;top:12px}
.sum .k{margin:0;font-size:13px;color:var(--muted);font-weight:700}
.sum .tot{margin:2px 0 4px;font-family:"Fredoka",sans-serif;font-size:40px;font-weight:600;color:var(--c1);line-height:1.1}
.sum .tot small{font-size:18px}
.sum h2{font-size:15px;margin:14px 0 6px;color:var(--c1)}
.sum ul{list-style:none;margin:0;padding:0;font-size:14px}
.sum li{display:flex;justify-content:space-between;border-bottom:1px dashed var(--line);padding:5px 0}
.sum li b{color:var(--c1)}
.note{font-size:12px;color:var(--muted);margin:8px 0 0}
.warn{background:#fdf3e6;border:1px solid #f0d3a8;border-radius:8px;padding:7px 9px;font-size:12.5px;color:#8a5a14;margin-top:10px;display:none}
.mbar{display:none}
@media (max-width:820px){.mbar{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:50;justify-content:space-between;align-items:center;padding:10px 18px;background:var(--c1);color:#fff;font-weight:800;box-shadow:0 -4px 14px rgba(0,0,0,.15)}
.mbar b{font-family:"Fredoka",sans-serif;font-size:24px}.mbar a{color:#fff;font-size:13px}body{padding-bottom:60px}
.app{grid-template-columns:1fr}.sum{position:static}.r{grid-template-columns:1fr 1fr;}.r .nm{grid-column:1/-1}}
"""


def oto_page():
    rows = ""
    for k, label, yen, band, share in GROUPS:
        opts = "".join(f'<option value="{a}"{" selected" if a == yen else ""}>{a:,}円</option>' for a in AMOUNTS)
        rows += (f'<div class="r" data-k="{k}"><div class="nm">{label}<small>相場 {band}</small></div>'
                 f'<div class="st"><button type="button" data-d="-1" aria-label="{label}の人数を減らす">−</button>'
                 f'<input type="number" min="0" max="30" value="0" inputmode="numeric" aria-label="{label}の人数">'
                 f'<button type="button" data-d="1" aria-label="{label}の人数を増やす">＋</button></div>'
                 f'<select aria-label="{label}の1人あたりの金額">{opts}</select></div>')
    table = "".join(f"<tr><td>{label}</td><td>{band}</td><td>{share or '—'}</td><td>{yen:,}円</td></tr>" for _, label, yen, band, share in GROUPS)
    faq = [
        ("2027年のお年玉の相場はいくらですか？", "インテージの「2026年お年玉調査」で1人あたりの金額として最も多かったのは、小学校低学年が2,001〜3,000円、小学校高学年と中学生が4,001〜5,000円、高校生と大学生などが9,001円〜1万円、小学生未満が1〜1,000円でした。2027年の金額を決める目安になります。"),
        ("お年玉は何歳まであげるものですか？", "マルアイの「2026年お年玉に関する実態調査」では「高校卒業まで」と答えた人が35%で最も多くなっています。大学生や社会人になったら終わりにする家庭も多く、親戚どうしで決めておくと迷いません。"),
        ("4,000円や9,000円は避けたほうがいいですか？", "「4（し）」と「9（く）」は縁起がよくないとして避ける人が多い金額です。このツールの選択肢からも外しています。"),
        ("新札はどこで用意できますか？", "銀行の窓口や、新札が出る両替機で替えられます。年末は混み合うので、計算結果の「用意するお札」を見て早めに準備しておくと安心です。"),
    ]
    body = f"""<h1>お年玉の相場 2027｜学年別の早見表と合計計算</h1>
<p class="lead">2027年のお正月に渡すお年玉を、学年別の相場から計算します。渡す子どもの人数を入れると、合計金額と、用意する新札の枚数がすぐわかります。金額は相場の目安から変えられます。登録不要・無料です。</p>
<div class="app">
<div class="rows" id="rows">{rows}</div>
<div class="mbar"><span>合計 <b id="tot2">0</b>円（<span id="cnt2">0</span>人）</span><a href="#sum">内訳を見る</a></div>
<div class="sum" id="sum" aria-live="polite">
  <p class="k">お年玉の合計</p>
  <p class="tot"><span id="tot">0</span><small>円</small></p>
  <p class="k"><span id="cnt">0</span>人分・ポチ袋 <span id="bags">0</span>枚</p>
  <h2>用意するお札・硬貨（新札）</h2>
  <ul id="bills"><li><span>人数を入れてください</span></li></ul>
  <div class="warn" id="warn"></div>
  <div class="row"><button class="btn" id="copy" type="button">内訳をコピー</button><button class="btn" id="reset" type="button">リセット</button></div>
  <p class="note">お札は1人分ずつ、大きいお札から組み合わせて数えています。</p>
</div>
</div>

<section class="seo" id="souba">
<h2>お年玉の相場 学年別の早見表（2027年用）</h2>
<table><thead><tr><th>渡す相手</th><th>最も多い金額帯</th><th>その割合</th><th>このツールの初期値</th></tr></thead><tbody>{table}</tbody></table>
<p class="src">出典：株式会社インテージ「2026年お年玉調査」（2025年12月22日発表、全国15〜79歳の男女5,000人、2025年11月19日〜25日に調査）。学年別に「1人あたりの予算」で最も回答が多かった金額帯。「このツールの初期値」は、その金額帯の上限をお札で渡しやすい額にした当サイトの目安です。</p>
<p>同じ調査では、お年玉をあげる人の予算総額は平均24,039円でした。学年が上がるほど金額も上がり、中学生に4,001〜5,000円、高校生に9,001円〜1万円を予定している人は、それぞれ半数前後います。</p>
</section>
<section class="seo" id="manner">
<h2>お年玉を渡すときのマナー</h2>
<h3>いつ渡す？</h3>
<p>お正月の挨拶のときに渡すのが一般的です。2027年の元日は金曜日。松の内（多くの地域で1月7日まで、関西などでは1月15日まで）に会えるときはお年玉、それより後になるときは「お年賀」などとして渡す人もいます。</p>
<h3>新札とポチ袋を用意する</h3>
<p>お札は新札を使い、子どもひとりにつき1つのポチ袋に入れます。袋の表に渡す相手の名前、裏に自分の名前を書いておくと、子どもも親も誰からもらったかがわかります。</p>
<h3>お札の入れ方</h3>
<p>お札の表（肖像のある面）を上にして、左側、右側の順に内側へ三つ折りにし、ポチ袋の表と向きをそろえて入れるのが一般的です。硬貨は表（絵柄の面）を袋の表側に向けます。</p>
<h3>目上の人の子どもに渡すとき</h3>
<p>お年玉は目上から目下に渡すものとされています。上司など目上の人の子どもに渡すときは、袋に「お年賀」や「文具料」「図書料」と書く方法があります。</p>
<h3>避けたい金額</h3>
<p>「4」と「9」は「死」と「苦」を連想させるとして、4,000円・9,000円を避ける人が多いです。偶数を避ける考え方もありますが、2,000円や1万円はよく使われています。</p>
<p>お正月の準備には<a href="/ja/2027-calendar/">2027年カレンダー（祝日入り・無料印刷）</a>、新年の目標づくりには<a href="/ja/kotoshi-no-houfu/">今年の抱負の例文</a>や<a href="/ja/mandala-chart/">マンダラチャート</a>もどうぞ。</p>
</section>
{faq_html(faq, "よくある質問")}"""
    defaults = {k: yen for k, _, yen, _, _ in GROUPS}
    js = """<script>
const DEF=__DEF__,DENOM=[[10000,"一万円札"],[5000,"五千円札"],[1000,"千円札"],[500,"500円玉"],[100,"100円玉"]],LS="otoshidama-2027";
const rows=[...document.querySelectorAll("#rows .r")];
function val(r){const n=Math.max(0,Math.min(30,parseInt(r.querySelector("input").value)||0));return{n,yen:+r.querySelector("select").value}}
function calc(){let tot=0,cnt=0;const need={};let bad=false;
rows.forEach(r=>{const {n,yen}=val(r);if(!n)return;cnt+=n;tot+=n*yen;if(/^[49]/.test(String(yen))&&yen>=1000)bad=true;
let left=yen;DENOM.forEach(([d])=>{const k=Math.floor(left/d);if(k){need[d]=(need[d]||0)+k*n;left-=k*d}})});
document.getElementById("tot").textContent=document.getElementById("tot2").textContent=tot.toLocaleString("ja-JP");document.getElementById("cnt2").textContent=cnt;document.getElementById("cnt").textContent=cnt;document.getElementById("bags").textContent=cnt;
const ul=document.getElementById("bills");ul.innerHTML=cnt?DENOM.filter(([d])=>need[d]).map(([d,l])=>"<li><span>"+l+"</span><b>"+need[d]+"枚</b></li>").join(""):"<li><span>人数を入れてください</span></li>";
const w=document.getElementById("warn");w.style.display=bad?"block":"none";w.textContent=bad?"4・9で始まる金額は縁起がよくないとして避ける人が多いです。":"";
try{localStorage.setItem(LS,JSON.stringify(rows.map(r=>[r.dataset.k,val(r).n,val(r).yen])))}catch(e){}
return{tot,cnt,need}}
rows.forEach(r=>{const i=r.querySelector("input");r.querySelectorAll("button").forEach(b=>b.addEventListener("click",()=>{i.value=Math.max(0,Math.min(30,(parseInt(i.value)||0)+ +b.dataset.d));calc()}));
i.addEventListener("input",calc);r.querySelector("select").addEventListener("change",calc)});
document.getElementById("reset").addEventListener("click",()=>{rows.forEach(r=>{r.querySelector("input").value=0;r.querySelector("select").value=DEF[r.dataset.k]});calc()});
document.getElementById("copy").addEventListener("click",function(){const {tot,cnt,need}=calc();let t="お年玉 2027\\n";
rows.forEach(r=>{const {n,yen}=val(r);if(n)t+=r.querySelector(".nm").firstChild.textContent+"："+yen.toLocaleString("ja-JP")+"円 × "+n+"人\\n"});
t+="合計："+tot.toLocaleString("ja-JP")+"円（"+cnt+"人）\\n用意するお札："+DENOM.filter(([d])=>need[d]).map(([d,l])=>l+need[d]+"枚").join("、");
const b=this;(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(()=>{b.textContent="コピーしました";setTimeout(()=>b.textContent="内訳をコピー",1500)}).catch(()=>{window.prompt("コピーしてください",t)})});
try{const s=JSON.parse(localStorage.getItem(LS));if(Array.isArray(s))s.forEach(([k,n,y])=>{const r=rows.find(x=>x.dataset.k===k);if(r){r.querySelector("input").value=n;if([...r.querySelector("select").options].some(o=>+o.value===y))r.querySelector("select").value=y}})}catch(e){}
calc();
</script>""".replace("__DEF__", json.dumps(defaults))
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebApplication", "name": "お年玉 相場・合計計算ツール 2027", "applicationCategory": "FinanceApplication", "operatingSystem": "Any", "inLanguage": "ja",
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "JPY"},
         "description": "学年別のお年玉の相場から、渡す人数に合わせて合計金額と用意する新札の枚数を計算します。"},
        faq_ld(faq)]}
    return page("ja", "/ja/otoshidama/", "お年玉の相場 2027｜学年別早見表と合計・新札の枚数を計算",
                "2027年のお年玉の相場を学年別に紹介。未就学児から大学生まで、渡す人数を入れると合計金額と用意する新札の枚数を自動で計算します。渡し方のマナーや避けたい金額も。無料・登録不要。",
                "お年玉の相場 2027｜学年別早見表と合計計算", "学年別の相場から、お年玉の合計と新札の枚数を計算。",
                ld, OTO_CSS, body, js)


# ------------------------------------------------------------- word of the year

WORDS = [
    ("Calm", "calm", "Meet the year at a slower pulse."), ("Steady", "calm,growth", "Small steps, kept up every week."),
    ("Breathe", "calm,rest", "Pause before you react."), ("Peace", "calm,enough", "Choose what keeps your mind quiet."),
    ("Spark", "energy,joy", "Chase what makes you feel awake."), ("Alive", "energy,joy", "Do more of what makes the days feel full."),
    ("Move", "energy,health,action", "Get the body and the plans moving."), ("Vital", "energy,health", "Protect your sleep, food and fresh air."),
    ("Brave", "courage", "Say yes to the thing that scares you a little."), ("Bold", "courage,action", "Ask for more, and ask sooner."),
    ("Rise", "courage,growth", "Get up one more time than you fall."), ("Leap", "courage,freedom", "Take the jump you keep postponing."),
    ("Focus", "focus", "Fewer things, done properly."), ("Intention", "focus,trust", "Decide on purpose, not by default."),
    ("Clarity", "focus,simplify", "Know what matters, and say it plainly."), ("Commit", "focus,action", "Pick one path and stay on it."),
    ("Deep", "focus,growth", "Go further into fewer things."), ("Joy", "joy", "Make room for what you love."),
    ("Play", "joy,freedom", "Take life a little less seriously."), ("Delight", "joy", "Notice the small good things every day."),
    ("Light", "joy,simplify", "Carry less, worry less."), ("Savor", "joy,enough", "Slow down enough to enjoy it."),
    ("Connect", "connection", "Show up for your people."), ("Together", "connection", "Do more of life side by side."),
    ("Kindness", "connection,calm", "Be gentle with others and with yourself."), ("Open", "connection,freedom", "Say yes to new people and ideas."),
    ("Gather", "connection,joy", "Put more dinners and calls on the calendar."), ("Grow", "growth", "Become a little better every month."),
    ("Become", "growth,courage", "Act like the person you want to be."), ("Learn", "growth,focus", "Stay curious and keep studying."),
    ("Bloom", "growth,joy", "Let the work you planted show."), ("Build", "growth,action", "Make something that lasts."),
    ("Free", "freedom", "Drop what no longer fits."), ("Explore", "freedom,joy", "New places, new routes, new tries."),
    ("Release", "freedom,calm", "Let go of old weight."), ("Expand", "freedom,growth", "Make your world a little bigger."),
    ("Rest", "rest", "Treat recovery as part of the plan."), ("Slow", "rest,calm", "Do less, but do it well."),
    ("Gentle", "rest,connection", "Go easy on yourself this year."), ("Restore", "rest,health", "Refill before you run on empty."),
    ("Simple", "simplify", "Choose the easier, cleaner option."), ("Less", "simplify,freedom", "Own less, schedule less, stress less."),
    ("Edit", "simplify,focus", "Cut what doesn't earn its place."), ("Trust", "trust,calm", "Believe it can work out."),
    ("Believe", "trust,courage", "Back yourself before anyone else does."), ("Allow", "trust,rest", "Let things be good without forcing them."),
    ("Begin", "action,courage", "Start before you feel ready."), ("Act", "action", "Turn ideas into the next step today."),
    ("Finish", "action,focus", "Complete what you started."), ("Show Up", "action,connection", "Be there, even on the hard days."),
    ("Strong", "health,courage", "Build strength in body and mind."), ("Nourish", "health,rest", "Feed yourself well, in every sense."),
    ("Balance", "health,calm", "Give work, rest and people their share."), ("Heal", "health,rest", "Give old hurts time and care."),
    ("Enough", "enough,calm", "You already have and are enough."), ("Grateful", "enough,joy", "Count what is already good."),
    ("Content", "enough,rest", "Stop chasing and enjoy what's here."), ("Abundance", "enough,growth", "Expect good things, and share them."),
]
QUESTIONS = [
    ("What do you want more of in 2027?", [("Calm", "calm"), ("Energy", "energy"), ("Courage", "courage"), ("Focus", "focus"),
                                            ("Joy", "joy"), ("Connection", "connection"), ("Growth", "growth"), ("Freedom", "freedom")]),
    ("What held you back this year?", [("Overthinking", "calm,trust"), ("Too busy", "simplify,rest"), ("Fear", "courage,trust"),
                                         ("Too many things at once", "focus,simplify"), ("Feeling tired", "rest,health"),
                                         ("Comparing myself", "enough,trust"), ("Putting things off", "action"), ("Feeling stuck", "growth,freedom")]),
    ("How do you want to feel next December?", [("Proud", "growth,action"), ("Rested", "rest,calm"), ("Free", "freedom,simplify"),
                                                 ("Close to people", "connection"), ("Healthy", "health,energy"), ("Confident", "courage"),
                                                 ("Grateful", "enough,joy"), ("Clear-headed", "focus,calm")]),
]
THEMES = [("navy", "Navy", "#1f3a5f", "#2c5282", "#f2b544"), ("gold", "Gold", "#8a6a1f", "#c9a24b", "#fff6dd"),
          ("sage", "Sage", "#3f6b55", "#6f9a7f", "#f3f0d8"), ("rose", "Rose", "#9c4a5a", "#d07a86", "#fff0ef"),
          ("night", "Night", "#14161f", "#3a3f5c", "#e8c66a")]

WOTY_CSS = """
.app{display:grid;grid-template-columns:minmax(0,1fr) 400px;gap:20px;align-items:start}
.q{background:#fff;border:1px solid var(--line);border-radius:12px;padding:14px 16px;margin-bottom:12px}
.q h2{font-size:16px;margin:0 0 8px;color:var(--c1)}
.ch{display:flex;flex-wrap:wrap;gap:7px}
.ch button{border:1.5px solid var(--line);background:#fff;border-radius:999px;padding:7px 13px;font:inherit;font-size:14px;font-weight:700;color:var(--ink);cursor:pointer}
.ch button:hover{border-color:var(--c1)}.ch button.on{background:var(--c1);border-color:var(--c1);color:#fff}
.sug{background:#fff;border:1px solid var(--line);border-radius:12px;padding:14px 16px}
.sug h2{font-size:16px;margin:0 0 8px;color:var(--c1)}
.ws{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.w{border:2px solid var(--line);border-radius:12px;padding:12px 10px;text-align:center;cursor:pointer;background:#fff;font:inherit;color:var(--ink)}
.w b{display:block;font-family:"Fredoka",sans-serif;font-size:24px;font-weight:600;color:var(--c1);line-height:1.2}
.w span{display:block;font-size:12.5px;color:var(--muted);margin-top:4px;line-height:1.35}
.w.on{border-color:var(--gold);background:#fdf8ec}
.side{position:sticky;top:12px}
#card{width:100%;height:auto;display:block;border-radius:12px;box-shadow:0 8px 24px rgba(31,58,95,.15)}
.sw{display:flex;gap:8px;margin-top:4px}
.sw button{width:30px;height:30px;border-radius:50%;border:3px solid #fff;box-shadow:0 0 0 1.5px var(--line);cursor:pointer}
.sw button.on{box-shadow:0 0 0 2.5px var(--c1)}
@media (max-width:900px){.app{grid-template-columns:1fr}.side{position:static}.ws{grid-template-columns:1fr 1fr}}
"""


def woty_page():
    qs = ""
    for i, (q, opts) in enumerate(QUESTIONS):
        qs += (f'<div class="q"><h2>{i + 1}. {esc(q)}</h2><div class="ch" data-q="{i}">'
               + "".join(f'<button type="button" data-t="{t}">{esc(lbl)}</button>' for lbl, t in opts) + "</div></div>")
    sw = "".join(f'<button type="button" data-th="{k}" title="{n}" aria-label="{n}" style="background:{a}"></button>' for k, n, a, _, _ in THEMES)
    sample = ", ".join(w for w, _, _ in WORDS[:24])
    faq = [
        ("What is a word of the year?", "It is one word you pick to guide the whole year, instead of a long list of resolutions. When you have a decision to make, you ask which choice fits your word."),
        ("How does the generator pick words?", "Each answer points to a few themes, such as calm, courage or focus. The generator suggests words that match the most themes from your answers. Tap \"Show 3 more\" for other matches."),
        ("Can I type my own word?", "Yes. Type any word in the box under the suggestions and the card updates."),
        ("Is it free?", "Yes. No sign-up. Download the card as a PNG for your phone wallpaper, journal or planner."),
    ]
    body = f"""<h1>Word of the Year Generator 2027</h1>
<p class="lead">Answer three quick questions and get word of the year ideas that fit what you want from 2027. Pick one, make it into a card, and download it as an image for your lock screen, journal or planner. Free, no sign-up.</p>
<div class="app">
<div>
{qs}
<div class="sug">
  <h2>Your word ideas</h2>
  <div class="ws" id="ws"></div>
  <div class="row"><button class="btn" id="more" type="button">Show 3 more</button></div>
  <label for="own">Or type your own word</label>
  <input type="text" id="own" maxlength="16" placeholder="e.g. Brave">
</div>
</div>
<div class="side">
  <div class="panel">
    <canvas id="card" width="1080" height="1350" aria-label="Word of the year card"></canvas>
    <label for="name">Your name (optional)</label>
    <input type="text" id="name" maxlength="28" placeholder="Shown at the bottom of the card">
    <label>Color</label>
    <div class="sw" id="sw">{sw}</div>
    <div class="row"><button class="btn primary" id="png" type="button">Download card (PNG)</button></div>
    <div class="hint">1080 × 1350 px, fits a phone screen and an Instagram post.</div>
  </div>
</div>
</div>

<section class="seo" id="how">
<h2>How to choose your word of the year</h2>
<p>A word of the year works best when it is short, positive and easy to act on. "Focus" tells you to say no to a new side project. "Rest" tells you to take the weekend off. If a word doesn't help you decide something on an ordinary Tuesday, keep looking.</p>
<h3>Three questions to find it</h3>
<p>Think about what you want more of, what got in your way this year, and how you want to feel next December. The generator turns your answers into themes and suggests words that cover them. Read each suggestion out loud; the right one usually feels a little uncomfortable and a little exciting.</p>
<h3>Keep the word in sight</h3>
<p>Download the card and set it as your lock screen, print it for your desk, or stick it on the first page of your planner. Write it at the top of your <a href="/2027-calendar-printable/">2027 calendar</a>, and turn it into concrete goals on a <a href="/">2027 goal bingo card</a>.</p>
<h3>Word of the year ideas</h3>
<p>{esc(sample)}.</p>
</section>
{faq_html(faq, "FAQ")}"""
    js = """<script>
const WORDS=__WORDS__,THEMES=__THEMES__;const $=id=>document.getElementById(id);
let ans=[null,null,null],shown=[],page=0,word="",theme="navy";
try{const s=JSON.parse(localStorage.getItem("woty-2027"));if(s){ans=s.ans||ans;word=s.word||"";theme=s.theme||theme;$("name").value=s.name||""}}catch(e){}
function save(){try{localStorage.setItem("woty-2027",JSON.stringify({ans,word,theme,name:$("name").value}))}catch(e){}}
function ranked(){const tags={};ans.forEach(a=>{if(a)a.split(",").forEach(t=>tags[t]=(tags[t]||0)+1)});
return WORDS.map((w,i)=>({w,s:w[1].split(",").reduce((a,t)=>a+(tags[t]||0),0)+((i*7919)%13)/100})).sort((a,b)=>b.s-a.s).map(x=>x.w)}
function list(){const r=ranked();shown=r.slice((page*3)%r.length,(page*3)%r.length+3);if(shown.length<3)shown=shown.concat(r.slice(0,3-shown.length));
$("ws").innerHTML=shown.map((w,i)=>'<button type="button" class="w'+(w[0]===word?" on":"")+'" data-i="'+i+'"><b>'+w[0]+'</b><span>'+w[2]+'</span></button>').join("");
$("ws").querySelectorAll(".w").forEach(b=>b.addEventListener("click",()=>{word=shown[+b.dataset.i][0];$("own").value="";list();draw();save()}));}
function meaning(){const f=WORDS.find(w=>w[0].toLowerCase()===word.toLowerCase());return f?f[2]:""}
function rr(x,X,Y,w,h,r){x.beginPath();x.moveTo(X+r,Y);x.arcTo(X+w,Y,X+w,Y+h,r);x.arcTo(X+w,Y+h,X,Y+h,r);x.arcTo(X,Y+h,X,Y,r);x.arcTo(X,Y,X+w,Y,r);x.closePath()}
function wrap(x,t,max){const ws=t.split(" "),L=[];let l="";for(const s of ws){const n=l?l+" "+s:s;if(x.measureText(n).width>max&&l){L.push(l);l=s}else l=n}if(l)L.push(l);return L}
function draw(){const th=THEMES.find(t=>t[0]===theme)||THEMES[0],cv=$("card"),x=cv.getContext("2d"),W=1080,H=1350;
const g=x.createLinearGradient(0,0,W,H);g.addColorStop(0,th[2]);g.addColorStop(1,th[3]);x.fillStyle=g;x.fillRect(0,0,W,H);
x.strokeStyle=th[4];x.globalAlpha=.55;x.lineWidth=4;rr(x,60,60,W-120,H-120,40);x.stroke();x.globalAlpha=1;
x.textAlign="center";x.textBaseline="middle";x.fillStyle=th[4];x.font="600 40px Fredoka,Nunito,Arial";
x.fillText("MY WORD FOR",W/2,330);x.font="600 64px Fredoka,Nunito,Arial";x.fillText("2027",W/2,400);
const w=(word||"Your word").trim();let fs=230;x.font="600 "+fs+"px Fredoka,Nunito,Arial";while(x.measureText(w).width>W-200&&fs>70){fs-=6;x.font="600 "+fs+"px Fredoka,Nunito,Arial"}
x.fillStyle="#fff";x.fillText(w,W/2,660);x.fillStyle=th[4];x.fillRect(W/2-60,790,120,6);
const m=word?meaning():"Answer the questions and pick a word.";if(m){x.fillStyle="rgba(255,255,255,.92)";x.font="600 46px Nunito,Arial";wrap(x,m,W-260).forEach((l,i)=>x.fillText(l,W/2,880+i*62))}
const nm=$("name").value.trim();if(nm){x.fillStyle="#fff";x.font="700 42px Nunito,Arial";x.fillText("— "+nm,W/2,1100)}
x.fillStyle="rgba(255,255,255,.6)";x.font="600 28px Nunito,Arial";x.fillText("bingocardgo.com",W/2,H-110);
document.querySelectorAll("#sw button").forEach(b=>b.classList.toggle("on",b.dataset.th===theme))}
document.querySelectorAll(".ch").forEach(c=>{const q=+c.dataset.q;c.querySelectorAll("button").forEach(b=>{if(ans[q]===b.dataset.t)b.classList.add("on");
b.addEventListener("click",()=>{ans[q]=b.dataset.t;c.querySelectorAll("button").forEach(z=>z.classList.toggle("on",z===b));page=0;list();if(!word||!WORDS.some(w=>w[0]===word)){word=shown[0][0];list()}draw();save()})})});
$("more").addEventListener("click",()=>{page++;list()});
$("own").addEventListener("input",e=>{word=e.target.value.trim();list();draw();save()});
$("name").addEventListener("input",()=>{draw();save()});
document.querySelectorAll("#sw button").forEach(b=>b.addEventListener("click",()=>{theme=b.dataset.th;draw();save()}));
$("png").addEventListener("click",()=>{draw();const a=document.createElement("a");a.download="word-of-the-year-2027-"+(word||"card").toLowerCase().replace(/[^a-z0-9]+/g,"-")+".png";a.href=$("card").toDataURL("image/png");a.click();
window.dataLayer=window.dataLayer||[];window.dataLayer.push({event:"woty_download",word})});
if(word&&!WORDS.some(w=>w[0]===word))$("own").value=word;
list();(document.fonts&&document.fonts.ready?document.fonts.ready:Promise.resolve()).then(draw);draw();
</script>""".replace("__WORDS__", json.dumps([[w, t, m] for w, t, m in WORDS])).replace("__THEMES__", json.dumps([list(t) for t in THEMES]))
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebApplication", "name": "Word of the Year Generator 2027", "applicationCategory": "LifestyleApplication", "operatingSystem": "Any",
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
         "description": "Answer three questions to get word of the year ideas for 2027, then download your word as a card image."},
        faq_ld(faq)]}
    return page("en", "/word-of-the-year-generator/", "Word of the Year Generator 2027 – Find Your One Word (Free Card)",
                "Find your word of the year for 2027. Answer three quick questions, get word ideas that fit your goals, and download your word as a free card for your phone, journal or planner. No sign-up.",
                "Word of the Year Generator 2027", "Answer 3 questions, get your one word for 2027, and download it as a card.",
                ld, WOTY_CSS, body, js)


def main(root):
    for path, html in (("/ja/otoshidama/", oto_page()), ("/word-of-the-year-generator/", woty_page())):
        d = os.path.join(root, path.strip("/"))
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(html)
        print("page", path)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
