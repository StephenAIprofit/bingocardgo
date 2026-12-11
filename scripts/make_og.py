"""Make the 1200x630 share images for the three home pages (img/og/home-*.png).
Run after home_static.py:  python3 scripts/make_og.py .
"""
import asyncio, json, re, os, sys
from playwright.async_api import async_playwright
R=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else ".")+"/"
def cells(p):
    s=open(R+p).read();return re.findall(r'<div class="cell(?: free done)?">(.*?)</div>',s)[:25]
T={"en":("2027 Goal Bingo","Turn your goals into a bingo card. Free, print or save as an image.","Make your card →",'Montserrat',"index.html"),
   "fr":("Bingo objectifs 2027","Transforme tes objectifs en carte bingo. Gratuit, à imprimer ou en image.","Crée ta carte →",'Montserrat',"fr/index.html"),
   "ja":("2027年 目標ビンゴ","目標をビンゴカードに。無料で印刷・画像保存できます。","カードを作る →","'Noto Sans CJK JP'","ja/index.html")}
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page(viewport={"width":1200,"height":630})
    for l,(h,sub,cta,font,src) in T.items():
      cs=cells(src);done={1,7,12,13,19}
      fs=lambda t:"" if l=="ja" else (" style=\"font-size:10.5px\"" if len(t)>34 else (" style=\"font-size:11.5px\"" if len(t)>24 else ""))
      grid="".join(f'<div class="c{" d" if i in done else ""}{" f" if i==12 else ""}"{fs(t)}>{t}</div>' for i,t in enumerate(cs))
      html=f'''<html lang="{l}"><body style="margin:0"><div style="width:1200px;height:630px;background:#1f3a5f;display:flex;align-items:center;font-family:{font},sans-serif;color:#fff;box-sizing:border-box;padding:0 64px;gap:56px">
<div style="flex:1"><div style="display:flex;align-items:center;gap:14px;font:700 30px {font},sans-serif;opacity:.95"><svg width="46" height="46" viewBox="0 0 64 64"><rect width="64" height="64" rx="16" fill="#fff"/><g fill="#1f3a5f"><rect x="12" y="12" width="11" height="11" rx="3"/><rect x="26.5" y="12" width="11" height="11" rx="3"/><rect x="41" y="12" width="11" height="11" rx="3"/><rect x="12" y="26.5" width="11" height="11" rx="3"/><rect x="41" y="26.5" width="11" height="11" rx="3"/><rect x="12" y="41" width="11" height="11" rx="3"/><rect x="26.5" y="41" width="11" height="11" rx="3"/><rect x="41" y="41" width="11" height="11" rx="3"/></g><circle cx="32" cy="32" r="7" fill="#f2b544"/></svg><span>bingocard<span style="color:#f2b544">go</span></span></div>
<div style="font-weight:800;font-size:{70 if l!='ja' else 62}px;line-height:1.1;margin:34px 0 20px;word-break:auto-phrase">{h}</div>
<div style="font-size:28px;line-height:1.45;color:#d6e0ee;max-width:520px">{sub}</div>
<div style="display:inline-block;margin-top:34px;background:#f2b544;color:#1f3a5f;font-weight:800;font-size:26px;padding:14px 26px;border-radius:12px">{cta}</div></div>
<div style="width:470px;background:#fff;border-radius:22px;padding:18px;box-sizing:border-box;box-shadow:0 20px 50px rgba(0,0,0,.3)">
<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:6px;margin-bottom:6px">{"".join(f'<div style="background:#1f3a5f;color:#fff;font:800 26px Montserrat;text-align:center;border-radius:7px;padding:4px 0">{x}</div>' for x in "BINGO")}</div>
<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:6px">{grid}</div></div></div>
<style>.c{{height:80px;border:2px solid #1f3a5f;border-radius:8px;background:#e8eef6;color:#1d232b;font:700 {13 if l!='ja' else 12.5}px {font},sans-serif;display:flex;align-items:center;justify-content:center;text-align:center;padding:4px;box-sizing:border-box;line-height:1.15;overflow:hidden;hyphens:auto;position:relative}}
.c.d{{background:#fbefcf;border-color:#c9a24b}}.c.d::after{{content:"✓";position:absolute;top:1px;right:5px;color:#c9a24b;font:800 15px Montserrat}}.c.f{{background:#1f3a5f;color:#fff;font-size:17px}}</style></body></html>'''
      await pg.set_content(html);await pg.wait_for_timeout(200)
      await pg.screenshot(path=R+f"img/og/home-{l}.png")
    await b.close()
asyncio.run(main())
