"""Render the example bingo cards (1080x1350 JPEG) into img/examples/. Needs Playwright + Chromium.

    python3 scripts/make_examples.py .
"""
import asyncio, html, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from examples_data import EXAMPLES
from playwright.async_api import async_playwright

root = sys.argv[1] if len(sys.argv) > 1 else "."
OUT = os.path.join(root, "img", "examples")
FREE = {"fr": "LIBRE", "en": "FREE"}
KICK = {"fr": "MES OBJECTIFS", "en": "MY GOALS FOR"}


def nb(t):
    """keep '1 000 €', '23 h', '30 jours' together"""
    t = re.sub(r"(\d) (?=\d{3}\b)", "\\1\u00a0", t)
    return re.sub(r"(\d) (?=(€|h\b|km|L\b|minutes|jours|semaines|mots|objets|pas|fois))", "\\1\u00a0", t)


def page(lang, title, deep, acc, goals):
    cells = goals[:12] + [None] + goals[12:]
    done = {2, 10, 11, 13, 14, 18}   # a full middle row (with the free space) and two more
    tds = "".join(f'<div class="c f"><span>★</span><b>{FREE[lang]}</b></div>' if g is None else f'<div class="c{" d" if i in done else ""}">{nb(html.escape(g))}</div>' for i, g in enumerate(cells))
    return f"""<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0}}body{{width:1080px;height:1350px;background:#f7f3ec;font-family:"Poppins","Nunito",system-ui,sans-serif;color:#1d232b}}
.w{{position:absolute;inset:48px;background:#fff;border-radius:36px;box-shadow:0 10px 40px rgba(31,40,60,.12);padding:56px 52px 44px;display:flex;flex-direction:column}}
.k{{text-align:center;letter-spacing:.32em;font-size:22px;font-weight:600;color:{acc}}}
h1{{text-align:center;font-family:"Crimson Text",Georgia,serif;font-size:92px;line-height:1;color:{deep};margin:6px 0 2px}}
h2{{text-align:center;font-family:"Crimson Text",Georgia,serif;font-style:italic;font-weight:400;font-size:40px;color:{deep};margin-bottom:30px}}
.g{{display:grid;grid-template-columns:repeat(5,1fr);grid-template-rows:repeat(5,1fr);gap:0;flex:1;border:3px solid {deep};border-radius:18px;overflow:hidden}}
.c{{border-right:2px solid {deep}33;border-bottom:2px solid {deep}33;display:flex;align-items:center;justify-content:center;text-align:center;padding:10px;font-size:22px;line-height:1.22;font-weight:500;hyphens:manual;overflow-wrap:break-word}}
.c:nth-child(5n){{border-right:0}}.c:nth-child(n+21){{border-bottom:0}}
.f{{background:{deep};color:#fff;flex-direction:column;font-size:26px;letter-spacing:.08em}}.f span{{color:{acc};font-size:44px;line-height:1}}
.c{{position:relative;z-index:0}}.d:after{{content:"";position:absolute;inset:5%;border:5px solid {acc};background:{acc}22;border-radius:50%;opacity:.9;transform:rotate(-8deg);z-index:-1}}
.ft{{text-align:center;margin-top:24px;font-size:22px;color:#7d756c;letter-spacing:.04em}}
</style></head><body><div class="w"><p class="k">{KICK[lang]}</p><h1>Bingo 2027</h1><h2>{html.escape(title)}</h2><div class="g">{tds}</div>
<p class="ft">bingocardgo.com</p></div></body></html>"""


async def main():
    os.makedirs(OUT, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        for lang, xs in EXAMPLES.items():
            for slug, title, deep, acc, goals in xs:
                await pg.set_content(page(lang, title, deep, acc, goals))
                await pg.wait_for_timeout(100)
                f = os.path.join(OUT, f"bingo-2027-{lang}-{slug}.jpg")
                await pg.screenshot(path=f, type="jpeg", quality=82)
                print(f, os.path.getsize(f) // 1024, "KB")
        await b.close()

asyncio.run(main())
