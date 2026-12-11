"""Write a filled example card and the idea list into the static HTML of the
home pages, so both show up in the page source. Run after build_fr / build_ja
and before site_chrome:

    python3 scripts/build_fr.py . && python3 scripts/build_ja.py . && \
    python3 scripts/home_static.py . && python3 scripts/site_chrome.py .
"""
import html, json, os, re, sys

E = html.escape
IDEA_TEXT = {
    "en": ("Bingo card ideas for 2027",
           "Use these as squares on your card, or as a starting point for your own. Each category below is also in the “Fill empty squares” menu above. Prefer to write by hand? Print a <a href=\"/blank-bingo-card-template/\">blank bingo card template</a>. Reading more in 2027? Try <a href=\"/reading-bingo-2027/\">reading bingo</a>."),
    "ja": ("2027年ビンゴカードの目標アイデア",
           "マスに入れる目標の例です。そのまま使っても、自分向けに書き換えてもかまいません。上の「空いたマスを埋める例」のメニューでも同じジャンルを選べます。"),
}
CSS = ('<style id="hs-css">ul.il{columns:3;column-gap:24px;margin:4px 0 0;padding-left:1.2em}ul.il li{break-inside:avoid;margin:0 0 3px}'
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
    s = re.sub(r'<style id="hs-css">.*?</style>\n?', "", s)
    if lang in IDEA_TEXT:
        h2, p = IDEA_TEXT[lang]
        lab = labels_of(s)
        sec = (f'\n<!--ideas--><section class="seo" id="ideas"><h2>{h2}</h2><p>{p}</p>'
               + "".join(f'<h3>{lab.get(k, k)}</h3><ul class="il">' + "".join(f"<li>{E(t)}</li>" for t in v) + "</ul>"
                         for k, v in ideas.items()) + "</section><!--/ideas-->")
        i = s.index('<section class="seo" id="faq">')
        s = s[:i].rstrip("\n") + sec + "\n" + s[i:]
        s = s.replace("</head>", CSS + "\n</head>", 1)
    open(path, "w", encoding="utf-8").write(s)
    print("static card", path, len(cells), "ideas:", sum(len(v) for v in ideas.values()) if lang in IDEA_TEXT else 0)


if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    for p, l in [("index.html", "en"), ("fr/index.html", "fr"), ("ja/index.html", "ja")]:
        run(os.path.join(root, p), l)
