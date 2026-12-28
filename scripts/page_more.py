"""Add page-specific text sections and FAQ questions (from more_content.py). Idempotent.
Run after all page builders (and build_fr_nye.py), before bingo_play.py and site_chrome.py:

    python3 scripts/page_more.py .
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from more_content import SECTIONS, FAQ

root = sys.argv[1] if len(sys.argv) > 1 else "."
FAQ_H = ("FAQ", "Questions fréquentes", "よくある質問")


def faq_span(s):
    """(start, end) of the FAQ <section>, or None."""
    for m in re.finditer(r'<section class="seo[^"]*"[^>]*>', s):
        end = s.find("</section>", m.start())
        h2 = re.search(r"<h2[^>]*>(.*?)</h2>", s[m.start():end], re.S)
        if 'id="faq"' in m.group(0) or (h2 and any(k in re.sub(r"<[^>]+>", "", h2.group(1)) for k in FAQ_H)):
            return m.start(), end
    return None


for page in sorted(set(SECTIONS) | set(FAQ)):
    p = os.path.join(root, page, "index.html")
    s = open(p, encoding="utf-8").read()
    s = re.sub(r"<!--more-->.*?<!--/more-->\n?", "", s, flags=re.S)
    s = re.sub(r"<!--mfaq-->.*?<!--/mfaq-->", "", s, flags=re.S)
    span = faq_span(s)
    assert span, page
    if page in FAQ:
        qa = "".join(f"<h3>{q}</h3>\n<p>{a}</p>\n" for q, a in FAQ[page])
        s = s[:span[1]] + "<!--mfaq-->" + qa + "<!--/mfaq-->" + s[span[1]:]
    if page in SECTIONS:
        block = "".join(f'<section class="seo">\n{h}\n</section>\n' for h in SECTIONS[page])
        s = s[:span[0]] + "<!--more-->" + block + "<!--/more-->\n" + s[span[0]:]
    open(p, "w", encoding="utf-8").write(s)
    print("more", page)
