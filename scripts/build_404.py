"""Custom 404 page. Vercel serves /404.html with status 404 for any missing path.

    python3 scripts/build_404.py .
"""
import os, sys

root = sys.argv[1] if len(sys.argv) > 1 else "."

BLOCKS = [
    ("en", "Page not found", "The page you were looking for doesn't exist or has moved.", ("/", "Go to the home page"), [
        ("/", "2027 bingo card generator"), ("/vision-board-maker/", "Vision board maker"), ("/habit-tracker/", "Habit tracker"),
        ("/savings-challenge/", "Savings challenge"), ("/wheel-of-life/", "Wheel of life"), ("/2027-calendar-printable/", "2027 calendar")]),
    ("fr", "Page introuvable", "La page que tu cherches n'existe pas ou a été déplacée.", ("/fr/", "Aller à l'accueil"), [
        ("/fr/", "Carte bingo 2027"), ("/fr/vision-board/", "Vision board 2027"), ("/fr/roue-de-la-vie/", "Roue de la vie"),
        ("/fr/defi-52-semaines/", "Défi 52 semaines"), ("/fr/bingo-nouvel-an/", "Bingo du Nouvel An")]),
    ("ja", "ページが見つかりません", "お探しのページは存在しないか、移動しました。", ("/ja/", "トップページへ"), [
        ("/ja/", "目標ビンゴ 2027"), ("/ja/mandala-chart/", "マンダラチャート"), ("/ja/vision-board/", "ビジョンボード"),
        ("/ja/2027-calendar/", "2027年カレンダー"), ("/ja/fuutou-chokin/", "封筒貯金")]),
]

sections = ""
for lang, h, p, (hu, hl), tools in BLOCKS:
    links = "".join(f'<a href="{u}">{t}</a>' for u, t in tools)
    sections += (f'<section class="b" lang="{lang}" data-l="{lang}"><h2>{h}</h2><p>{p}</p>'
                 f'<p><a class="btn" href="{hu}">{hl}</a></p><nav class="tools">{links}</nav></section>')

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Page not found · bingocardgo</title>
<meta name="robots" content="noindex">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<style>
*{{box-sizing:border-box}}body{{margin:0;font-family:system-ui,-apple-system,"Segoe UI",sans-serif;background:#f5f7fa;color:#1d232b;line-height:1.55}}
.w{{max-width:760px;margin:0 auto;padding:28px 18px 48px}}
.logo{{display:inline-flex;align-items:center;gap:9px;text-decoration:none;color:#1f3a5f;font-weight:800;font-size:22px}}.logo b{{color:#e2a33b}}
.n{{font-size:72px;font-weight:800;color:#1f3a5f;margin:28px 0 0;line-height:1}}
.b{{background:#fff;border:1px solid #d6dde6;border-radius:16px;padding:20px 22px;margin:18px 0}}
.b h2{{margin:0 0 4px;font-size:22px;color:#1f3a5f}}.b p{{margin:6px 0}}
.btn{{display:inline-block;background:#1f3a5f;color:#fff;text-decoration:none;font-weight:700;padding:10px 18px;border-radius:10px;margin-top:6px}}
.tools{{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}}.tools a{{border:1.5px solid #d6dde6;border-radius:999px;padding:6px 12px;color:#1f3a5f;text-decoration:none;font-size:14px;font-weight:600}}
.tools a:hover{{border-color:#1f3a5f}}
</style>
</head>
<body>
<div class="w">
<a class="logo" href="/"><img src="/favicon.svg" width="32" height="32" alt=""><span>bingocard<b>go</b></span></a>
<p class="n">404</p>
<div id="bl">{sections}</div>
</div>
<script>(function(){{var l=/^\\/(fr|ja)(\\/|$)/.exec(location.pathname),b=document.getElementById("bl");if(!l)return;var s=b.querySelector('[data-l="'+l[1]+'"]');b.insertBefore(s,b.firstChild);document.documentElement.lang=l[1];}})();</script>
</body>
</html>
"""
open(os.path.join(root, "404.html"), "w", encoding="utf-8").write(html)
print("ok 404.html")
