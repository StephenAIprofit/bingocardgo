"""Write a filled example card and the idea list into the static HTML of the
home pages, so both show up in the page source. Run after build_fr / build_ja
and before site_chrome:

    python3 scripts/build_fr.py . && python3 scripts/build_ja.py . && \
    python3 scripts/home_static.py . && python3 scripts/site_chrome.py .
"""
import html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

E = html.escape
IDEA_TEXT = {
    "en": ("Bingo card ideas for 2027",
           "Use these as squares on your card, or as a starting point for your own. Each category below is also in the “Fill empty squares” menu above. Prefer to write by hand? Print a <a href=\"/blank-bingo-card-template/\">blank bingo card template</a>. Reading more in 2027? Try <a href=\"/reading-bingo-2027/\">reading bingo</a>. Want more to choose from? my365plan has <a href=\"https://my365plan.com/blog-2027-goals-bingo\" target=\"_blank\" rel=\"noopener\">81 goal bingo ideas sorted by life area</a>."),
    "ja": ("2027年ビンゴカードの目標アイデア",
           "マスに入れる目標の例です。そのまま使っても、自分向けに書き換えてもかまいません。上の「空いたマスを埋める例」のメニューでも同じジャンルを選べます。"),
    "fr": ("Idées pour ton bingo objectifs 2027",
           "Mets-les dans les cases de ta carte, telles quelles ou à ta façon. Chaque catégorie se retrouve aussi dans le menu « Remplir les cases vides » plus haut. Tu préfères écrire à la main ? Clique sur « Modèle vierge » pour imprimer une carte vide."),
}
# one line under the intro: the list items can be clicked
PICK_TEXT = {
    "en": ("Click an idea to add it to “Your goals”, then click “Make my card”.", "added", "Make my card"),
    "fr": ("Clique sur une idée pour l’ajouter à « Tes objectifs », puis sur « Créer ma carte ».", "dans ta liste", "Créer ma carte"),
    "ja": ("目標をクリックすると「あなたの目標」に追加されます。追加したら「カードを作る」を押してください。", "件追加", "カードを作る"),
}
PICK_JS = r"""<script id="hs-js">(function(){var t=document.getElementById("goals"),sec=document.getElementById("ideas"),bar=document.getElementById("hsBar");if(!t||!sec)return;
function cur(){return t.value.split("\n").map(function(s){return s.trim()}).filter(Boolean)}
function mark(){var c=cur(),n=0;sec.querySelectorAll("ul.il li[tabindex]").forEach(function(li){var on=c.indexOf(li.textContent)>=0;li.classList.toggle("on",on);if(on)n++;var tp=li.nextElementSibling;if(tp&&tp.classList.contains("hs-tip"))tp.hidden=!on});
 if(bar){bar.hidden=!n;bar.querySelector("b").textContent=n}}
sec.addEventListener("click",function(e){var li=e.target.closest("ul.il li[tabindex]");if(!li)return;var c=cur(),x=li.textContent,i=c.indexOf(x);if(i<0)c.push(x);else c.splice(i,1);
 t.value=c.join("\n");t.dispatchEvent(new Event("input",{bubbles:true}));mark()});
sec.addEventListener("keydown",function(e){if((e.key==="Enter"||e.key===" ")&&e.target.matches("ul.il li[tabindex]")){e.preventDefault();e.target.click()}});
if(bar)bar.querySelector("button").addEventListener("click",function(){var m=document.getElementById("make");if(m)m.click();var g=document.getElementById("grid");(g||t).scrollIntoView({behavior:"smooth",block:"center"})});
t.addEventListener("input",mark);mark()})();</script>"""
# a short tip shown under an idea once it is picked
TIPS = {
    ("en", "Learn 100 words in a new language"):
        '<li class="hs-tip" hidden>Learning Japanese? Start with the <a href="https://hiragana-chart.com/?utm_source=bingocardgo&amp;utm_medium=referral&amp;utm_campaign=sister-site&amp;utm_content=home-en" target="_blank" rel="noopener">hiragana chart</a> at hiragana-chart.com.</li>',
    ("fr", "Apprendre 100 mots d'une nouvelle langue"):
        '<li class="hs-tip" hidden>Tu veux apprendre le japonais ? Commence par les hiragana sur <a href="https://hiragana-chart.com/?utm_source=bingocardgo&amp;utm_medium=referral&amp;utm_campaign=sister-site&amp;utm_content=home-fr" target="_blank" rel="noopener">hiragana-chart.com</a> (site en anglais).</li>',
}
OLD = re.compile(r'<section class="seo" id="ideas">\s*<h2>[^<]*</h2>\s*<p>.*?</p>\s*<ul class="ideas" id="ideaList"></ul>\s*</section>\n?', re.S)
JSLINE = '$("ideaList").innerHTML=Object.values(IDEAS).flat().map(t=>`<li>${t}</li>`).join("");'

CSS = ('<style id="hs-css">ul.il{columns:3;column-gap:24px;margin:4px 0 0;padding-left:1.2em}ul.il li{break-inside:avoid;margin:0 0 3px}'
       'ul.il li{cursor:pointer;border-radius:4px}ul.il li:hover{color:#1f3a5f;text-decoration:underline}ul.il li.on{color:#2f6f4f;font-weight:700}ul.il li.hs-tip{list-style:none;cursor:auto;font-size:13.5px;color:#5b6672;margin:-1px 0 6px}ul.il li.hs-tip:hover{color:#5b6672;text-decoration:none}ul.il li.hs-tip a{color:#1f3a5f;font-weight:700}ul.il li.on::after{content:" ✓"}'
       '.hs-pick{font-size:14px;color:#5b6672;margin:-4px 0 6px}'
       '.hs-bar{position:fixed;left:50%;bottom:14px;transform:translateX(-50%);z-index:60;display:flex;align-items:center;gap:12px;background:#1f3a5f;color:#fff;'
       'padding:8px 8px 8px 16px;border-radius:999px;box-shadow:0 6px 20px rgba(0,0,0,.2);font-weight:700;font-size:14px;white-space:nowrap}'
       '.hs-bar[hidden]{display:none}.hs-bar button{border:0;background:#c9a24b;color:#fff;font:inherit;font-weight:800;padding:8px 14px;border-radius:999px;cursor:pointer}'
       '@media print{.hs-bar{display:none!important}}'
       '@media (max-width:700px){ul.il{columns:2}}</style>')


def ideas_of(s):
    m = re.search(r"const IDEAS=(\{.*?\});", s, re.S)
    return json.loads(re.sub(r"(\w+):\[", r'"\1":[', m.group(1)))


def labels_of(s):
    m = re.search(r'<select id="cat">(.*?)</select>', s, re.S)
    return dict(re.findall(r'<option value="(\w+)">(.*?)</option>', m.group(1)))


def sample(ideas):
    cats = list(ideas)
    out, k = [], 0
    while len(out) < 24:
        lst = ideas[cats[k % len(cats)]]
        i = k // len(cats)
        if i < len(lst) and lst[i] not in out:
            out.append(lst[i])
        k += 1
    out.insert(12, "FREE")
    return out


SITE = "https://www.bingocardgo.com"
OG = {"en": ("/", "en_US", "2027 goal bingo card with goals filled in"),
      "fr": ("/fr/", "fr_FR", "Carte bingo objectifs 2027 remplie"),
      "ja": ("/ja/", "ja_JP", "目標を書き込んだ2027年の目標ビンゴカード")}


def og(s, lang):
    url, loc, alt = OG[lang]
    s = re.sub(r"<!--og-->.*?<!--/og-->\n", "", s, flags=re.S)
    img = f"{SITE}/img/og/home-{lang}.png"
    block = ("<!--og-->"
             f'<meta property="og:url" content="{SITE}{url}">\n<meta property="og:site_name" content="bingocardgo">\n'
             f'<meta property="og:image" content="{img}">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
             f'<meta property="og:image:alt" content="{alt}">\n<meta name="twitter:card" content="summary_large_image">\n<meta name="twitter:image" content="{img}">'
             "<!--/og-->\n")
    i = s.index('<meta property="og:type" content="website">\n') + len('<meta property="og:type" content="website">\n')
    return s[:i] + block + s[i:]


def run(path, lang):
    s = open(path, encoding="utf-8").read()
    s = og(s, lang)
    ideas = ideas_of(s)
    cells = sample(ideas)
    grid = "".join('<div class="cell free done">FREE</div>' if i == 12 else f'<div class="cell">{E(t)}</div>'
                   for i, t in enumerate(cells))
    s, n = re.subn(r'<div class="letters" id="lettersRow"[^>]*>.*?</div>\s*<div class="grid" id="grid"[^>]*>.*?</div>(?=\n\s*</div>\n\s*<div class="mode")',
                   '<div class="letters" id="lettersRow" style="display:grid;grid-template-columns:repeat(5,1fr)">'
                   + "".join(f"<div>{x}</div>" for x in "BINGO") + '</div>\n    <div class="grid" id="grid" style="grid-template-columns:repeat(5,1fr)">'
                   + grid + "</div>", s, flags=re.S)
    if n != 1:  # first run: empty containers
        s, n = re.subn(r'<div class="letters" id="lettersRow"></div>\s*<div class="grid" id="grid"></div>',
                       '<div class="letters" id="lettersRow" style="display:grid;grid-template-columns:repeat(5,1fr)">'
                       + "".join(f"<div>{x}</div>" for x in "BINGO") + '</div>\n    <div class="grid" id="grid" style="grid-template-columns:repeat(5,1fr)">'
                       + grid + "</div>", s)
    assert n == 1, (path, "grid")
    s = re.sub(r"\n?<!--ideas-->.*?<!--/ideas-->", "", s, flags=re.S)
    s = re.sub(r"\n?<!--ex-->.*?<!--/ex-->", "", s, flags=re.S)
    s = re.sub(r'<style id="hs-css">.*?</style>\n?', "", s)
    s = re.sub(r'<section class="seo(?: t2| tf)"', '<section class="seo"', s)  # tones are added again by site_chrome.py
    s = OLD.sub("", s)          # old JS-filled list, now static
    s = s.replace(JSLINE, "")
    if lang in IDEA_TEXT:
        h2, p = IDEA_TEXT[lang]
        lab = labels_of(s)
        pick, added, btn = PICK_TEXT[lang]
        sec = (f'\n<!--ideas--><section class="seo" id="ideas"><h2>{h2}</h2><p>{p}</p><p class="hs-pick">{pick}</p>'
               + "".join(f'<h3>{lab.get(k, k)}</h3><ul class="il">' + "".join(f'<li tabindex="0">{E(t)}</li>' + TIPS.get((lang, t), "") for t in v) + "</ul>"
                         for k, v in ideas.items())
               + f'<div class="hs-bar" id="hsBar" hidden><span><b>0</b> {added}</span><button type="button">{btn}</button></div>'
               + PICK_JS + "</section><!--/ideas-->")
        sec = examples(lang) + sec
        i = s.index('<section class="seo" id="faq">')
        s = s[:i].rstrip("\n") + sec + "\n" + s[i:]
        s = s.replace("</head>", CSS + "\n</head>", 1)
    open(path, "w", encoding="utf-8").write(s)
    print("static card", path, len(cells), "ideas:", sum(len(v) for v in ideas.values()) if lang in IDEA_TEXT else 0)


from examples_data import EXAMPLES
EX_TEXT = {
    "fr": ("Exemples de bingo 2027", "Trois cartes déjà remplies pour t'inspirer. Clique sur « Utiliser ce modèle » : les 24 objectifs vont dans ta carte, et tu peux ensuite les changer un par un.",
           "Utiliser ce modèle", "Exemple de bingo 2027 « {t} » : carte 5×5 avec 24 objectifs, dont {a}, {b} et {c}"),
    "en": ("2027 bingo card examples", "Three filled-in cards to get you started. Click “Use this card” to put its 24 goals on your card, then change any of them.",
           "Use this card", "2027 bingo card example “{t}”: a 5×5 card with 24 goals, including {a}, {b} and {c}"),
}
EX_CSS = ('<style id="ex-css">.exg{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:12px}.exg figure{margin:0;display:flex;flex-direction:column;gap:8px}'
          '.exg img{width:100%;height:auto;border-radius:12px;border:1px solid var(--line,#d6dde6);display:block}.exg figcaption{font-size:14px;color:#3a4350;flex:1}'
          '.exg button{align-self:flex-start;border:1.5px solid #1f3a5f;background:#fff;color:#1f3a5f;font:inherit;font-weight:800;font-size:14px;padding:7px 14px;border-radius:10px;cursor:pointer}'
          '.exg button:hover{background:#1f3a5f;color:#fff}@media(max-width:700px){.exg{grid-template-columns:1fr}.exg figure{display:grid;grid-template-columns:40% 1fr;grid-template-rows:1fr auto;column-gap:12px;align-items:center}.exg img{grid-row:1/3}.exg button{align-self:start}}</style>')
EX_JS = ('<script id="ex-js">document.querySelectorAll(".exg button").forEach(function(b){b.addEventListener("click",function(){var t=document.getElementById("goals");if(!t)return;'
         't.value=b.getAttribute("data-goals").split("|").join("\\n");t.dispatchEvent(new Event("input",{bubbles:true}));var m=document.getElementById("make");if(m)m.click();'
         'var g=document.getElementById("grid");(g||t).scrollIntoView({behavior:"smooth",block:"center"})})})</script>')


def nbsp(t):
    return re.sub(r"(\d) (?=\d{3}\b|€)", lambda m: m.group(1) + "\u00a0", t)


def examples(lang):
    if lang not in EXAMPLES:
        return ""
    h2, p, btn, alt = EX_TEXT[lang]
    figs = ""
    for slug, title, deep, acc, goals in EXAMPLES[lang]:
        a = E(alt.format(t=title, a=goals[0], b=goals[1], c=goals[2]))

        figs += (f'<figure><img src="/img/examples/bingo-2027-{lang}-{slug}.jpg" alt="{a}" width="1080" height="1350" loading="lazy" decoding="async">'
                 f'<figcaption><b>{E(title)}</b><br>{nbsp(E(", ".join(goals[:3])))}…</figcaption>'
                 f'<button type="button" data-goals="{E("|".join(goals))}">{btn}</button></figure>')
    return (f'\n<!--ex--><section class="seo" id="examples"><h2>{h2}</h2><p>{p}</p><div class="exg">{figs}</div>'
            + EX_CSS + EX_JS + "</section><!--/ex-->")


if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    for p, l in [("index.html", "en"), ("fr/index.html", "fr"), ("ja/index.html", "ja")]:
        run(os.path.join(root, p), l)
