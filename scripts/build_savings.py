"""Build the savings challenge pages (EN + FR) from one template.

    python3 scripts/build_savings.py .
    python3 scripts/site_chrome.py .
"""
import json, os, sys

root = sys.argv[1] if len(sys.argv) > 1 else "."
SITE = "https://www.bingocardgo.com"
PATHS = {"en": "/savings-challenge/", "fr": "/fr/defi-52-semaines/"}
JA_PATH = "/ja/fuutou-chokin/"

LOGO = ('<svg viewBox="0 0 64 64" xmlns="http://www.w3.org/2000/svg"><rect width="64" height="64" rx="16" fill="#1f3a5f"/>'
        '<g fill="#ffffff" fill-opacity=".9"><rect x="12" y="12" width="11" height="11" rx="3"/><rect x="26.5" y="12" width="11" height="11" rx="3"/>'
        '<rect x="41" y="12" width="11" height="11" rx="3"/><rect x="12" y="26.5" width="11" height="11" rx="3"/><rect x="41" y="26.5" width="11" height="11" rx="3"/>'
        '<rect x="12" y="41" width="11" height="11" rx="3"/><rect x="26.5" y="41" width="11" height="11" rx="3"/><rect x="41" y="41" width="11" height="11" rx="3"/></g>'
        '<circle cx="32" cy="32" r="7" fill="#f2b544"/></svg>')

L = {
"en": {
 "html_lang": "en", "home": "/", "locale": "en-US", "cur": "USD",
 "title": "52 Week Savings Challenge – Free Printable Tracker (+ 100 Envelope Challenge)",
 "desc": "Free 52 week savings challenge tracker for 2027. Tick off each week as you save, print it on one page or save it as a phone wallpaper. Also does the 100 envelope challenge and your own savings goal.",
 "og": "52 Week Savings Challenge – Free Printable Tracker",
 "h1": "52 Week Savings Challenge Tracker (Free &amp; Printable)",
 "lead": "Pick a challenge, tick a box each time you save, and watch the total grow. Do the classic 52 week challenge, the 100 envelope challenge, or split your own goal into boxes. Print it on one page or save it as a phone wallpaper. Free, no sign-up.",
 "p1": "1. Your challenge", "p2": "2. Print or save",
 "l_mode": "Challenge", "m52": "52 week challenge", "m100": "100 envelope challenge", "mgoal": "My own goal",
 "l_order": "Order", "o_up": "Small to big (week 1 = 1)", "o_down": "Big to small (week 1 = 52)",
 "l_step": "Amount per step", "h_step": "1 means week 1 = 1, week 2 = 2 … Use 2 to double, 5 or 10 for a bigger goal.",
 "l_start": "Start date", "l_goal": "Goal amount", "l_boxes": "Number of boxes", "shuffle": "Shuffle amounts",
 "l_cur": "Currency", "l_title": "Title", "l_color": "Colors",
 "colors": ["Navy", "Sage", "Blush", "Mono"],
 "print": "Print (1 page)", "png_phone": "Phone wallpaper (PNG)", "png_print": "Printable image (PNG)",
 "h_print": "In the print window choose A4 or Letter and keep the scale at 100%.",
 "total": "Total", "saved": "Saved", "left": "To go", "reset": "Clear ticks",
 "tap": "Tap a box each time you put the money aside.",
 "wk": "Wk", "env": "", "titles": {"52": "52 Week Savings Challenge", "100": "100 Envelope Challenge", "goal": "My Savings Goal"},
 "confirm": "This clears the boxes you have ticked. Continue?",
 "too_small": "The goal is too small for that many boxes.",
 "goal_sub": "{n} boxes",
 "body": """
<section class="seo" id="how">
<h2>How the 52 week savings challenge works</h2>
<p>Each week you put aside the amount that matches the week number: 1 in week 1, 2 in week 2, all the way to 52 in week 52. The steps are small at the start, and by the end of the year you have saved 1,378 without ever feeling a big jump.</p>
<p>Want to save more? Set the amount per step to 2 (total 2,756), 5 (total 6,890) or 10 (total 13,780). If December is a tight month for you, choose "Big to small": you start with 52 and the last weeks of the year are the easiest.</p>
<h3>2027 totals at a glance</h3>
<table class="tb"><tr><th>Challenge</th><th>Per step</th><th>Total after a year</th></tr>
<tr><td>52 week</td><td>1</td><td>1,378</td></tr><tr><td>52 week</td><td>2</td><td>2,756</td></tr><tr><td>52 week</td><td>5</td><td>6,890</td></tr><tr><td>52 week</td><td>10</td><td>13,780</td></tr>
<tr><td>100 envelope</td><td>1</td><td>5,050</td></tr><tr><td>100 envelope</td><td>2</td><td>10,100</td></tr></table>
<p>Start on Monday, January 4, 2027 and week 52 begins on December 27, 2027. You can start on any date: the tracker shows the date of every week.</p>
</section>
<section class="seo" id="envelopes">
<h2>The 100 envelope challenge</h2>
<p>Number 100 envelopes from 1 to 100 and shuffle them. Whenever you can, pick one at random and put that amount inside. Fill all 100 and you have 5,050. Many people do one or two envelopes a day; others do a few a week. Tick the same number here so you always know what is left.</p>
<h3>Your own goal</h3>
<p>Saving for something specific, like a trip or a new laptop? Choose "My own goal", enter the amount and the number of boxes. The tracker splits it into round amounts that add up to your goal exactly.</p>
<h3>Tips that help</h3>
<p>Move the money to a separate savings account on the same day each week, so it does not get spent by accident. If you miss a week, do two the next week or pick a smaller box. And put the tracker where you see it: on the fridge, or as your phone wallpaper.</p>
</section>
<section class="seo" id="faq">
<h2>FAQ</h2>
<h3>How much will I save with the 52 week challenge?</h3>
<p>1,378 with the classic version (1 + 2 + … + 52). Double the steps and you save 2,756.</p>
<h3>Can I start in the middle of the year?</h3>
<p>Yes. Pick any start date. The challenge simply runs for 52 weeks from that day.</p>
<h3>Are my ticks saved?</h3>
<p>Yes, in this browser on this device. Nothing is sent to us. Download the PNG if you want a copy elsewhere.</p>
<h3>Is it free?</h3>
<p>Yes, no sign-up. Print as many trackers as you like.</p>
<p>Setting other goals for 2027? Make a <a href="/">2027 goal bingo card</a> or a <a href="/vision-board-maker/">vision board</a>.</p>
</section>""",
 "faq": [("How much will I save with the 52 week challenge?", "1,378 with the classic version (1 + 2 + … + 52). Double the steps and you save 2,756."),
         ("What is the 100 envelope challenge?", "You fill 100 envelopes numbered 1 to 100, in random order. When all are full you have saved 5,050."),
         ("Can I start in the middle of the year?", "Yes. Pick any start date. The challenge runs for 52 weeks from that day."),
         ("Is it free?", "Yes, no sign-up. Print as many trackers as you like.")],
 "app_name": "52 Week Savings Challenge Tracker",
 "foot": ("2027 Bingo Card Generator", "About", "/about/", "Privacy", "/privacy/"),
},
"fr": {
 "html_lang": "fr", "home": "/fr/", "locale": "fr-FR", "cur": "EUR",
 "title": "Défi 52 semaines 2027 : tableau d'épargne gratuit à imprimer (+ 100 enveloppes)",
 "desc": "Tableau gratuit pour le défi 52 semaines 2027. Coche chaque semaine, imprime-le sur une page ou garde-le en fond d'écran. Fonctionne aussi pour le défi 100 enveloppes et ton propre objectif d'épargne.",
 "og": "Défi 52 semaines : tableau d'épargne gratuit",
 "h1": "Défi 52 semaines : ton tableau d'épargne gratuit à imprimer",
 "lead": "Choisis ton défi, coche une case à chaque fois que tu mets de l'argent de côté et regarde le total grimper. Défi 52 semaines classique, défi 100 enveloppes ou ton propre objectif découpé en cases. À imprimer sur une page ou à garder en fond d'écran. Gratuit, sans inscription.",
 "p1": "1. Ton défi", "p2": "2. Imprimer ou enregistrer",
 "l_mode": "Défi", "m52": "Défi 52 semaines", "m100": "Défi 100 enveloppes", "mgoal": "Mon propre objectif",
 "l_order": "Ordre", "o_up": "Croissant (semaine 1 = 1)", "o_down": "Décroissant (semaine 1 = 52)",
 "l_step": "Montant par palier", "h_step": "1 : semaine 1 = 1 €, semaine 2 = 2 € … Mets 2 pour doubler, 5 ou 10 pour un plus gros objectif.",
 "l_start": "Date de début", "l_goal": "Montant de l'objectif", "l_boxes": "Nombre de cases", "shuffle": "Mélanger les montants",
 "l_cur": "Devise", "l_title": "Titre", "l_color": "Couleurs",
 "colors": ["Marine", "Sauge", "Rose poudré", "Noir et blanc"],
 "print": "Imprimer (1 page)", "png_phone": "Fond d'écran (PNG)", "png_print": "Image à imprimer (PNG)",
 "h_print": "Dans la fenêtre d'impression, choisis A4 et garde l'échelle à 100 %.",
 "total": "Total", "saved": "Épargné", "left": "Reste", "reset": "Effacer les coches",
 "tap": "Touche une case à chaque fois que tu mets l'argent de côté.",
 "wk": "S", "env": "", "titles": {"52": "Défi 52 semaines", "100": "Défi 100 enveloppes", "goal": "Mon objectif d'épargne"},
 "confirm": "Les cases cochées vont être effacées. Continuer ?",
 "too_small": "L'objectif est trop petit pour autant de cases.",
 "goal_sub": "{n} cases",
 "body": """
<section class="seo" id="how">
<h2>Comment marche le défi 52 semaines ?</h2>
<p>Chaque semaine, tu mets de côté le montant qui correspond au numéro de la semaine : 1 € la semaine 1, 2 € la semaine 2, jusqu'à 52 € la semaine 52. Les premiers paliers sont minuscules, et à la fin de l'année tu as épargné 1 378 € sans jamais sentir de gros effort.</p>
<p>Tu veux aller plus loin ? Mets le montant par palier à 2 (2 756 €), 5 (6 890 €) ou 10 (13 780 €). Si décembre est un mois serré pour toi avec les fêtes, choisis l'ordre décroissant : tu commences par 52 € et les dernières semaines de l'année sont les plus légères.</p>
<h3>Les totaux 2027 en un coup d'œil</h3>
<table class="tb"><tr><th>Défi</th><th>Par palier</th><th>Total sur un an</th></tr>
<tr><td>52 semaines</td><td>1 €</td><td>1 378 €</td></tr><tr><td>52 semaines</td><td>2 €</td><td>2 756 €</td></tr><tr><td>52 semaines</td><td>5 €</td><td>6 890 €</td></tr><tr><td>52 semaines</td><td>10 €</td><td>13 780 €</td></tr>
<tr><td>100 enveloppes</td><td>1 €</td><td>5 050 €</td></tr><tr><td>100 enveloppes</td><td>2 €</td><td>10 100 €</td></tr></table>
<p>En commençant le lundi 4 janvier 2027, la semaine 52 débute le 27 décembre 2027. Tu peux commencer à n'importe quelle date : le tableau affiche la date de chaque semaine.</p>
</section>
<section class="seo" id="envelopes">
<h2>Le défi 100 enveloppes</h2>
<p>Numérote 100 enveloppes de 1 à 100 et mélange-les. Dès que tu peux, tires-en une au hasard et mets-y le montant indiqué. Une fois les 100 remplies, tu as 5 050 €. Certains en font une ou deux par jour, d'autres quelques-unes par semaine. Coche le même numéro ici pour savoir ce qu'il te reste.</p>
<h3>Ton propre objectif</h3>
<p>Tu épargnes pour quelque chose de précis, un voyage ou un nouvel ordinateur ? Choisis « Mon propre objectif », entre le montant et le nombre de cases. Le tableau le découpe en montants ronds dont la somme tombe pile sur ton objectif.</p>
<h3>Quelques astuces</h3>
<p>Fais un virement vers un livret d'épargne le même jour chaque semaine, pour ne pas dépenser l'argent par erreur. Si tu rates une semaine, fais-en deux la suivante ou choisis une case plus petite. Et garde le tableau sous les yeux : sur le frigo ou en fond d'écran.</p>
</section>
<section class="seo" id="faq">
<h2>Questions fréquentes</h2>
<h3>Combien vais-je épargner avec le défi 52 semaines ?</h3>
<p>1 378 € avec la version classique (1 + 2 + … + 52). En doublant les paliers, 2 756 €.</p>
<h3>Je peux commencer en cours d'année ?</h3>
<p>Oui. Choisis n'importe quelle date de début : le défi dure 52 semaines à partir de ce jour.</p>
<h3>Mes coches sont-elles enregistrées ?</h3>
<p>Oui, dans ce navigateur sur cet appareil. Rien ne nous est envoyé. Télécharge le PNG si tu veux une copie ailleurs.</p>
<h3>C'est gratuit ?</h3>
<p>Oui, sans inscription. Imprime autant de tableaux que tu veux.</p>
<p>D'autres objectifs pour 2027 ? Crée ta <a href="/fr/">carte de bingo 2027</a> ou ton <a href="/fr/vision-board/">vision board</a>.</p>
</section>""",
 "faq": [("Combien vais-je épargner avec le défi 52 semaines ?", "1 378 € avec la version classique (1 + 2 + … + 52). En doublant les paliers, 2 756 €."),
         ("C'est quoi le défi 100 enveloppes ?", "Tu remplis 100 enveloppes numérotées de 1 à 100, dans un ordre au hasard. Une fois toutes remplies, tu as épargné 5 050 €."),
         ("Je peux commencer en cours d'année ?", "Oui. Choisis n'importe quelle date de début : le défi dure 52 semaines à partir de ce jour."),
         ("C'est gratuit ?", "Oui, sans inscription. Imprime autant de tableaux que tu veux.")],
 "app_name": "Tableau du défi 52 semaines",
 "foot": ("Carte de bingo 2027", "À propos", "/fr/about/", "Confidentialité", "/fr/privacy/"),
},
}

BUY = {"en": '<div class="buy" id="buy" hidden><b>Want every chart ready to print?</b><span>Printable pack: 52 week challenge in 5 versions, 100 envelope charts and labels, $1k / $5k / $10k goal charts, sinking funds and a 2027 log. 19 pages, US Letter + A4.</span><a class="btn primary" id="buyLink" href="#" target="_blank" rel="noopener">Get the pack · $3.90</a></div><script>(function(){var U="";if(U){document.getElementById("buyLink").href=U;document.getElementById("buy").hidden=false}})();</script>'}

CURRENCIES = [("USD", "$ USD"), ("EUR", "€ EUR"), ("GBP", "£ GBP"), ("CAD", "C$ CAD"), ("AUD", "A$ AUD"), ("CHF", "CHF"), ("JPY", "¥ JPY")]

TPL = r'''<!DOCTYPE html>
<html lang="{html_lang}">
<head>
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-K22ZLTQ5"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
</script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="en" href="{site}{p_en}">
<link rel="alternate" hreflang="fr" href="{site}{p_fr}">
<link rel="alternate" hreflang="x-default" href="{site}{p_en}">
<meta property="og:title" content="{og}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta name="theme-color" content="#1f3a5f">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&family=Nunito:wght@400;600;700;800&display=swap" rel="stylesheet">
<script type="application/ld+json">{ld}</script>
<style>
:root{{--c1:#1f3a5f;--c2:#e8eef6;--acc:#c9a24b;--ink:#1d232b;--muted:#5b6672;--line:#d6dde6}}
*{{box-sizing:border-box}}
body{{margin:0;font-family:"Nunito",system-ui,sans-serif;color:var(--ink);background:#f7f8fa;line-height:1.55}}
header{{background:#fff;border-bottom:1px solid var(--line)}}
.wrap{{max-width:1080px;margin:0 auto;padding:0 18px}}
.top{{display:flex;align-items:center;justify-content:space-between;height:56px}}
.logo{{display:flex;align-items:center;gap:9px;text-decoration:none;font-family:"Fredoka",sans-serif;font-weight:600;font-size:22px;color:#1f3a5f}}.logo svg{{width:32px;height:32px}}.logo b{{color:#e2a33b;font-weight:600}}
.topr{{display:flex;align-items:center}}
.top nav a{{color:var(--muted);text-decoration:none;margin-left:16px;font-size:14px;font-weight:700}}.top nav a.on{{color:#1f3a5f}}
.langs{{display:flex;gap:2px;margin-left:16px;border:1.5px solid #d6dde6;border-radius:999px;padding:3px}}
.langs a{{font-family:"Fredoka",sans-serif;font-weight:600;font-size:13px;text-decoration:none;color:#5b6672;border-radius:999px;padding:3px 9px}}
.langs a.on{{background:#1f3a5f;color:#fff}}
h1,h2,h3,.btn{{font-family:"Fredoka",sans-serif}}
h1{{font-size:34px;font-weight:600;margin:26px 0 6px;line-height:1.2;color:#1f3a5f}}
.lead{{color:var(--muted);margin:0 0 20px;max-width:780px}}
.app{{display:grid;grid-template-columns:300px 1fr;gap:22px;align-items:start}}
.panel{{background:#fff;border:1px solid var(--line);border-radius:12px;padding:16px}}
.panel h2{{font-size:15px;margin:0 0 6px}}
label{{display:block;font-size:13px;color:var(--muted);margin:12px 0 4px}}
input,select{{width:100%;padding:8px 10px;border:1px solid var(--line);border-radius:8px;font:inherit;font-size:14px;background:#fff}}
.row{{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}}
.btn{{border:1px solid var(--line);background:#fff;border-radius:8px;padding:9px 13px;font-size:14px;font-weight:600;cursor:pointer;color:var(--ink)}}
.btn:hover{{border-color:#1f3a5f}}.btn.primary{{background:#1f3a5f;color:#fff;border-color:#1f3a5f}}
.btn.link{{border:0;background:none;color:var(--muted);text-decoration:underline;padding:4px 0;font-family:inherit;font-size:13px}}
.hint{{font-size:12px;color:var(--muted);margin-top:6px}}.err{{color:#b3382c}}
.stage{{background:#fff;border:1px solid var(--line);border-radius:12px;padding:18px}}
.sheet{{--cols:8}}
.sheet .ttl{{font-family:"Fredoka",sans-serif;font-weight:600;font-size:26px;text-align:center;color:var(--c1);margin:0;line-height:1.2}}
.sheet .sub{{text-align:center;color:var(--muted);font-size:13px;margin:4px 0 10px}}
.prog{{display:flex;justify-content:space-between;gap:10px;font-size:14px;font-weight:700;margin:6px 0}}
.prog b{{color:var(--c1);font-size:18px;font-family:"Fredoka",sans-serif}}
.bar{{height:12px;border-radius:99px;background:var(--c2);overflow:hidden;margin-bottom:12px}}.bar i{{display:block;height:100%;background:var(--acc);border-radius:99px;transition:width .25s}}
.grid{{display:grid;grid-template-columns:repeat(var(--cols),minmax(0,1fr));gap:6px}}
.cell{{position:relative;border:1.5px solid var(--c1);border-radius:9px;background:#fff;min-height:58px;display:flex;flex-direction:column;align-items:center;justify-content:center;cursor:pointer;user-select:none;padding:4px 2px;text-align:center;transition:background .15s}}
.cell .a{{font-family:"Fredoka",sans-serif;font-weight:600;font-size:16px;color:var(--ink);line-height:1.1}}
.cell .d{{font-size:10.5px;color:var(--muted);line-height:1.2;margin-top:2px}}
.cell.on{{background:var(--c1);border-color:var(--c1)}}
.cell.on .a{{color:#fff;text-decoration:line-through;text-decoration-color:var(--acc);text-decoration-thickness:2px}}.cell.on .d{{color:rgba(255,255,255,.7)}}
.cell.on::after{{content:"";position:absolute;top:4px;right:5px;width:9px;height:9px;border-radius:50%;background:var(--acc)}}
.tapnote{{font-size:12px;color:var(--muted);text-align:center;margin:10px 0 0}}
.foot2{{display:flex;justify-content:space-between;align-items:center;margin-top:6px}}
section.seo{{background:#fff;border:1px solid var(--line);border-radius:12px;padding:20px 22px;margin:24px 0}}
section.seo h2{{font-size:21px;margin:0 0 8px;color:#1f3a5f}}section.seo h3{{font-size:16px;margin:16px 0 4px}}
table.tb{{border-collapse:collapse;margin:8px 0}}table.tb td,table.tb th{{border:1px solid var(--line);padding:6px 12px;font-size:14px;text-align:left}}table.tb th{{background:#e8eef6}}
footer{{color:var(--muted);font-size:13px;text-align:center;padding:24px 0 40px}}footer a{{color:var(--muted)}}
.buy{{margin-top:14px;border:1.5px solid #e3d3a8;background:#fdf8ec;border-radius:10px;padding:12px}}.buy b{{display:block;font-family:"Fredoka",sans-serif;font-weight:600;font-size:15px;color:#1f3a5f}}.buy span{{display:block;font-size:12.5px;color:#5b6672;margin:2px 0 9px}}.buy a{{display:inline-block;text-decoration:none}}
#printArea{{display:none}}
@media (max-width:820px){{.app{{grid-template-columns:1fr}}.stage{{order:-1;padding:12px}}h1{{font-size:25px}}.cell{{min-height:54px}}.cell .a{{font-size:15px}}.sheet .ttl{{font-size:21px}}}}
@media print{{
  @page{{margin:10mm}}
  body>*{{display:none!important}}
  #printArea{{display:block!important}}
  #printArea .sheet{{width:180mm;margin:0 auto}}
  #printArea .cell{{cursor:default;min-height:0;height:var(--ph);border-width:1.2px;border-radius:6px}}
  #printArea .grid{{gap:2.2mm}}
  #printArea .cell .a{{font-size:var(--pf)}}#printArea .cell .d{{font-size:7pt}}
  #printArea .ttl{{font-size:22pt}}
  #printArea *{{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
}}
</style>
</head>
<body>
<header><div class="wrap top"><a class="logo" href="{home}" aria-label="bingocardgo">{logo}<span>bingocard<b>go</b></span></a><div class="topr"><nav></nav><div class="langs">{langs}</div></div></div></header>

<main class="wrap">
<h1>{h1}</h1>
<p class="lead">{lead}</p>
<div class="app">
<div class="panel">
  <h2>{p1}</h2>
  <label for="mode">{l_mode}</label>
  <select id="mode"><option value="52">{m52}</option><option value="100">{m100}</option><option value="goal">{mgoal}</option></select>
  <div id="g52">
    <label for="order">{l_order}</label>
    <select id="order"><option value="up">{o_up}</option><option value="down">{o_down}</option></select>
    <label for="start">{l_start}</label>
    <input type="date" id="start" value="2027-01-04">
  </div>
  <div id="gstep">
    <label for="step">{l_step}</label>
    <input type="number" id="step" min="0.5" max="1000" step="0.5" value="1">
    <div class="hint">{h_step}</div>
  </div>
  <div id="ggoal" hidden>
    <label for="goal">{l_goal}</label>
    <input type="number" id="goal" min="10" step="10" value="1000">
    <label for="boxes">{l_boxes}</label>
    <select id="boxes"><option>25</option><option selected>50</option><option>52</option><option>100</option></select>
    <div class="row"><button class="btn" id="shuffle">{shuffle}</button></div>
    <div class="hint err" id="gerr"></div>
  </div>
  <label for="cur">{l_cur}</label>
  <select id="cur">{cur_opts}</select>
  <label for="title">{l_title}</label>
  <input type="text" id="title" maxlength="40">
  <label for="color">{l_color}</label>
  <select id="color">{color_opts}</select>
  <h2 style="margin-top:20px">{p2}</h2>
  <div class="row"><button class="btn primary" id="print">{print}</button><button class="btn" id="pngPhone">{png_phone}</button><button class="btn" id="pngPrint">{png_print}</button></div>
  <div class="hint">{h_print}</div>
  {buy}
</div>
<div class="stage">
  <div class="sheet" id="sheet"></div>
  <p class="tapnote">{tap}</p>
</div>
</div>
{body}
</main>
<footer>© bingocardgo.com · <a href="{home}">{f0}</a> · <a href="{f2}">{f1}</a> · <a href="{f4}">{f3}</a></footer>
<div id="printArea"></div>
<script>
const T={tjson};
const PAL=[["#1f3a5f","#e8eef6","#c9a24b"],["#3f6b55","#e6efe9","#d39b54"],["#b25a6f","#f8e8ec","#d9a441"],["#222222","#eeeeee","#888888"]];
const $=id=>document.getElementById(id);
const KEY="savings-"+T.lang;
let S={{mode:"52",order:"up",start:"2027-01-04",step:1,goal:1000,boxes:50,cur:T.cur,title:"",color:0,amounts:null,done:[]}};
function save(){{try{{localStorage.setItem(KEY,JSON.stringify(S))}}catch(e){{}}}}
function load(){{try{{const s=JSON.parse(localStorage.getItem(KEY));if(s&&s.mode)Object.assign(S,s)}}catch(e){{}}}}
function rnd(n){{return Math.floor(Math.random()*n)}}
function shuffle(a){{for(let i=a.length-1;i>0;i--){{const j=rnd(i+1);[a[i],a[j]]=[a[j],a[i]]}}return a}}
function splitGoal(total,k){{
  total=Math.round(total);let unit=total>=k*20&&total%5===0?5:1;const U=total/unit;if(U<k)return null;
  const w=[];for(let i=0;i<k;i++)w.push(.4+1.2*i/Math.max(1,k-1));const sw=w.reduce((a,b)=>a+b,0);
  const a=w.map(x=>Math.max(1,Math.round(U*x/sw)));let diff=U-a.reduce((x,y)=>x+y,0),g=0;
  while(diff!==0&&g<1e6){{g++;const i=rnd(k);if(diff>0){{a[i]++;diff--}}else if(a[i]>1){{a[i]--;diff++}}}}
  return shuffle(a.map(x=>x*unit));
}}
function amounts(){{
  const st=+S.step||1;
  if(S.mode==="52"){{const r=[];for(let i=1;i<=52;i++)r.push((S.order==="down"?53-i:i)*st);return r}}
  if(S.mode==="100"){{const r=[];for(let i=1;i<=100;i++)r.push(i*st);return r}}
  if(!S.amounts||S.amounts.length!==+S.boxes||S.amounts.reduce((a,b)=>a+b,0)!==Math.round(+S.goal))S.amounts=splitGoal(+S.goal,+S.boxes);
  return S.amounts||[];
}}
function money(v,short){{const int=Math.abs(v-Math.round(v))<1e-9;try{{return new Intl.NumberFormat(T.locale,{{style:"currency",currency:S.cur,minimumFractionDigits:int?0:2,maximumFractionDigits:int?0:2}}).format(v)}}catch(e){{return v}}}}
function dates(){{const d0=new Date(S.start+"T00:00:00");if(isNaN(d0))return [];const r=[];for(let i=0;i<52;i++){{const d=new Date(d0);d.setDate(d.getDate()+7*i);r.push(d.toLocaleDateString(T.locale,{{month:"short",day:"numeric"}}))}}return r}}
function title(){{return S.title||T.titles[S.mode]}}
function cols(n,narrow){{if(narrow)return n<=25?5:(n<=52?4:5);return n<=25?5:(n<=52?8:10)}}
function sub(a){{const tot=a.reduce((x,y)=>x+y,0);if(S.mode==="52"){{const d=dates();return T.total+" "+money(tot)+(d.length?" · "+d[0]+" – "+d[51]:"")}}if(S.mode==="goal")return T.total+" "+money(tot)+" · "+T.goal_sub.replace("{{n}}",a.length);return T.total+" "+money(tot)}}
function sheetHTML(a,forPrint){{
  const d=S.mode==="52"?dates():[],done=new Set(S.done);
  const tot=a.reduce((x,y)=>x+y,0),sv=a.reduce((x,y,i)=>x+(done.has(i)?y:0),0),pct=tot?Math.round(sv/tot*100):0;
  const cells=a.map((v,i)=>`<div class="cell${{done.has(i)?" on":""}}" data-i="${{i}}" role="button" aria-pressed="${{done.has(i)}}"><span class="a">${{money(v)}}</span>${{S.mode==="52"?`<span class="d">${{T.wk}}${{i+1}}${{d[i]?" · "+d[i]:""}}</span>`:""}}</div>`).join("");
  const prog=forPrint?"":`<div class="prog"><span>${{T.saved}} <b>${{money(sv)}}</b> (${{pct}}%)</span><span>${{T.left}} <b>${{money(tot-sv)}}</b></span></div><div class="bar"><i style="width:${{pct}}%"></i></div>`;
  return `<p class="ttl">${{esc(title())}}</p><p class="sub">${{sub(a)}}</p>${{prog}}<div class="grid">${{cells}}</div>${{forPrint?'<p class="sub" style="margin-top:8px">bingocardgo.com</p>':`<div class="foot2"><span></span><button class="btn link" id="clear">${{T.reset}}</button></div>`}}`;
}}
function esc(s){{return String(s).replace(/[<>&"]/g,x=>({{"<":"&lt;",">":"&gt;","&":"&amp;",'"':"&quot;"}}[x]))}}
function applyPal(el){{const p=PAL[+S.color]||PAL[0];el.style.setProperty("--c1",p[0]);el.style.setProperty("--c2",p[1]);el.style.setProperty("--acc",p[2])}}
function render(){{
  const a=amounts();$("gerr").textContent=S.mode==="goal"&&!a.length?T.too_small:"";
  const sh=$("sheet");applyPal(sh);sh.style.setProperty("--cols",cols(a.length,innerWidth<=820));sh.innerHTML=sheetHTML(a,false);
  const c=$("clear");if(c)c.onclick=()=>{{if(S.done.length&&confirm(T.confirm)){{S.done=[];save();render()}}}};
}}
function ui(){{$("g52").hidden=S.mode!=="52";$("gstep").hidden=S.mode==="goal";$("ggoal").hidden=S.mode!=="goal";
  $("mode").value=S.mode;$("order").value=S.order;$("start").value=S.start;$("step").value=S.step;$("goal").value=S.goal;$("boxes").value=S.boxes;$("cur").value=S.cur;$("title").value=S.title;$("title").placeholder=T.titles[S.mode];$("color").value=S.color}}
function change(k,v,resets){{if(resets&&S.done.length&&!confirm(T.confirm)){{ui();return}}S[k]=v;if(resets)S.done=[];if(k==="goal"||k==="boxes")S.amounts=null;save();ui();render()}}
$("mode").onchange=e=>change("mode",e.target.value,true);
$("order").onchange=e=>change("order",e.target.value,true);
$("start").onchange=e=>change("start",e.target.value,false);
$("step").onchange=e=>change("step",Math.max(.5,+e.target.value||1),false);
$("goal").onchange=e=>change("goal",Math.max(10,Math.round(+e.target.value||0)),true);
$("boxes").onchange=e=>change("boxes",+e.target.value,true);
$("shuffle").onclick=()=>{{if(S.done.length&&!confirm(T.confirm))return;S.amounts=splitGoal(+S.goal,+S.boxes);S.done=[];save();render()}};
$("cur").onchange=e=>change("cur",e.target.value,false);
$("title").oninput=e=>{{S.title=e.target.value;save();render()}};
$("color").onchange=e=>change("color",+e.target.value,false);
$("sheet").addEventListener("click",e=>{{const c=e.target.closest(".cell");if(!c)return;const i=+c.dataset.i,k=S.done.indexOf(i);if(k>=0)S.done.splice(k,1);else S.done.push(i);save();render()}});
addEventListener("resize",render);
$("print").onclick=()=>{{const a=amounts();if(!a.length)return;const n=a.length,p=$("printArea");p.innerHTML=`<div class="sheet">${{sheetHTML(a,true)}}</div>`;const sh=p.firstChild;applyPal(sh);sh.style.setProperty("--cols",cols(n,false));
  const rows=Math.ceil(n/cols(n,false));sh.style.setProperty("--ph",(n>52?16:n>25?24:30)+"mm");sh.style.setProperty("--pf",(n>52?"10pt":"12pt"));window.print()}};
/* PNG */
function rr(x,X,Y,w,h,r){{x.beginPath();x.moveTo(X+r,Y);x.arcTo(X+w,Y,X+w,Y+h,r);x.arcTo(X+w,Y+h,X,Y+h,r);x.arcTo(X,Y+h,X,Y,r);x.arcTo(X,Y,X+w,Y,r);x.closePath()}}
function png(W,H,name){{(document.fonts&&document.fonts.ready?document.fonts.ready:Promise.resolve()).then(()=>{{
  const a=amounts();if(!a.length)return;const n=a.length,p=PAL[+S.color]||PAL[0],done=new Set(S.done),d=S.mode==="52"?dates():[];
  const C=W<H&&W<1200?(n<=25?5:n<=52?6:10):cols(n,false),R=Math.ceil(n/C);
  const cv=document.createElement("canvas");cv.width=W;cv.height=H;const x=cv.getContext("2d");x.fillStyle="#fff";x.fillRect(0,0,W,H);
  const pad=Math.round(W*.06),top=Math.round(H*(W<1200?.16:.12)),bottom=Math.round(H*.06),gap=Math.round(W*.012);
  x.textAlign="center";x.textBaseline="middle";x.fillStyle=p[0];let fs=Math.round(W*.065);x.font=`600 ${{fs}}px Fredoka,Arial`;while(x.measureText(title()).width>W-2*pad&&fs>20){{fs-=2;x.font=`600 ${{fs}}px Fredoka,Arial`}}
  x.fillText(title(),W/2,top*.42);
  const tot=a.reduce((s,v)=>s+v,0),sv=a.reduce((s,v,i)=>s+(done.has(i)?v:0),0);
  x.fillStyle="#5b6672";x.font=`700 ${{Math.round(W*.028)}}px Nunito,Arial`;x.fillText(sub(a),W/2,top*.7);
  if(sv){{x.fillStyle=p[0];x.fillText(T.saved+" "+money(sv)+" / "+money(tot),W/2,top*.9)}}
  const cw=(W-2*pad-gap*(C-1))/C,ch=Math.min(cw*1.05,(H-top-bottom-gap*(R-1))/R),gy=top+((H-top-bottom)-(R*ch+gap*(R-1)))/2;
  a.forEach((v,i)=>{{const r=Math.floor(i/C),c=i%C,X=pad+c*(cw+gap),Y=gy+r*(ch+gap),on=done.has(i);rr(x,X,Y,cw,ch,Math.min(cw,ch)*.16);x.fillStyle=on?p[0]:"#fff";x.fill();x.lineWidth=Math.max(2,W*.0022);x.strokeStyle=p[0];x.stroke();
    let f=Math.min(cw*.27,ch*.34);const t=money(v);x.font=`600 ${{f}}px Fredoka,Arial`;while(x.measureText(t).width>cw*.86&&f>8){{f-=1;x.font=`600 ${{f}}px Fredoka,Arial`}}
    const showD=d[i]&&ch>W*.06;x.fillStyle=on?"#fff":"#1d232b";x.fillText(t,X+cw/2,Y+ch/2-(showD?ch*.1:0));
    if(on){{x.strokeStyle=p[2];x.lineWidth=Math.max(2,f*.1);const tw=x.measureText(t).width;x.beginPath();x.moveTo(X+cw/2-tw/2,Y+ch/2-(showD?ch*.1:0));x.lineTo(X+cw/2+tw/2,Y+ch/2-(showD?ch*.1:0));x.stroke()}}
    if(showD){{x.font=`700 ${{Math.round(ch*.13)}}px Nunito,Arial`;x.fillStyle=on?"rgba(255,255,255,.75)":"#5b6672";x.fillText(T.wk+(i+1)+" · "+d[i],X+cw/2,Y+ch*.74)}}
  }});
  x.fillStyle="#9aa4ae";x.font=`600 ${{Math.round(W*.022)}}px Nunito,Arial`;x.fillText("bingocardgo.com",W/2,H-bottom*.5);
  const l=document.createElement("a");l.download=name;l.href=cv.toDataURL("image/png");l.click()}})}}
$("pngPhone").onclick=()=>png(1080,1920,"savings-challenge-phone.png");
$("pngPrint").onclick=()=>png(1654,2339,"savings-challenge-print.png");
load();ui();render();
</script>
<script defer src="https://www.pvuv.ai/f.js"
        data-site="TRjdgaAN"
        data-api="https://in.pvuv.ai"></script>
<!-- Clarity tracking code for https://bingocardgo.com/ -->
<script>
    (function(c,l,a,r,i,t,y){{
        c[a]=c[a]||function(){{(c[a].q=c[a].q||[]).push(arguments)}};
        t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i+"?ref=bwt";
        y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);
    }})(window, document, "clarity", "script", "zpsslwgmyq");
</script>
</body>
</html>
'''


def build(code):
    d = L[code]
    path = PATHS[code]
    langs = "".join(
        f'<a href="{h}" hreflang="{hl}"{" class=\"on\"" if c == code else ""}>{lab}</a>'
        for c, h, hl, lab in [("en", PATHS["en"], "en", "EN"), ("fr", PATHS["fr"], "fr", "FR"), ("ja", JA_PATH, "ja", "日本語")])
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebApplication", "name": d["app_name"], "applicationCategory": "FinanceApplication", "operatingSystem": "Any",
         "inLanguage": code, "offers": {"@type": "Offer", "price": "0", "priceCurrency": d["cur"]}, "description": d["desc"]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d["faq"]]}]}
    tj = {k: d[k] for k in ("locale", "cur", "total", "saved", "left", "reset", "wk", "titles", "confirm", "too_small", "goal_sub")}
    tj["lang"] = code
    cur_opts = "".join(f'<option value="{c}"{" selected" if c == d["cur"] else ""}>{lab}</option>' for c, lab in CURRENCIES)
    color_opts = "".join(f'<option value="{i}">{n}</option>' for i, n in enumerate(d["colors"]))
    html = TPL.format(
        site=SITE, p_en=PATHS["en"], p_fr=PATHS["fr"], canonical=SITE + path, logo=LOGO, langs=langs,
        ld=json.dumps(ld, ensure_ascii=False), tjson=json.dumps(tj, ensure_ascii=False),
        cur_opts=cur_opts, color_opts=color_opts,
        buy=BUY.get(code, ""),
        f0=d["foot"][0], f1=d["foot"][1], f2=d["foot"][2], f3=d["foot"][3], f4=d["foot"][4],
        **{k: v for k, v in d.items() if isinstance(v, str)})
    out = os.path.join(root, path.strip("/"), "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(html)
    print("wrote", out)


for c in ("en", "fr"):
    build(c)
