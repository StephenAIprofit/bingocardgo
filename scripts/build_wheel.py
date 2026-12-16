"""Build the wheel of life pages (EN + FR) and the wellness wheel (EN) from one template.

    python3 scripts/build_wheel.py .
    python3 scripts/site_chrome.py .

Placeholders in TPL are written as %%name%%.
"""
import json, os, sys

root = sys.argv[1] if len(sys.argv) > 1 else "."
SITE = "https://www.bingocardgo.com"
PATHS = {"en": "/wheel-of-life/", "fr": "/fr/roue-de-la-vie/", "wellness": "/wellness-wheel/"}

LOGO = ('<svg viewBox="0 0 64 64" xmlns="http://www.w3.org/2000/svg"><rect width="64" height="64" rx="16" fill="#1f3a5f"/>'
        '<g fill="#ffffff" fill-opacity=".9"><rect x="12" y="12" width="11" height="11" rx="3"/><rect x="26.5" y="12" width="11" height="11" rx="3"/>'
        '<rect x="41" y="12" width="11" height="11" rx="3"/><rect x="12" y="26.5" width="11" height="11" rx="3"/><rect x="41" y="26.5" width="11" height="11" rx="3"/>'
        '<rect x="12" y="41" width="11" height="11" rx="3"/><rect x="26.5" y="41" width="11" height="11" rx="3"/><rect x="41" y="41" width="11" height="11" rx="3"/></g>'
        '<circle cx="32" cy="32" r="7" fill="#f2b544"/></svg>')

L = {
"en": {
 "lang": "en", "home": "/", "locale": "en-US",
 "title": "Wheel of Life – Free Online Template, Printable &amp; PNG",
 "desc": "Free wheel of life tool. Score 8 areas of your life from 0 to 10, set a goal for each, and see the gaps on one wheel. Print it on one page or save it as an image. No sign-up.",
 "og": "Wheel of Life – Free Online Template",
 "h1": "Wheel of Life: Free Online Template (Printable)",
 "lead": "Score each area of your life from 0 to 10, now and where you want it to be. The wheel shows at a glance what is going well and what needs attention. Rename the areas, write one next step for the biggest gaps, then print it or save it as an image. Free, no sign-up.",
 "areas": ["Health", "Career", "Money", "Family", "Love", "Friends", "Personal growth", "Fun &amp; leisure"],
 "now": "Now", "goal": "Goal", "next": "Next step", "next_ph": "One small thing I'll do",
 "add": "+ Add an area", "del": "Remove", "areas_h": "Your areas",
 "wheel_t": "My Wheel of Life", "avg": "Average", "gaps_h": "Biggest gaps",
 "colors": ["Rainbow", "Navy", "Sage", "Mono"], "l_color": "Colors", "l_title": "Title",
 "print": "Print (1 page)", "png_sq": "Square image (PNG)", "png_ph": "Phone wallpaper (PNG)",
 "snap": "Save today's snapshot", "cmp": "Compare with", "cmp_none": "No comparison",
 "snap_saved": "Snapshot saved", "legend_now": "Now", "legend_goal": "Goal", "legend_prev": "Snapshot",
 "reset": "Start over", "confirm_reset": "Clear all areas, scores and notes?",
 "tbl": ["Area", "Now", "Goal", "Gap", "Next step"], "max": "Up to 12 areas.",
 "h_print": "In the print window choose A4 or Letter and keep the scale at 100%. Your answers stay in this browser.",
 "body": """
<section class="seo" id="how">
<h2>How to use the wheel of life</h2>
<p>1. Look at each area and ask yourself how satisfied you are with it today. Give it a score from 0 (not at all) to 10 (couldn't be better). Go with your first answer.<br>
2. Now set a goal score: where would you like this area to be in a year? It does not have to be 10. A 7 can be the right goal for an area that matters less to you right now.<br>
3. Look at the wheel. A bumpy wheel does not roll well: the dents show where your attention could go. The list of biggest gaps does the math for you.<br>
4. Pick one or two areas and write one small next step for each. Small is the point: book the check-up, call your sister, set up the automatic transfer.</p>
<p>Do it again in three or six months. Save a snapshot today, and next time you can lay the new wheel over the old one.</p>
<h3>Questions to ask for each area</h3>
<p><b>Health:</b> How is my energy? Am I sleeping, moving and eating the way I want?<br>
<b>Career:</b> Does my work use what I am good at? Am I learning?<br>
<b>Money:</b> Do I know where my money goes? Do I worry about it?<br>
<b>Family:</b> Do I spend the time I want with the people closest to me?<br>
<b>Love:</b> Do I feel close and supported, single or not?<br>
<b>Friends:</b> Who did I really talk to this month?<br>
<b>Personal growth:</b> What have I learned or tried that was new?<br>
<b>Fun &amp; leisure:</b> When did I last do something only because I enjoy it?</p>
<p>Looking at health and well-being in more detail? Try the <a href="/wellness-wheel/">wellness wheel</a>, with eight dimensions of wellness.</p>
<p>Turning the gaps into goals? Put them on a <a href="/">2027 goal bingo card</a> or track them daily with the <a href="/habit-tracker/">habit tracker</a>. Need ideas for an area? Browse <a href="/new-years-resolution-ideas/">New Year's resolution ideas</a> by category.</p>
</section>
<section class="seo" id="faq">
<h2>FAQ</h2>
<h3>What is the wheel of life?</h3>
<p>A circle split into the main areas of your life. You score each area, and the shape you get shows how balanced your life feels right now. Life coaches use it often, but you do not need a coach to use it.</p>
<h3>Which areas should I use?</h3>
<p>The eight here are a common starting point. Rename any of them, remove the ones that do not fit, or add your own, up to 12.</p>
<h3>Are my answers private?</h3>
<p>Yes. Everything stays in this browser on this device. Nothing is sent to us.</p>
<h3>Is it free?</h3>
<p>Yes, no sign-up. Print or download as often as you like.</p>
</section>""",
 "faq": [("What is the wheel of life?", "A circle split into the main areas of your life. You score each area from 0 to 10 and the shape shows how balanced your life feels right now."),
         ("Which areas should I use?", "Eight common areas are a good start: health, career, money, family, love, friends, personal growth and fun. Rename, remove or add your own, up to 12."),
         ("Are my answers private?", "Yes. Everything stays in your browser on your device. Nothing is sent to us."),
         ("Is it free?", "Yes, no sign-up.")],
 "app_name": "Wheel of Life Template",
 "mini": '<a class="pk-mini" href="#pack">Printable workbook · 14 pages <b>$3.90 ↓</b></a>',
 "tpl": '<p class="tpl">Prefer pen and paper? Blank wheel of life template (PDF): <a href="/downloads/wheel-of-life-template-letter.pdf" download>US Letter</a> · <a href="/downloads/wheel-of-life-template-a4.pdf" download>A4</a></p>',
 "key": "wheel-en", "png": "wheel-of-life",
 "foot": ("2027 Bingo Card Generator", "About", "/about/", "Privacy", "/privacy/"),
},
"fr": {
 "lang": "fr", "home": "/fr/", "locale": "fr-FR",
 "title": "Roue de la vie : modèle gratuit en ligne, à imprimer (PNG)",
 "desc": "Roue de la vie gratuite en ligne. Note 8 domaines de ta vie de 0 à 10, fixe un objectif pour chacun et vois les écarts sur une seule roue. À imprimer sur une page ou à enregistrer en image. Sans inscription.",
 "og": "Roue de la vie : modèle gratuit en ligne",
 "h1": "Roue de la vie : modèle gratuit en ligne (à imprimer)",
 "lead": "Note chaque domaine de ta vie de 0 à 10, aujourd'hui et là où tu voudrais qu'il soit. La roue montre d'un coup d'œil ce qui va bien et ce qui demande de l'attention. Renomme les domaines, écris une prochaine étape pour les plus gros écarts, puis imprime-la ou enregistre-la en image. Gratuit, sans inscription.",
 "areas": ["Santé", "Travail", "Argent", "Famille", "Amour", "Amis", "Développement perso", "Loisirs"],
 "now": "Aujourd'hui", "goal": "Objectif", "next": "Prochaine étape", "next_ph": "Une petite action concrète",
 "add": "+ Ajouter un domaine", "del": "Supprimer", "areas_h": "Tes domaines",
 "wheel_t": "Ma roue de la vie", "avg": "Moyenne", "gaps_h": "Les plus gros écarts",
 "colors": ["Arc-en-ciel", "Marine", "Sauge", "Noir et blanc"], "l_color": "Couleurs", "l_title": "Titre",
 "print": "Imprimer (1 page)", "png_sq": "Image carrée (PNG)", "png_ph": "Fond d'écran (PNG)",
 "snap": "Enregistrer la roue du jour", "cmp": "Comparer avec", "cmp_none": "Pas de comparaison",
 "snap_saved": "Roue enregistrée", "legend_now": "Aujourd'hui", "legend_goal": "Objectif", "legend_prev": "Avant",
 "reset": "Recommencer", "confirm_reset": "Effacer tous les domaines, notes et étapes ?",
 "tbl": ["Domaine", "Auj.", "Obj.", "Écart", "Prochaine étape"], "max": "12 domaines maximum.",
 "h_print": "Dans la fenêtre d'impression, choisis A4 et garde l'échelle à 100 %. Tes réponses restent dans ce navigateur.",
 "body": """
<section class="seo" id="how">
<h2>Comment faire ta roue de la vie</h2>
<p>1. Pour chaque domaine, demande-toi à quel point tu en es satisfait aujourd'hui. Donne une note de 0 (pas du tout) à 10 (parfait). Garde ta première réponse.<br>
2. Fixe ensuite une note objectif : où voudrais-tu que ce domaine soit dans un an ? Pas besoin de viser 10. Un 7 peut être le bon objectif pour un domaine moins prioritaire en ce moment.<br>
3. Regarde la roue. Une roue bosselée roule mal : les creux montrent où mettre ton attention. La liste des plus gros écarts fait le calcul pour toi.<br>
4. Choisis un ou deux domaines et écris une petite prochaine étape pour chacun. Petite, c'est le but : prendre rendez-vous chez le médecin, appeler ta sœur, programmer un virement automatique.</p>
<p>Refais l'exercice dans trois ou six mois. Enregistre la roue du jour, et la prochaine fois tu pourras superposer la nouvelle à l'ancienne.</p>
<h3>Les questions à se poser</h3>
<p><b>Santé :</b> Comment est mon énergie ? Est-ce que je dors, bouge et mange comme je le veux ?<br>
<b>Travail :</b> Mon travail utilise-t-il ce que je sais bien faire ? Est-ce que j'apprends ?<br>
<b>Argent :</b> Est-ce que je sais où va mon argent ? Est-ce qu'il m'inquiète ?<br>
<b>Famille :</b> Est-ce que je passe le temps que je veux avec mes proches ?<br>
<b>Amour :</b> Est-ce que je me sens proche et soutenu, en couple ou non ?<br>
<b>Amis :</b> À qui ai-je vraiment parlé ce mois-ci ?<br>
<b>Développement perso :</b> Qu'ai-je appris ou essayé de nouveau ?<br>
<b>Loisirs :</b> Quand ai-je fait quelque chose juste pour le plaisir ?</p>
<p>Tu veux transformer les écarts en objectifs ? Mets-les sur ta <a href="/fr/">carte de bingo 2027</a> ou relève le <a href="/fr/defi-52-semaines/">défi 52 semaines</a> pour la partie argent.</p>
</section>
<section class="seo" id="faq">
<h2>Questions fréquentes</h2>
<h3>C'est quoi la roue de la vie ?</h3>
<p>Un cercle découpé selon les grands domaines de ta vie. Tu notes chaque domaine, et la forme obtenue montre à quel point ta vie te semble équilibrée en ce moment. Les coachs l'utilisent souvent, mais tu peux la faire seul.</p>
<h3>Quels domaines choisir ?</h3>
<p>Les huit proposés sont un point de départ courant. Renomme-les, supprime ceux qui ne te parlent pas ou ajoute les tiens, jusqu'à 12.</p>
<h3>Mes réponses restent-elles privées ?</h3>
<p>Oui. Tout reste dans ce navigateur, sur cet appareil. Rien ne nous est envoyé.</p>
<h3>C'est gratuit ?</h3>
<p>Oui, sans inscription. Imprime ou télécharge autant que tu veux.</p>
</section>""",
 "faq": [("C'est quoi la roue de la vie ?", "Un cercle découpé selon les grands domaines de ta vie. Tu notes chaque domaine de 0 à 10 et la forme montre à quel point ta vie te semble équilibrée."),
         ("Quels domaines choisir ?", "Huit domaines courants : santé, travail, argent, famille, amour, amis, développement perso et loisirs. Tu peux les renommer, en supprimer ou en ajouter, jusqu'à 12."),
         ("Mes réponses restent-elles privées ?", "Oui. Tout reste dans ton navigateur, sur ton appareil."),
         ("C'est gratuit ?", "Oui, sans inscription.")],
 "app_name": "Roue de la vie",
 "mini": '<a class="pk-mini" href="#pack">Cahier à imprimer · 14 pages <b>3,90 € ↓</b></a>',
 "tpl": "", "key": "wheel-fr", "png": "roue-de-la-vie",
 "foot": ("Carte de bingo 2027", "À propos", "/fr/about/", "Confidentialité", "/fr/privacy/"),
},
"wellness": {
 "lang": "en", "home": "/", "locale": "en-US",
 "title": "Wellness Wheel – Free Online Template, Printable &amp; PNG",
 "desc": "Free wellness wheel tool. Score the 8 dimensions of wellness from 0 to 10, set a goal for each and see the gaps on one wheel. Print it, save it as an image or download a blank PDF template. No sign-up.",
 "og": "Wellness Wheel – Free Online Template",
 "h1": "Wellness Wheel: Free Online Template (Printable)",
 "lead": "Score the eight dimensions of wellness from 0 to 10, now and where you want them to be. The wheel shows at a glance where you feel well and where you could use more care. Rename the dimensions, write one next step for the biggest gaps, then print it, save it as an image or download a blank template. Free, no sign-up.",
 "areas": ["Physical", "Emotional", "Social", "Intellectual", "Spiritual", "Occupational", "Financial", "Environmental"],
 "now": "Now", "goal": "Goal", "next": "Next step", "next_ph": "One small thing I'll do",
 "add": "+ Add a dimension", "del": "Remove", "areas_h": "Your dimensions",
 "wheel_t": "My Wellness Wheel", "avg": "Average", "gaps_h": "Biggest gaps",
 "colors": ["Rainbow", "Navy", "Sage", "Mono"], "l_color": "Colors", "l_title": "Title",
 "print": "Print (1 page)", "png_sq": "Square image (PNG)", "png_ph": "Phone wallpaper (PNG)",
 "snap": "Save today's snapshot", "cmp": "Compare with", "cmp_none": "No comparison",
 "snap_saved": "Snapshot saved", "legend_now": "Now", "legend_goal": "Goal", "legend_prev": "Snapshot",
 "reset": "Start over", "confirm_reset": "Clear all dimensions, scores and notes?",
 "tbl": ["Dimension", "Now", "Goal", "Gap", "Next step"], "max": "Up to 12 dimensions.",
 "h_print": "In the print window choose A4 or Letter and keep the scale at 100%. Your answers stay in this browser.",
 "body": """
<section class="seo" id="dimensions">
<h2>The 8 dimensions of wellness</h2>
<p>The wellness wheel splits well-being into eight parts. They affect each other: poor sleep shows up in your mood, money worries show up in your health. Scoring them side by side helps you see where to start.</p>
<p><b>Physical:</b> sleep, movement, food and looking after your body.<br>
<b>Emotional:</b> noticing and handling your feelings, and coping with stress.<br>
<b>Social:</b> relationships with friends, family and the people around you.<br>
<b>Intellectual:</b> learning, curiosity and using your mind in new ways.<br>
<b>Spiritual:</b> a sense of meaning and purpose, and the values you live by.<br>
<b>Occupational:</b> satisfaction from your work or studies, and balance with the rest of life.<br>
<b>Financial:</b> handling your money now and feeling secure about the future.<br>
<b>Environmental:</b> safe, pleasant surroundings at home, at work and outdoors.</p>
<h3>Questions to ask for each dimension</h3>
<p><b>Physical:</b> Am I sleeping enough? How often do I move during the day?<br>
<b>Emotional:</b> How do I handle stress? Who do I talk to when things are hard?<br>
<b>Social:</b> Who did I spend real time with this month? Do I feel I belong?<br>
<b>Intellectual:</b> What have I learned lately? What am I curious about?<br>
<b>Spiritual:</b> What gives my days meaning? Do my choices match my values?<br>
<b>Occupational:</b> Does my work or study use my strengths? Can I switch off afterwards?<br>
<b>Financial:</b> Do I know where my money goes? Do I have a cushion for surprises?<br>
<b>Environmental:</b> Do I feel comfortable at home? How much time do I spend outside?</p>
</section>
<section class="seo" id="how">
<h2>How to use the wellness wheel</h2>
<p>1. Give each dimension a score from 0 (needs a lot of care) to 10 (thriving). Go with your first answer.<br>
2. Set a goal score for the next few months. It does not have to be 10.<br>
3. Look at the biggest gaps and write one small next step for one or two of them: a walk after lunch, a call to a friend, a budget for the month.<br>
4. Save a snapshot and do the wheel again in a month or a term. The comparison shows what has changed.</p>
<h3>In a class, group or counseling session</h3>
<p>Teachers, school counselors and therapists often use the wellness wheel as a starting point for a conversation. Print the <a href="/downloads/wellness-wheel-template-letter.pdf">blank template</a> for each person, or have everyone fill it in online and print one page with the wheel and the action table. Nothing is stored on our side, so no accounts or data handling are needed.</p>
<p>Want to look at your whole life rather than well-being? Use the <a href="/wheel-of-life/">wheel of life</a>. To build the habits behind your next steps, try the <a href="/habit-tracker/">habit tracker</a>, or put your goals on a <a href="/">2027 goal bingo card</a>.</p>
</section>
<section class="seo" id="faq">
<h2>FAQ</h2>
<h3>What is a wellness wheel?</h3>
<p>A circle split into the dimensions of wellness. You score each one, and the shape shows which parts of your well-being are strong and which need attention. Schools, universities and health services use it for self-assessment.</p>
<h3>What are the 8 dimensions of wellness?</h3>
<p>Physical, emotional, social, intellectual, spiritual, occupational, financial and environmental. Some versions use six or seven; rename, remove or add dimensions to match the one you use.</p>
<h3>What is the difference between a wellness wheel and a wheel of life?</h3>
<p>The wellness wheel focuses on well-being. The <a href="/wheel-of-life/">wheel of life</a> covers life areas such as career, money, family and fun. Both use the same 0–10 scoring.</p>
<h3>Is there a printable version?</h3>
<p>Yes. Print your filled-in wheel on one page, or download the blank template as a PDF in <a href="/downloads/wellness-wheel-template-letter.pdf">US Letter</a> or <a href="/downloads/wellness-wheel-template-a4.pdf">A4</a>.</p>
<h3>Are my answers private?</h3>
<p>Yes. Everything stays in this browser on this device. Nothing is sent to us.</p>
</section>""",
 "faq": [("What is a wellness wheel?", "A circle split into the dimensions of wellness. You score each one from 0 to 10, and the shape shows which parts of your well-being are strong and which need attention."),
         ("What are the 8 dimensions of wellness?", "Physical, emotional, social, intellectual, spiritual, occupational, financial and environmental."),
         ("What is the difference between a wellness wheel and a wheel of life?", "The wellness wheel focuses on well-being; the wheel of life covers life areas such as career, money, family and fun. Both use 0–10 scoring."),
         ("Is there a printable version?", "Yes. Print your filled-in wheel on one page, or download the blank template as a PDF in US Letter or A4."),
         ("Are my answers private?", "Yes. Everything stays in your browser on your device.")],
 "app_name": "Wellness Wheel Template",
 "mini": "",
 "tpl": '<p class="tpl">Prefer pen and paper? Blank wellness wheel template (PDF): <a href="/downloads/wellness-wheel-template-letter.pdf" download>US Letter</a> · <a href="/downloads/wellness-wheel-template-a4.pdf" download>A4</a></p>',
 "key": "wellness-en", "png": "wellness-wheel",
 "foot": ("2027 Bingo Card Generator", "About", "/about/", "Privacy", "/privacy/"),
},
}

TPL = r'''<!DOCTYPE html>
<html lang="%%lang%%">
<head>
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-K22ZLTQ5"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
</script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%%title%%</title>
<meta name="description" content="%%desc%%">
<link rel="canonical" href="%%canonical%%">
%%alts%%<meta property="og:title" content="%%og%%">
<meta property="og:description" content="%%desc%%">
<meta property="og:type" content="website">
<meta name="theme-color" content="#1f3a5f">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&family=Nunito:wght@400;600;700;800&display=swap" rel="stylesheet">
<script type="application/ld+json">%%ld%%</script>
<style>
:root{--ink:#1d232b;--muted:#5b6672;--line:#d6dde6;--c1:#1f3a5f}
*{box-sizing:border-box}
body{margin:0;font-family:"Nunito",system-ui,sans-serif;color:var(--ink);background:#f7f8fa;line-height:1.55}
header{background:#fff;border-bottom:1px solid var(--line)}
.wrap{max-width:1080px;margin:0 auto;padding:0 18px}
.top{display:flex;align-items:center;justify-content:space-between;height:56px}
.logo{display:flex;align-items:center;gap:9px;text-decoration:none;font-family:"Fredoka",sans-serif;font-weight:600;font-size:22px;color:#1f3a5f}.logo svg{width:32px;height:32px}.logo b{color:#e2a33b;font-weight:600}
.topr{display:flex;align-items:center}
.top nav a{color:var(--muted);text-decoration:none;margin-left:16px;font-size:14px;font-weight:700}
.langs{display:flex;gap:2px;margin-left:16px;border:1.5px solid #d6dde6;border-radius:999px;padding:3px}
.langs a{font-family:"Fredoka",sans-serif;font-weight:600;font-size:13px;text-decoration:none;color:#5b6672;border-radius:999px;padding:3px 9px}
.langs a.on{background:#1f3a5f;color:#fff}
h1,h2,h3,.btn{font-family:"Fredoka",sans-serif}
h1{font-size:34px;font-weight:600;margin:26px 0 6px;line-height:1.2;color:#1f3a5f}
.lead{color:var(--muted);margin:0 0 20px;max-width:800px}
.app{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:22px;align-items:start}
.card{background:#fff;border:1px solid var(--line);border-radius:12px;padding:16px}
.card h2{font-size:16px;margin:0 0 8px;color:#1f3a5f}
.wheelbox{position:sticky;top:12px}
#wheel{width:100%;height:auto;display:block}
.ttl{font-family:"Fredoka",sans-serif;font-weight:600;font-size:24px;color:#1f3a5f;text-align:center;margin:0}
.meta{text-align:center;color:var(--muted);font-size:13px;margin:2px 0 6px}
.legend{display:flex;gap:14px;justify-content:center;font-size:12px;color:var(--muted);margin-top:4px;flex-wrap:wrap}
.legend i{display:inline-block;width:18px;height:0;border-top:3px solid #1f3a5f;vertical-align:middle;margin-right:5px}
.legend i.g{border-top:2.5px dashed #1f3a5f}.legend i.p{border-top:2.5px dotted #8a94a0}.legend i.n{height:10px;border:0;background:#9fb6d3;border-radius:2px}
.gaps{margin-top:12px;border-top:1px solid var(--line);padding-top:10px}
.gaps h3{font-size:14px;margin:0 0 6px}
.gaps ol{margin:0;padding-left:20px;font-size:14px}.gaps li{margin:2px 0}.gaps .s{color:var(--muted)}
.row{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px;align-items:center}
.btn{border:1px solid var(--line);background:#fff;border-radius:8px;padding:9px 13px;font-size:14px;font-weight:600;cursor:pointer;color:var(--ink)}
.btn:hover{border-color:#1f3a5f}.btn.primary{background:#1f3a5f;color:#fff;border-color:#1f3a5f}
.btn.link{border:0;background:none;color:var(--muted);text-decoration:underline;padding:4px 0;font-family:inherit;font-size:13px}
input[type=text],select{padding:7px 9px;border:1px solid var(--line);border-radius:8px;font:inherit;font-size:14px;background:#fff;min-width:0}
label.sm{font-size:12px;color:var(--muted)}
.app>*{min-width:0}.opts{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:8px;margin-bottom:8px}.opts div{display:flex;flex-direction:column;gap:3px}
.area{border:1.5px solid var(--line);border-radius:10px;padding:10px 12px;margin-top:10px}
.area .h{display:flex;align-items:center;gap:8px}
.area .dot{width:14px;height:14px;border-radius:50%;flex:none}
.area .name{flex:1;font-weight:800;border-color:transparent;background:#f3f5f8}
.area .x{border:0;background:none;color:var(--muted);font-size:20px;cursor:pointer;line-height:1;padding:0 4px}
.sl{display:grid;grid-template-columns:76px 1fr 26px;gap:8px;align-items:center;margin-top:6px;font-size:13px;color:var(--muted)}
.sl b{font-family:"Fredoka",sans-serif;font-size:16px;color:var(--ink);text-align:right}
input[type=range]{width:100%;accent-color:#1f3a5f}
.area .nx{width:100%;margin-top:6px}
.hint{font-size:12px;color:var(--muted);margin-top:6px}
.tpl{font-size:13px;margin-top:8px}.tpl a{color:#1f3a5f;font-weight:700}
.toast{position:fixed;left:50%;bottom:20px;transform:translateX(-50%) translateY(120px);background:#1f3a5f;color:#fff;padding:9px 16px;border-radius:99px;font-weight:700;transition:transform .25s;z-index:80}.toast.on{transform:translateX(-50%) translateY(0)}
section.seo{background:#fff;border:1px solid var(--line);border-radius:12px;padding:20px 22px;margin:24px 0}
section.seo h2{font-size:21px;margin:0 0 8px;color:#1f3a5f}section.seo h3{font-size:16px;margin:16px 0 4px}
footer{color:var(--muted);font-size:13px;text-align:center;padding:24px 0 40px}footer a{color:var(--muted)}
#printArea{display:none}
@media (max-width:820px){.app{grid-template-columns:1fr}.wheelbox{position:static}h1{font-size:25px}}
@media print{
  @page{margin:12mm}
  body>*{display:none!important}
  #printArea{display:block!important}
  #printArea *{-webkit-print-color-adjust:exact;print-color-adjust:exact}
  #printArea .ttl{font-size:20pt}
  #printArea svg{width:150mm;height:115mm;display:block;margin:2mm auto 3mm}
  #printArea table{width:100%;border-collapse:collapse;font-size:9.5pt}
  #printArea th,#printArea td{border:1px solid #b9c2cc;padding:1.6mm 2mm;text-align:left;vertical-align:top}
  #printArea th{background:#eef2f7}
  #printArea td.c{text-align:center;width:13mm}
  #printArea td.nx{height:8mm}
}
</style>
</head>
<body>
<header><div class="wrap top"><a class="logo" href="%%home%%" aria-label="bingocardgo">%%logo%%<span>bingocard<b>go</b></span></a><div class="topr"><nav></nav>%%langsdiv%%</div></div></header>
<main class="wrap">
<h1>%%h1%%</h1>
<p class="lead">%%lead%%</p>
<div class="app">
<div class="card wheelbox">
  <p class="ttl" id="ttl"></p>
  <p class="meta" id="meta"></p>
  <svg id="wheel" viewBox="0 70 600 460" role="img" aria-label="%%wheel_t%%"></svg>
  <div class="legend"><span><i class="n"></i>%%legend_now%%</span><span><i class="g"></i>%%legend_goal%%</span><span id="lgPrev" hidden><i class="p"></i>%%legend_prev%%</span></div>
  <div class="gaps"><h3>%%gaps_h%%</h3><ol id="gaps"></ol></div>
  <div class="row"><button class="btn primary" id="print">%%print%%</button><button class="btn" id="pngSq">%%png_sq%%</button><button class="btn" id="pngPh">%%png_ph%%</button></div>
  <div class="row"><button class="btn" id="snap">%%snap%%</button><select id="cmp" aria-label="%%cmp%%"></select></div>
  <div class="hint">%%h_print%%</div>
  %%tpl%%%%mini%%
</div>
<div class="card">
  <div class="opts"><div><label class="sm" for="title">%%l_title%%</label><input type="text" id="title" maxlength="40"></div><div><label class="sm" for="color">%%l_color%%</label><select id="color">%%color_opts%%</select></div></div>
  <h2>%%areas_h%%</h2>
  <div id="areas"></div>
  <div class="row"><button class="btn" id="add">%%add%%</button><span class="hint" style="margin:0">%%max%%</span></div>
  <div class="row"><button class="btn link" id="reset">%%reset%%</button></div>
</div>
</div>
%%body%%
</main>
<footer>© bingocardgo.com · <a href="%%home%%">%%f0%%</a> · <a href="%%f2%%">%%f1%%</a> · <a href="%%f4%%">%%f3%%</a></footer>
<div id="printArea"></div>
<div class="toast" id="toast"></div>
<script>
const T=%%tjson%%;
const $=id=>document.getElementById(id);
const KEY=T.key;
const THEMES=[null,["#1f3a5f","#4d6f99","#7f9cc2","#b3c6de"],["#3f6b55","#5f8b73","#8db09b","#bdd3c4"],["#222","#555","#888","#bbb"]];
const RAINBOW=["#e8836b","#f0b45c","#e9d66b","#8cc983","#5fb7a8","#6fa4dc","#9a8fdc","#d98cc1","#e59a9a","#a7c46a","#6cc6d9","#c4a27a"];
const NOW=[6,5,4,7,5,6,5,3];
function fresh(){return {title:"",color:0,areas:T.areas.map((n,i)=>({n,now:NOW[i]??5,goal:8,next:""})),snaps:[],cmp:-1}}
let S=fresh();
function save(){try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}}
function load(){try{const s=JSON.parse(localStorage.getItem(KEY));if(s&&Array.isArray(s.areas)&&s.areas.length)S=Object.assign(fresh(),s)}catch(e){}}
function esc(s){return String(s).replace(/[<>&"]/g,x=>({"<":"&lt;",">":"&gt;","&":"&amp;",'"':"&quot;"}[x]))}
function dec(s){const t=document.createElement("textarea");t.innerHTML=s;return t.value}
function col(i){const t=THEMES[+S.color];if(!t)return RAINBOW[i%RAINBOW.length];return t[i%t.length]}
function main(){return +S.color===0?"#1f3a5f":THEMES[+S.color][0]}
function today(){return new Date().toLocaleDateString(T.locale,{year:"numeric",month:"short",day:"numeric"})}
function avg(k){return S.areas.length?(S.areas.reduce((a,x)=>a+x[k],0)/S.areas.length):0}
function title(){return S.title||T.wheel_t}
function prev(){const s=S.snaps[S.cmp];if(!s)return null;const m={};s.areas.forEach(a=>m[a.n]=a.now);return {date:s.date,m}}
/* geometry shared by SVG and canvas */
function geo(R){const n=S.areas.length,step=2*Math.PI/n,a0=-Math.PI/2-step/2;return {n,step,a0,R}}
function pt(cx,cy,r,a){return [cx+r*Math.cos(a),cy+r*Math.sin(a)]}
function wedge(cx,cy,r,a1,a2){if(r<=0)return "";const [x1,y1]=pt(cx,cy,r,a1),[x2,y2]=pt(cx,cy,r,a2);return `M${cx},${cy}L${x1.toFixed(2)},${y1.toFixed(2)}A${r},${r} 0 ${a2-a1>Math.PI?1:0} 1 ${x2.toFixed(2)},${y2.toFixed(2)}Z`}
function arc(cx,cy,r,a1,a2){const [x1,y1]=pt(cx,cy,r,a1),[x2,y2]=pt(cx,cy,r,a2);return `M${x1.toFixed(2)},${y1.toFixed(2)}A${r},${r} 0 ${a2-a1>Math.PI?1:0} 1 ${x2.toFixed(2)},${y2.toFixed(2)}`}
function svg(size){
  const cx=300,cy=300,R=170,g=geo(R),pv=prev(),mc=main();let h="";
  for(let k=10;k>=2;k-=2)h+=`<circle cx="${cx}" cy="${cy}" r="${R*k/10}" fill="${k%4===2?"#f6f8fb":"#fff"}" stroke="#e3e8ef" stroke-width="1"/>`;
  S.areas.forEach((a,i)=>{const a1=g.a0+i*g.step,a2=a1+g.step;h+=`<path d="${wedge(cx,cy,R*a.now/10,a1+.004,a2-.004)}" fill="${col(i)}" fill-opacity=".85"/>`});
  S.areas.forEach((a,i)=>{const a1=g.a0+i*g.step;const [x,y]=pt(cx,cy,R,a1);h+=`<line x1="${cx}" y1="${cy}" x2="${x.toFixed(2)}" y2="${y.toFixed(2)}" stroke="#c9d2dd" stroke-width="1.2"/>`});
  if(pv)S.areas.forEach((a,i)=>{const v=pv.m[a.n];if(v==null||v<=0)return;const a1=g.a0+i*g.step;h+=`<path d="${arc(cx,cy,R*v/10,a1+.03,a1+g.step-.03)}" fill="none" stroke="#7d8793" stroke-width="3" stroke-dasharray="2 5" stroke-linecap="round"/>`});
  S.areas.forEach((a,i)=>{if(a.goal<=0)return;const a1=g.a0+i*g.step;h+=`<path d="${arc(cx,cy,R*a.goal/10,a1+.03,a1+g.step-.03)}" fill="none" stroke="${mc}" stroke-width="3.2" stroke-dasharray="9 6" stroke-linecap="round"/>`});
  h+=`<circle cx="${cx}" cy="${cy}" r="${R}" fill="none" stroke="#9aa6b4" stroke-width="1.5"/>`;
  for(let k=2;k<=10;k+=2)h+=`<text x="${cx+3}" y="${cy-R*k/10+11}" font-size="10" fill="#9aa4ae" font-family="Nunito,Arial">${k}</text>`;
  S.areas.forEach((a,i)=>{const am=g.a0+(i+.5)*g.step,[x,y]=pt(cx,cy,R+28,am),c=Math.cos(am),anchor=Math.abs(c)<.25?"middle":(c>0?"start":"end");
    const words=dec(a.n).split(" ");let lines=[],l="";words.forEach(w=>{if((l+" "+w).trim().length>12&&l){lines.push(l);l=w}else l=(l+" "+w).trim()});if(l)lines.push(l);
    const dy=-(lines.length-1)*8;h+=`<text x="${x.toFixed(1)}" y="${(y+dy).toFixed(1)}" text-anchor="${anchor}" dominant-baseline="middle" font-family="Fredoka,Arial" font-weight="600" font-size="16" fill="#1d232b">${lines.map((t,j)=>`<tspan x="${x.toFixed(1)}" dy="${j?16:0}">${esc(t)}</tspan>`).join("")}</text>`;
    const [sx,sy]=pt(cx,cy,R+12,am);h+=`<text x="${sx.toFixed(1)}" y="${sy.toFixed(1)}" text-anchor="middle" dominant-baseline="middle" font-family="Fredoka,Arial" font-weight="600" font-size="11" fill="${mc}">${a.now}</text>`});
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 70 600 460" ${size?`width="${size}" height="${Math.round(size*460/600)}"`:""}>${h}</svg>`;
}
function gaps(){return S.areas.map((a,i)=>({a,i,d:a.goal-a.now})).filter(x=>x.d>0).sort((x,y)=>y.d-x.d||x.a.now-y.a.now).slice(0,3)}
function renderWheel(){
  $("wheel").innerHTML=svg().replace(/^<svg[^>]*>|<\/svg>$/g,"");
  $("ttl").textContent=title();
  $("meta").textContent=today()+" · "+T.avg+" "+avg("now").toFixed(1)+" → "+avg("goal").toFixed(1);
  $("gaps").innerHTML=gaps().map(x=>`<li><b>${esc(dec(x.a.n))}</b> <span class="s">${x.a.now} → ${x.a.goal} (+${x.d})</span>${x.a.next?` · ${esc(x.a.next)}`:""}</li>`).join("")||"<li class='s'>—</li>";
  $("lgPrev").hidden=!prev();
}
function renderAreas(){
  $("areas").innerHTML=S.areas.map((a,i)=>`<div class="area" data-i="${i}"><div class="h"><span class="dot" style="background:${col(i)}"></span><input type="text" class="name" data-k="n" value="${esc(dec(a.n))}" maxlength="24" aria-label="Area"><button class="x" data-del="${i}" aria-label="${T.del}" title="${T.del}">×</button></div>
  <div class="sl"><span>${T.now}</span><input type="range" min="0" max="10" step="1" data-k="now" value="${a.now}" aria-label="${esc(dec(a.n))} ${T.now}"><b>${a.now}</b></div>
  <div class="sl"><span>${T.goal}</span><input type="range" min="0" max="10" step="1" data-k="goal" value="${a.goal}" aria-label="${esc(dec(a.n))} ${T.goal}"><b>${a.goal}</b></div>
  <input type="text" class="nx" data-k="next" value="${esc(a.next||"")}" maxlength="80" placeholder="${T.next}: ${T.next_ph}"></div>`).join("");
  $("add").disabled=S.areas.length>=12;$("title").value=S.title;$("title").placeholder=T.wheel_t;$("color").value=S.color;
  $("cmp").innerHTML=`<option value="-1">${T.cmp_none}</option>`+S.snaps.map((s,i)=>`<option value="${i}">${T.cmp}: ${esc(s.date)}</option>`).join("");$("cmp").value=S.cmp;$("cmp").hidden=!S.snaps.length;
}
function all(){renderAreas();renderWheel()}
$("areas").addEventListener("input",e=>{const el=e.target,c=el.closest(".area");if(!c||!el.dataset.k)return;const a=S.areas[+c.dataset.i],k=el.dataset.k;
  if(k==="now"||k==="goal"){a[k]=+el.value;el.nextElementSibling.textContent=el.value}else if(k==="n")a.n=esc(el.value);else a.next=el.value;save();renderWheel()});
$("areas").addEventListener("click",e=>{const d=e.target.closest("[data-del]");if(!d)return;if(S.areas.length<=3)return;S.areas.splice(+d.dataset.del,1);save();all()});
$("add").onclick=()=>{if(S.areas.length>=12)return;S.areas.push({n:"…",now:5,goal:8,next:""});save();all();const ins=document.querySelectorAll(".area .name");const l=ins[ins.length-1];l.value="";l.focus()};
$("title").oninput=e=>{S.title=e.target.value;save();renderWheel()};
$("color").onchange=e=>{S.color=+e.target.value;save();all()};
$("reset").onclick=()=>{if(confirm(T.confirm_reset)){const sn=S.snaps;S=fresh();S.snaps=sn;save();all()}};
$("snap").onclick=()=>{S.snaps.push({date:today(),areas:S.areas.map(a=>({n:a.n,now:a.now}))});if(S.snaps.length>12)S.snaps.shift();save();renderAreas();toast(T.snap_saved)};
$("cmp").onchange=e=>{S.cmp=+e.target.value;save();renderWheel()};
function toast(m){const t=$("toast");t.textContent=m;t.classList.add("on");setTimeout(()=>t.classList.remove("on"),1600)}
$("print").onclick=()=>{const rows=S.areas.map(a=>`<tr><td><b>${esc(dec(a.n))}</b></td><td class="c">${a.now}</td><td class="c">${a.goal}</td><td class="c">${a.goal-a.now>0?"+"+(a.goal-a.now):"–"}</td><td class="nx">${esc(a.next||"")}</td></tr>`).join("");
  $("printArea").innerHTML=`<p class="ttl">${esc(title())}</p><p class="meta">${$("meta").textContent}</p>${svg()}<table><tr>${T.tbl.map(t=>`<th>${t}</th>`).join("")}</tr>${rows}</table><p class="meta" style="margin-top:3mm">bingocardgo.com</p>`;window.print()};
function png(W,H,name){(document.fonts&&document.fonts.ready?document.fonts.ready:Promise.resolve()).then(()=>{
  const cv=document.createElement("canvas");cv.width=W;cv.height=H;const x=cv.getContext("2d");x.fillStyle="#fff";x.fillRect(0,0,W,H);
  const mc=main();x.textAlign="center";x.textBaseline="middle";x.fillStyle=mc;let fs=Math.round(W*.06);x.font=`600 ${fs}px Fredoka,Arial`;while(x.measureText(title()).width>W*.9&&fs>20){fs-=2;x.font=`600 ${fs}px Fredoka,Arial`}
  const tall=H>W*1.3,ty=tall?H*.12:W*.075;x.fillText(title(),W/2,ty);x.fillStyle="#5b6672";x.font=`700 ${Math.round(W*.026)}px Nunito,Arial`;x.fillText($("meta").textContent,W/2,ty+W*.06);
  const size=tall?W*1.0:W*.96,sh=size*460/600,img=new Image();img.onload=()=>{const top=tall?H*.2:W*.15;x.drawImage(img,(W-size)/2,top,size,sh);
    if(tall){const gp=gaps();let y=top+sh+W*.06;x.fillStyle=mc;x.font=`600 ${Math.round(W*.04)}px Fredoka,Arial`;x.fillText(T.gaps_h,W/2,y);y+=W*.065;
      x.font=`700 ${Math.round(W*.032)}px Nunito,Arial`;gp.forEach(g=>{x.fillStyle="#1d232b";let t=dec(g.a.n)+"  "+g.a.now+" → "+g.a.goal+(g.a.next?" · "+g.a.next:"");while(x.measureText(t).width>W*.88&&t.length>10)t=t.slice(0,-2);x.fillText(t,W/2,y);y+=W*.055})}
    x.fillStyle="#9aa4ae";x.font=`600 ${Math.round(W*.022)}px Nunito,Arial`;x.fillText("bingocardgo.com",W/2,H-W*.04);
    const l=document.createElement("a");l.download=name;l.href=cv.toDataURL("image/png");l.click()};
  img.src="data:image/svg+xml;charset=utf-8,"+encodeURIComponent(svg(1200))})}
$("pngSq").onclick=()=>png(1080,1080,T.png+".png");
$("pngPh").onclick=()=>png(1080,1920,T.png+"-phone.png");
load();all();
</script>
<script defer src="https://www.pvuv.ai/f.js"
        data-site="TRjdgaAN"
        data-api="https://in.pvuv.ai"></script>
<!-- Clarity tracking code for https://bingocardgo.com/ -->
<script>
    (function(c,l,a,r,i,t,y){
        c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};
        t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i+"?ref=bwt";
        y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);
    })(window, document, "clarity", "script", "zpsslwgmyq");
</script>
</body>
</html>
'''


def build(code):
    d = L[code]
    path = PATHS[code]
    if code in ("en", "fr"):
        langs = "".join(
            f'<a href="{h}" hreflang="{c}"{" class=\"on\"" if c == code else ""}>{lab}</a>'
            for c, h, lab in [("en", PATHS["en"], "EN"), ("fr", PATHS["fr"], "FR")])
        langsdiv = f'<div class="langs">{langs}</div>'
        alts = [("en", PATHS["en"]), ("fr", PATHS["fr"]), ("x-default", PATHS["en"])]
    else:
        langs, langsdiv = "", ""
        alts = [("en", path), ("x-default", path)]
    alts_html = "".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{u}">\n' for l, u in alts)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebApplication", "name": d["app_name"], "applicationCategory": "LifestyleApplication", "operatingSystem": "Any",
         "inLanguage": d["lang"], "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR" if code == "fr" else "USD"},
         "description": d["desc"]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d["faq"]]}]}
    tkeys = ("lang", "locale", "areas", "now", "goal", "next", "next_ph", "del", "wheel_t", "avg", "gaps_h", "cmp", "cmp_none",
             "snap_saved", "confirm_reset", "tbl", "key", "png")
    tj = {k: d[k] for k in tkeys}
    rep = dict(d)
    rep.update(site=SITE, p_en=PATHS["en"], p_fr=PATHS["fr"], canonical=SITE + path, logo=LOGO, langs=langs, langsdiv=langsdiv, alts=alts_html,
               ld=json.dumps(ld, ensure_ascii=False), tjson=json.dumps(tj, ensure_ascii=False),
               color_opts="".join(f'<option value="{i}">{n}</option>' for i, n in enumerate(d["colors"])),
               f0=d["foot"][0], f1=d["foot"][1], f2=d["foot"][2], f3=d["foot"][3], f4=d["foot"][4])
    html = TPL
    for k, v in rep.items():
        if isinstance(v, str):
            html = html.replace("%%" + k + "%%", v)
    assert "%%" not in html.replace("%%%%", ""), [l for l in html.split("\n") if "%%" in l][:3]
    out = os.path.join(root, path.strip("/"), "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(html)
    print("wrote", out)


for c in ("en", "fr", "wellness"):
    build(c)
