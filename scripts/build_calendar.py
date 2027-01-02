"""2027 printable calendar: EN /2027-calendar-printable/ and JA /ja/2027-calendar/,
plus the PDF downloads in /downloads/2027-calendar/.

    python3 scripts/build_calendar.py .          # pages + PDFs (needs google-chrome and qpdf)
    python3 scripts/build_calendar.py . --no-pdf # pages only

Then run site_chrome.py as usual.

Holiday sources
- US: OPM federal holiday schedule 2027 (https://www.opm.gov/policy-data-oversight/pay-leave/federal-holidays/).
  Days that fall on a weekend are also marked on the observed weekday.
- Japan: 内閣府「国民の祝日について」令和9年（2027年）(https://www8.cao.go.jp/chosei/shukujitsu/gaiyou.html).
"""
import calendar
import datetime as dt
import json
import os
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(__file__))
from page_shell import page, faq_ld, faq_html, esc  # noqa: E402

YEAR = 2027
SITE = "https://www.bingocardgo.com"
EN_PATH = "/2027-calendar-printable/"
JA_PATH = "/ja/2027-calendar/"
DL = "/downloads/2027-calendar/"

US_HOL = {
    "01-01": "New Year's Day", "01-18": "Martin Luther King Jr. Day", "02-15": "Presidents' Day",
    "05-31": "Memorial Day", "06-18": "Juneteenth (observed)", "06-19": "Juneteenth",
    "07-04": "Independence Day", "07-05": "Independence Day (observed)", "09-06": "Labor Day",
    "10-11": "Columbus Day", "11-11": "Veterans Day", "11-25": "Thanksgiving",
    "12-24": "Christmas (observed)", "12-25": "Christmas Day", "12-31": "New Year's Day (observed)",
}
JA_HOL = {
    "01-01": "元日", "01-11": "成人の日", "02-11": "建国記念の日", "02-23": "天皇誕生日",
    "03-21": "春分の日", "03-22": "振替休日", "04-29": "昭和の日", "05-03": "憲法記念日",
    "05-04": "みどりの日", "05-05": "こどもの日", "07-19": "海の日", "08-11": "山の日",
    "09-20": "敬老の日", "09-23": "秋分の日", "10-11": "スポーツの日", "11-03": "文化の日",
    "11-23": "勤労感謝の日",
}
EN_MONTHS = list(calendar.month_name)[1:]
EN_DOW = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
EN_DOW_LONG = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
JA_DOW = ["日", "月", "火", "水", "木", "金", "土"]

# variant key -> (lang, paper, week start 0=Sun 1=Mon)
VARIANTS = {
    "en-letter-sun": ("en", "letter", 0), "en-letter-mon": ("en", "letter", 1),
    "en-a4-sun": ("en", "a4", 0), "en-a4-mon": ("en", "a4", 1),
    "ja-a4-sun": ("ja", "a4", 0), "ja-a4-mon": ("ja", "a4", 1),
}


def weeks(m, start):
    """Rows of 7 day numbers (0 = blank) for month m, week starting Sunday (0) or Monday (1)."""
    first = dt.date(YEAR, m, 1)
    lead = (first.isoweekday() % 7 - start) % 7  # isoweekday: Mon=1..Sun=7 -> Sun=0
    n = calendar.monthrange(YEAR, m)[1]
    cells = [0] * lead + list(range(1, n + 1))
    cells += [0] * (-len(cells) % 7)
    return [cells[i:i + 7] for i in range(0, len(cells), 7)]


def dow_order(start):
    return [(start + i) % 7 for i in range(7)]  # 0=Sun


def file_name(key, m=None):
    lang = VARIANTS[key][0]
    if m is None:
        return f"{DL}{key}/2027-calendar-{key}.pdf"
    mname = EN_MONTHS[m - 1].lower() if lang == "en" else f"{m:02d}"
    return f"{DL}{key}/2027-{m:02d}-{mname}-calendar-{key}.pdf" if lang == "en" else f"{DL}{key}/2027-{m:02d}-calendar-{key}.pdf"


# ---------------------------------------------------------------- PDF pages

def print_html(key):
    lang, paper, start = VARIANTS[key]
    size = "11in 8.5in" if paper == "letter" else "297mm 210mm"
    grid_h = 152 if paper == "letter" else 146  # mm left for the day rows
    hol = US_HOL if lang == "en" else JA_HOL
    font = '"Fira Sans","DejaVu Sans",sans-serif' if lang == "en" else '"Noto Sans CJK JP","IPAGothic",sans-serif'
    pages = []
    for m in range(1, 13):
        rows = weeks(m, start)
        head = "".join(
            f'<th class="{"sun" if d == 0 else "sat" if d == 6 else ""}">{EN_DOW_LONG[d] if lang == "en" else JA_DOW[d]}</th>'
            for d in dow_order(start))
        body = ""
        notes = []
        for r in rows:
            body += "<tr>"
            for i, day in enumerate(r):
                d = dow_order(start)[i]
                cls = ["sun" if d == 0 else "sat" if d == 6 else ""]
                if not day:
                    body += '<td class="x"></td>'
                    continue
                h = hol.get(f"{m:02d}-{day:02d}", "")
                if h:
                    cls.append("hol")
                    notes.append((day, h))
                body += (f'<td class="{" ".join(c for c in cls if c)}"><b>{day}</b>'
                         + (f'<span>{esc(h)}</span>' if h else "") + "</td>")
            body += "</tr>"
        title = (f'<h1>{EN_MONTHS[m - 1]} <em>{YEAR}</em></h1>' if lang == "en"
                 else f'<h1>{YEAR}年 <em>{m}月</em></h1>')
        sub = ("US federal holidays marked" if lang == "en" else "祝日・振替休日入り")
        pages.append(f'<section class="pg"><div class="hd">{title}<p>{sub} · bingocardgo.com</p></div>'
                     f'<table class="cal r{len(rows)}"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>'
                     f'<div class="nt"><span>{"Notes" if lang == "en" else "メモ"}</span></div></section>')
    sun_col = "#c8463c" if lang == "ja" else "#1f3a5f"
    return f"""<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><style>
@page{{size:{size};margin:9mm 10mm}}
*{{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
html,body{{margin:0;padding:0}}
body{{font-family:{font};color:#1d232b}}
.pg{{break-after:page;page-break-after:always}}
.pg:last-child{{break-after:auto;page-break-after:auto}}
.hd{{display:flex;align-items:baseline;justify-content:space-between;border-bottom:2.2pt solid #1f3a5f;padding-bottom:1.5mm;margin-bottom:2.5mm}}
h1{{margin:0;font-size:28pt;font-weight:700;color:#1f3a5f;letter-spacing:.3pt;line-height:1.1}}
h1 em{{font-style:normal;color:#c9a24b}}
.hd p{{margin:0;font-size:8.5pt;color:#8a94a0}}
table.cal{{width:100%;border-collapse:separate;border-spacing:0;table-layout:fixed;border-left:0.6pt solid #b9c3cf}}
.cal.r4 td{{height:{grid_h/4:.1f}mm}}.cal.r5 td{{height:{grid_h/5:.1f}mm}}.cal.r6 td{{height:{grid_h/6:.1f}mm}}
.cal th{{height:7mm;font-size:9.5pt;font-weight:700;color:#fff;background:#1f3a5f;border:0}}
.cal td{{border:0;border-right:0.6pt solid #b9c3cf;border-bottom:0.6pt solid #b9c3cf;vertical-align:top;padding:1.2mm 1.6mm;position:relative}}
.cal td b{{display:block;font-size:13pt;font-weight:700;line-height:1;color:#1f3a5f}}
.cal td span{{display:block;margin-top:1mm;font-size:7pt;line-height:1.2;color:#c8463c;font-weight:600}}
.cal td.sat,.cal td.sun{{background:#f3f6fa}}
.cal td.sun b{{color:{sun_col}}}
{".cal td.sat b{color:#2f6db3}.cal th.sun{background:#c8463c;border-color:#c8463c}.cal th.sat{background:#2f6db3;border-color:#2f6db3}" if lang == "ja" else ""}
.cal td.hol b{{color:#c8463c}}
.cal td.x{{background:#fafbfc}}
.nt{{height:17mm;margin-top:2.5mm;border:0.6pt solid #b9c3cf;border-radius:1.5mm;padding:1mm 2mm;
  background:repeating-linear-gradient(#fff 0 5.4mm,#d6dde6 5.4mm 5.6mm)}}
.nt span{{font-size:7.5pt;font-weight:700;color:#8a94a0;background:#fff;padding-right:1.5mm}}
</style></head><body>{"".join(pages)}</body></html>"""


def build_pdfs(root):
    chrome = shutil.which("google-chrome") or shutil.which("chromium")
    qpdf = shutil.which("qpdf")
    if not chrome or not qpdf:
        sys.exit("google-chrome and qpdf are needed for the PDFs (or pass --no-pdf)")
    tmp = tempfile.mkdtemp()
    for key in VARIANTS:
        out_dir = os.path.join(root, DL.strip("/"), key)
        os.makedirs(out_dir, exist_ok=True)
        src = os.path.join(tmp, key + ".html")
        open(src, "w", encoding="utf-8").write(print_html(key))
        full = os.path.join(root, file_name(key).lstrip("/"))
        subprocess.run([chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                        "--run-all-compositor-stages-before-draw", f"--print-to-pdf={full}", "file://" + src],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        n = int(subprocess.run([qpdf, "--show-npages", full], capture_output=True, text=True).stdout)
        assert n == 12, (key, n)
        for m in range(1, 13):
            one = os.path.join(root, file_name(key, m).lstrip("/"))
            subprocess.run([qpdf, "--empty", "--pages", full, str(m), "--", one], check=True)
        print("pdf", key)
    shutil.rmtree(tmp)


# ---------------------------------------------------------------- web pages

TOOL_CSS = """
.tb{display:flex;flex-wrap:wrap;align-items:flex-end;gap:12px 24px;margin-bottom:18px}
.tb .cg h2{margin:0 0 6px}
.seg{display:flex;border:1px solid var(--line);border-radius:9px;overflow:hidden;min-width:210px}
.seg button{flex:1;border:0;background:#fff;padding:9px 14px;font:inherit;font-size:14px;font-weight:700;color:var(--muted);cursor:pointer}
.seg button+button{border-left:1px solid var(--line)}
.seg button.on{background:var(--c1);color:#fff}
.dl-all{padding:11px 20px;font-size:16px}
.tb .hint{flex-basis:100%;margin-top:0}
.months{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}
.mo{background:#fff;border:1px solid var(--line);border-radius:12px;padding:12px 12px 10px}
.mo h3{margin:0 0 6px;font-size:17px;color:var(--c1);display:flex;justify-content:space-between;align-items:center}
.mo h3 a{font-family:inherit;font-size:12px;font-weight:700;color:#fff;background:var(--c1);border-radius:6px;padding:4px 9px;text-decoration:none}
.mo h3 a:hover{background:#2c5282}
table.mc{width:100%;border-collapse:collapse;table-layout:fixed;font-size:12px;text-align:center}
.mc th{font-weight:800;color:var(--muted);font-size:10.5px;padding:2px 0}
.mc td{padding:3px 0;border-radius:5px}
.mc .w{color:#8a94a0}
.mc .h{background:#fbe9e7;color:var(--red);font-weight:800}
.mo ul{list-style:none;margin:6px 0 0;padding:6px 0 0;border-top:1px dashed var(--line);font-size:12px;color:var(--muted);line-height:1.5}
.mo ul b{color:var(--red)}
@media (max-width:980px){.months{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media (max-width:760px){.months{grid-template-columns:repeat(2,minmax(0,1fr))}.tb .cg,.dl-all{flex-basis:100%}.seg{min-width:0}.dl-all{text-align:center}}
@media (max-width:480px){.months{grid-template-columns:1fr}}
"""
JA_EXTRA_CSS = ".mc .su{color:var(--red)}.mc .sa{color:#2f6db3}"


def mini_month(lang, m, start):
    hol = US_HOL if lang == "en" else JA_HOL
    names = EN_DOW if lang == "en" else JA_DOW
    th = "".join(f"<th>{names[d][0] if lang == 'en' else names[d]}</th>" for d in dow_order(start))
    rows = ""
    for r in weeks(m, start):
        rows += "<tr>"
        for i, day in enumerate(r):
            d = dow_order(start)[i]
            c = []
            if lang == "ja":
                c.append("su" if d == 0 else "sa" if d == 6 else "")
            elif d in (0, 6):
                c.append("w")
            if day and f"{m:02d}-{day:02d}" in hol:
                c.append("h")
            cl = " ".join(x for x in c if x)
            rows += f'<td{f" class={chr(34)}{cl}{chr(34)}" if cl else ""}>{day or ""}</td>'
        rows += "</tr>"
    return f'<table class="mc"><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table>'


def month_cards(lang, key):
    hol = US_HOL if lang == "en" else JA_HOL
    start = VARIANTS[key][2]
    out = []
    for m in range(1, 13):
        name = EN_MONTHS[m - 1] if lang == "en" else f"{m}月"
        hs = [(int(k[3:]), v) for k, v in hol.items() if int(k[:2]) == m]
        lis = "".join(f"<li><b>{d}</b> {esc(v)}</li>" if lang == "en" else f"<li><b>{d}日</b> {esc(v)}</li>" for d, v in hs)
        label = "PDF"
        aria = f"Download {name} 2027 calendar PDF" if lang == "en" else f"2027年{m}月のカレンダーPDFをダウンロード"
        out.append(f'<div class="mo"><h3>{name}{" 2027" if lang == "en" else ""}<a class="mdl" data-m="{m}" href="{file_name(key, m)}" download aria-label="{aria}">{label}</a></h3>'
                   f'<div class="mg" data-m="{m}">{mini_month(lang, m, start)}</div>'
                   + (f"<ul>{lis}</ul>" if lis else "") + "</div>")
    return "\n".join(out)


def tool_js(lang, default_key):
    files = {k: {"all": file_name(k), "m": [file_name(k, m) for m in range(1, 13)]} for k, v in VARIANTS.items() if v[0] == lang}
    hol = US_HOL if lang == "en" else JA_HOL
    names = [d[0] for d in EN_DOW] if lang == "en" else JA_DOW
    return f"""<script>
const FILES={json.dumps(files)},HOL={json.dumps(hol, ensure_ascii=False)},DOW={json.dumps(names, ensure_ascii=False)},LANG="{lang}";
let st={{paper:"{VARIANTS[default_key][1]}",start:{VARIANTS[default_key][2]}}};
try{{const s=JSON.parse(localStorage.getItem("cal2027-{lang}"));if(s&&s.paper&&(s.start===0||s.start===1))st=s}}catch(e){{}}
function key(){{return LANG+"-"+st.paper+"-"+(st.start?"mon":"sun")}}
function weeks(m,start){{const lead=(new Date(2027,m-1,1).getDay()-start+7)%7,n=new Date(2027,m,0).getDate(),c=[];for(let i=0;i<lead;i++)c.push(0);for(let d=1;d<=n;d++)c.push(d);while(c.length%7)c.push(0);const r=[];for(let i=0;i<c.length;i+=7)r.push(c.slice(i,i+7));return r}}
function mini(m){{const o=[0,1,2,3,4,5,6].map(i=>(st.start+i)%7);let h="<table class=\\"mc\\"><thead><tr>"+o.map(d=>"<th>"+DOW[d]+"</th>").join("")+"</tr></thead><tbody>";
for(const r of weeks(m,st.start)){{h+="<tr>";r.forEach((day,i)=>{{const d=o[i],c=[];if(LANG==="ja")c.push(d===0?"su":d===6?"sa":"");else if(d===0||d===6)c.push("w");
if(day&&HOL[String(m).padStart(2,"0")+"-"+String(day).padStart(2,"0")])c.push("h");const cl=c.filter(Boolean).join(" ");h+="<td"+(cl?" class=\\""+cl+"\\"":"")+">"+(day||"")+"</td>"}});h+="</tr>"}}
return h+"</tbody></table>"}}
function render(){{const k=key(),f=FILES[k];document.getElementById("dlAll").href=f.all;
document.querySelectorAll(".mdl").forEach(a=>{{a.href=f.m[+a.dataset.m-1]}});document.querySelectorAll(".mg").forEach(g=>{{g.innerHTML=mini(+g.dataset.m)}});
document.querySelectorAll(".seg button").forEach(b=>b.classList.toggle("on",String(st[b.dataset.k])===b.dataset.v));
try{{localStorage.setItem("cal2027-{lang}",JSON.stringify(st))}}catch(e){{}}}}
document.querySelectorAll(".seg button").forEach(b=>b.addEventListener("click",()=>{{st[b.dataset.k]=b.dataset.k==="start"?+b.dataset.v:b.dataset.v;render()}}));
document.addEventListener("click",e=>{{const a=e.target.closest("#dlAll,.mdl");if(a){{window.dataLayer=window.dataLayer||[];window.dataLayer.push({{event:"calendar_download",file:a.getAttribute("href")}})}}}});
render();
</script>"""


def en_page():
    key = "en-letter-sun"
    faq = [
        ("Is this 2027 calendar free to print?", "Yes. Every PDF is free, with no sign-up and no watermark. Print as many copies as you like for home, school or the office."),
        ("Which paper sizes are there?", "US Letter (8.5 × 11 in) and A4. Both are landscape, one month per page. Print at 100% scale (or \"Actual size\") so nothing gets cut off."),
        ("Can the week start on Monday?", "Yes. Pick \"Monday\" above and every download switches to Monday-first weeks."),
        ("Which holidays are on the calendar?", "The 11 US federal holidays for 2027. When a holiday falls on a weekend, the weekday when federal offices close is marked as \"(observed)\": Juneteenth on Friday June 18, Independence Day on Monday July 5, Christmas on Friday December 24, and New Year's Day 2028 on Friday December 31."),
        ("Is there a one-page 2027 calendar?", "This page has one month per page so there is room to write. The full-year PDF puts all 12 months in a single 12-page file."),
    ]
    hol_rows = "".join(f"<tr><td>{dt.date(YEAR, int(k[:2]), int(k[3:])).strftime('%A, %B %-d')}</td><td>{esc(v)}</td></tr>" for k, v in US_HOL.items())
    body = f"""<h1>2027 Calendar Printable (Free PDF)</h1>
<p class="lead">Need a calendar for the fridge? This free printable 2027 calendar has one month per page, landscape, with US federal holidays and a box for notes. Print all 12 months in one PDF or just the month you need, on Letter or A4, Sunday or Monday start. No sign-up. <a href="{JA_PATH}" hreflang="ja" lang="ja">日本語版（祝日入り）</a></p>
<div class="app">
<div class="panel tb">
  <div class="cg"><h2>Paper size</h2><div class="seg"><button data-k="paper" data-v="letter" class="on">US Letter</button><button data-k="paper" data-v="a4">A4</button></div></div>
  <div class="cg"><h2>Week starts on</h2><div class="seg"><button data-k="start" data-v="0" class="on">Sunday</button><button data-k="start" data-v="1">Monday</button></div></div>
  <a class="btn primary dl-all" id="dlAll" href="{file_name(key)}" download>Download all 12 months (PDF)</a>
  <div class="hint">One month per page, landscape. Print at 100% scale. Or download a single month with the PDF button on each month.</div>
</div>
<div class="months">
{month_cards("en", key)}
</div>
</div>

<section class="seo" id="how">
<h2>2027 monthly calendar printable</h2>
<p>Each month gets its own landscape page with large day boxes, so you can write appointments, birthdays, bills and school dates right on it. A lined notes box at the bottom of every page holds the things that don't fit in a day. Weekends are shaded, and federal holidays are printed in the day box.</p>
<h3>2027 calendar PDF: what's in the download</h3>
<p>The full-year file is a 12-page PDF, January to December 2027. Each month is also available as its own one-page PDF if you only need the next few weeks. Choose US Letter or A4, and a Sunday or Monday start: the month previews and every download link above switch to match.</p>
<h3>How to print</h3>
<p>Open the PDF, choose Print, set the paper to the same size you downloaded, and keep the scale at 100% (or "Actual size"). Landscape is already set in the file. Ordinary printer paper works; heavier paper holds up better on a fridge or wall.</p>
<h3>Plan the year, not just the dates</h3>
<p>A calendar shows when; it helps to also decide what. Make a <a href="/">2027 goal bingo card</a>, track daily routines with the <a href="/habit-tracker/">habit tracker</a>, or pick a <a href="/word-of-the-year-generator/">word of the year</a> to write at the top of January.</p>
</section>
<section class="seo" id="holidays">
<h2>US federal holidays 2027</h2>
<table><thead><tr><th>Date</th><th>Holiday</th></tr></thead><tbody>{hol_rows}</tbody></table>
<p class="src">Source: U.S. Office of Personnel Management, federal holiday schedule for 2027. "(observed)" is the weekday federal offices close when the holiday falls on a weekend.</p>
</section>
{faq_html(faq, "FAQ")}"""
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebApplication", "name": "2027 Calendar Printable", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any",
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
         "description": "Free printable 2027 monthly calendar PDF with US federal holidays, Letter or A4, Sunday or Monday start."},
        faq_ld(faq)]}
    return page("en", EN_PATH, "2027 Calendar Printable – Free Monthly PDF with Holidays (Letter & A4)",
                "Free printable 2027 calendar PDF with US holidays: one month per page, US Letter or A4, Sunday or Monday start. Download all 12 months or just one.",
                "2027 Calendar Printable – Free Monthly PDF", "One month per page, US holidays, Letter or A4. Free 2027 calendar PDF.",
                ld, TOOL_CSS, body, tool_js("en", key),
                [("en", SITE + EN_PATH), ("ja", SITE + JA_PATH), ("x-default", SITE + EN_PATH)])


def ja_page():
    key = "ja-a4-sun"
    faq = [
        ("2027年のカレンダーは無料で印刷できますか？", "はい。登録なしで、すべてのPDFを無料でダウンロード・印刷できます。家庭・学校・職場で何枚印刷しても大丈夫です。"),
        ("用紙サイズは？", "A4横です。1か月1ページで、印刷するときは倍率を100%（実際のサイズ）にしてください。"),
        ("月曜始まりにできますか？", "できます。上の「週の始まり」で「月曜」を選ぶと、プレビューとすべてのダウンロードが月曜始まりに切り替わります。"),
        ("祝日は入っていますか？", "2027年の国民の祝日16日と振替休日（3月22日）を入れています。日付は内閣府の発表にもとづいています。"),
        ("2027年の連休は？", "ゴールデンウィークは5月1日（土）から5日（水）まで、カレンダーどおりで5連休です。3月は20日（土）から22日（月・振替休日）まで3連休になります。"),
    ]
    hol_rows = "".join(f"<tr><td>{int(k[:2])}月{int(k[3:])}日（{JA_DOW[dt.date(YEAR, int(k[:2]), int(k[3:])).isoweekday() % 7]}）</td><td>{esc(v)}</td></tr>" for k, v in JA_HOL.items())
    body = f"""<h1>2027年カレンダー 無料ダウンロード・印刷（祝日入り）</h1>
<p class="lead">冷蔵庫や机に貼る2027年（令和9年）のカレンダーを、無料で印刷できます。A4横・1か月1ページで、祝日・振替休日とメモ欄つき。12か月まとめてPDFにも、必要な月だけにもできます。日曜始まり・月曜始まりもお好みで。登録はいりません。</p>
<div class="app">
<div class="panel tb">
  <div class="cg"><h2>週の始まり</h2><div class="seg"><button data-k="start" data-v="0" class="on">日曜</button><button data-k="start" data-v="1">月曜</button></div></div>
  <a class="btn primary dl-all" id="dlAll" href="{file_name(key)}" download>12か月分をダウンロード（PDF）</a>
  <div class="hint">A4横・1か月1ページ。印刷は倍率100%で。1か月だけ欲しいときは、各月の「PDF」ボタンからどうぞ。</div>
</div>
<div class="months">
{month_cards("ja", key)}
</div>
</div>

<section class="seo" id="how">
<h2>2027 カレンダー 無料 印刷：PDFの中身</h2>
<p>1か月を1枚のA4横に大きく入れています。日付のマスが広いので、予定・誕生日・ゴミの日・学校行事などを直接書き込めます。土曜は青、日曜と祝日は赤で、祝日名はマスの中に入っています。下にはメモ欄があります。</p>
<h3>12か月まとめて、または1か月ずつ</h3>
<p>「12か月分」は1月から12月までの12ページのPDFです。月ごとのPDFは1ページずつなので、来月の分だけ印刷したいときに便利です。日曜始まり・月曜始まりを切り替えると、プレビューとダウンロードの両方が変わります。</p>
<h3>印刷のしかた</h3>
<p>PDFを開いて印刷を選び、用紙をA4、倍率を100%（実際のサイズ）にしてください。横向きはPDFに設定済みです。普通紙で十分ですが、冷蔵庫や壁に貼るなら少し厚めの紙がおすすめです。</p>
<h3>1年の計画にも</h3>
<p>日付だけでなく、今年やることも決めておくと続きます。<a href="/ja/mandala-chart/">マンダラチャート</a>で目標を整理したり、<a href="/ja/">目標ビンゴ</a>を作ったりもできます。お正月の準備には<a href="/ja/otoshidama/">お年玉の相場と計算</a>もどうぞ。</p>
</section>
<section class="seo" id="holidays">
<h2>2027年（令和9年）の祝日一覧</h2>
<table><thead><tr><th>日付</th><th>祝日</th></tr></thead><tbody>{hol_rows}</tbody></table>
<p class="src">出典：内閣府「国民の祝日について」（令和9年・2027年）。春分の日・秋分の日は国立天文台の暦要項にもとづく日付です。</p>
</section>
{faq_html(faq, "よくある質問")}"""
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebApplication", "name": "2027年カレンダー 無料印刷", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any", "inLanguage": "ja",
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "JPY"},
         "description": "2027年の祝日入りカレンダーPDFを無料でダウンロード。A4横・1か月1ページ、日曜始まり・月曜始まり。"},
        faq_ld(faq)]}
    return page("ja", JA_PATH, "2027年カレンダー 無料ダウンロード・印刷｜祝日入り A4 PDF",
                "2027年（令和9年）のカレンダーを無料で印刷。A4横・1か月1ページ、祝日・振替休日とメモ欄つき。12か月まとめたPDFと月ごとのPDF、日曜始まり・月曜始まりを選べます。登録不要。",
                "2027年カレンダー 無料ダウンロード・印刷（祝日入り）", "A4横・1か月1ページ。祝日入りの2027年カレンダーPDFを無料で。",
                ld, TOOL_CSS + JA_EXTRA_CSS, body, tool_js("ja", key),
                [("en", SITE + EN_PATH), ("ja", SITE + JA_PATH), ("x-default", SITE + EN_PATH)])


def main(root, pdf=True):
    for path, html in ((EN_PATH, en_page()), (JA_PATH, ja_page())):
        d = os.path.join(root, path.strip("/"))
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(html)
        print("page", path)
    if pdf:
        build_pdfs(root)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".", "--no-pdf" not in sys.argv)
