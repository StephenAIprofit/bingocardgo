"""Apply the shared top navigation and the mobile menu to every page.

Run this last, after any other build script:

    python3 scripts/site_chrome.py .

It is safe to run again: it replaces the nav and the menu each time.
"""
import os, re, sys

NAV = {
    "en": [("/", "Goal bingo"), ("/new-years-eve-bingo/", "NYE bingo"), ("/savings-challenge/", "Savings"), ("/wheel-of-life/", "Wheel of life"), ("/habit-tracker/", "Habit tracker"), ("/vision-board-maker/", "Vision board")],
    "fr": [("/fr/", "Bingo objectifs"), ("/fr/defi-52-semaines/", "Défi épargne"), ("/fr/roue-de-la-vie/", "Roue de la vie"), ("/fr/vision-board/", "Vision board")],
    "ja": [("/ja/", "目標ビンゴ"), ("/ja/mandala-chart/", "マンダラチャート"), ("/ja/bonenkai-bingo/", "忘年会ビンゴ"), ("/ja/fuutou-chokin/", "封筒貯金"), ("/ja/vision-board/", "ビジョンボード")],
}
BP = {"en": 1000, "fr": 900, "ja": 1000}
FOOT = {
    "en": ("/about/", "About", "/privacy/", "Privacy", "Free goal-setting tools for 2027"),
    "fr": ("/fr/about/", "À propos", "/fr/privacy/", "Confidentialité", "Outils gratuits pour tes objectifs 2027"),
    "ja": ("/ja/about/", "このサイトについて", "/ja/privacy/", "プライバシーポリシー", "2027年の目標づくりに使える無料ツール"),
}
FOOT_CSS = ('footer.sf{border-top:1px solid #d6dde6;background:#fff;margin-top:36px;padding:26px 0 34px;text-align:center;color:#5b6672;font-size:13px;line-height:1.5}'
            '.sf .fw{max-width:1080px;margin:0 auto;padding:0 18px}'
            '.sf .fl{display:flex;flex-wrap:wrap;justify-content:center;gap:8px 22px;margin:0 0 16px}'
            '.sf a{text-decoration:none}.sf a:hover{text-decoration:underline}'
            '.sf .fl a{color:#1f3a5f;font-weight:700;font-size:14px}'
            '.sf .fm{display:flex;justify-content:center;align-items:center;gap:10px;margin:0 0 8px}'
            '.sf .fm a{color:#5b6672;font-weight:600}.sf .fm i{width:3px;height:3px;border-radius:50%;background:#9aa4ae}'
            '.sf .fc{margin:0;color:#8a94a0;font-size:12px}'
            '@media (max-width:600px){.sf .fl{display:grid;grid-template-columns:1fr 1fr;gap:12px 14px;max-width:340px;margin:0 auto 18px}}')
MENU_LABEL = {"en": "Menu", "fr": "Menu", "ja": "メニュー"}

CSS = ('<style id="mm-css">'
       'header{position:relative}'
       '.mbtn{display:none;align-items:center;justify-content:center;width:40px;height:40px;margin-left:10px;border:1.5px solid #d6dde6;border-radius:10px;background:#fff;color:#1f3a5f;cursor:pointer;padding:0}'
       '.mbtn svg{width:20px;height:20px}'
       '.top nav a.on{color:#1f3a5f}.top nav a{white-space:nowrap}'
       '@media (max-width:BPpx){'
       '.top nav{display:none!important}'
       '.mbtn{display:inline-flex}'
       'header.open .top nav{display:flex!important;flex-direction:column;position:absolute;left:0;right:0;top:100%;background:#fff;border-bottom:1px solid #d6dde6;box-shadow:0 8px 18px rgba(31,58,95,.12);padding:4px 18px 10px;z-index:60}'
       'header.open .top nav a{margin:0;padding:13px 2px;font-size:16px;border-top:1px solid #eef1f5}'
       'header.open .top nav a:first-child{border-top:0}'
       '}'
       '@media (max-width:BPpx){.langs{margin-left:8px;flex-shrink:0}.langs a{padding:3px 7px;white-space:nowrap}.logo{flex-shrink:1;min-width:0}}'
       '@media (max-width:420px){.logo{font-size:19px;gap:7px}.logo svg{width:28px;height:28px}.langs a{padding:3px 6px;font-size:12px}}'
       '</style>')
BTN = ('<button class="mbtn" type="button" aria-label="{label}" aria-expanded="false" '
       'onclick="var h=this.closest(\'header\'),o=h.classList.toggle(\'open\');this.setAttribute(\'aria-expanded\',o)">'
       '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>')
JS = ('<script id="mm-js">document.addEventListener("click",function(e){var h=document.querySelector("header.open");'
      'if(h&&!e.target.closest(".mbtn")&&!e.target.closest("header nav")){h.classList.remove("open");var b=h.querySelector(".mbtn");if(b)b.setAttribute("aria-expanded","false")}});</script>')


def page_path(root, f):
    rel = os.path.relpath(f, root).replace(os.sep, "/")
    d = rel[: -len("index.html")]
    return "/" + d


def lang_of(path):
    if path.startswith("/fr/"):
        return "fr"
    if path.startswith("/ja/"):
        return "ja"
    return "en"


def apply(html, path):
    lang = lang_of(path)
    nav = "".join(
        f'<a class="on" href="{h}">{t}</a>' if h == path else f'<a href="{h}">{t}</a>'
        for h, t in NAV[lang])
    html, n = re.subn(r"<nav>.*?</nav>", "<nav>" + nav + "</nav>", html, count=1, flags=re.S)
    if not n:
        return html, False
    html = re.sub(r'<style id="mm-css">.*?</style>\n?', "", html, flags=re.S)
    html = re.sub(r'<button class="mbtn".*?</button>', "", html, flags=re.S)
    html = re.sub(r'<script id="mm-js">.*?</script>\n?', "", html, flags=re.S)
    html = html.replace("</head>", CSS.replace("BP", str(BP[lang])) + "\n</head>", 1)
    btn = BTN.format(label=MENU_LABEL[lang])
    # the button goes at the right end of the header bar
    m = re.search(r'(<div class="langs">.*?</div>)', html, flags=re.S)
    if m and m.start() < html.find("</header>"):
        html = html[: m.end()] + btn + html[m.end():]
    else:
        html = html.replace("</nav>", "</nav>" + btn, 1)
    au, al, pu, pl, tag = FOOT[lang]
    links = "".join(f'<a href="{h}">{t}</a>' for h, t in NAV[lang])
    footer = (f'<footer class="sf"><div class="fw"><nav class="fl" aria-label="{ {"en":"Tools","fr":"Outils","ja":"ツール"}[lang] }">{links}</nav>'
              f'<div class="fm"><a href="{au}">{al}</a><i></i><a href="{pu}">{pl}</a></div>'
              f'<p class="fc">© bingocardgo.com · {tag}</p></div></footer>')
    html = re.sub(r"<footer[^>]*>.*?</footer>", footer, html, count=1, flags=re.S)
    html = html.replace('<style id="mm-css">', '<style id="mm-css">' + FOOT_CSS, 1)
    html = html.replace("</body>", JS + "\n</body>", 1)
    return html, True


def main(root):
    for dp, dn, fn in os.walk(root):
        dn[:] = [d for d in dn if not d.startswith(".") and d not in ("node_modules", "scripts")]
        for f in fn:
            if f != "index.html":
                continue
            p = os.path.join(dp, f)
            s = open(p, encoding="utf-8").read()
            out, ok = apply(s, page_path(root, p))
            if ok and out != s:
                open(p, "w", encoding="utf-8").write(out)
                print("chrome", p)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
