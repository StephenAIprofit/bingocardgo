"""Build fr/index.html from index.html, and add hreflang + language switch to both pages."""
import re, sys
root = sys.argv[1]
src = open(f"{root}/index.html", encoding="utf-8").read()
# the idea list and example card are added per language by home_static.py
src = re.sub(r"\n?<!--ideas-->.*?<!--/ideas-->", "", src, flags=re.S)
src = re.sub(r"<!--og-->.*?<!--/og-->\n", "", src, flags=re.S)
src = re.sub(r'<style id="hs-css">.*?</style>\n?', "", src)
src = re.sub(r'<section class="seo(?: t2| tf)"', '<section class="seo"', src)  # tones come from site_chrome.py
src = re.sub(r"\n?<!--ex-->.*?<!--/ex-->", "", src, flags=re.S)  # examples come from home_static.py
# the old JS-filled idea list (replaced by the static list from home_static.py)
src = re.sub(r'<section class="seo" id="ideas">\s*<h2>[^<]*</h2>\s*<p>.*?</p>\s*<ul class="ideas" id="ideaList"></ul>\s*</section>\n?', "", src, flags=re.S)
src = src.replace('$("ideaList").innerHTML=Object.values(IDEAS).flat().map(t=>`<li>${t}</li>`).join("");', "")

HREFLANG = ('<link rel="alternate" hreflang="en" href="https://www.bingocardgo.com/">\n'
            '<link rel="alternate" hreflang="fr" href="https://www.bingocardgo.com/fr/">\n'
            '<link rel="alternate" hreflang="x-default" href="https://www.bingocardgo.com/">\n')
LANG_CSS = '.lang{font-family:"Fredoka",sans-serif;font-weight:600;font-size:14px;text-decoration:none;color:#1f3a5f;border:1.5px solid #d6dde6;border-radius:999px;padding:4px 11px;margin-left:16px}.lang:hover{border-color:#1f3a5f}.topr{display:flex;align-items:center}\n'

def add_common(s, other_href, other_label):
    if 'hreflang="fr"' not in s:
        s = s.replace('<link rel="icon"', HREFLANG + '<link rel="icon"', 1)
    if '.lang{' not in s:
        s = s.replace('h1,h2,h3,.btn,', LANG_CSS + 'h1,h2,h3,.btn,', 1)
    if 'class="lang"' not in s:
        s = re.sub(r'(<nav>.*?</nav>)', r'<div class="topr">\1<a class="lang" href="%s" hreflang="%s">%s</a></div>' % (other_href, other_label.lower(), other_label), s, count=1, flags=re.S)
    return s

# ---------- English page: hreflang + FR switch
# EN page is maintained directly

# ---------- French page
fr = src.replace('hreflang="en" class="on">EN','hreflang="en">EN').replace('href="/fr/" hreflang="fr">FR','href="/fr/" hreflang="fr" class="on">FR')
IDEAS_FR = '''const IDEAS={
health:["Courir 5 km","Boire plus d'eau chaque jour pendant un mois","Faire 10 000 pas par jour pendant une semaine","Essayer le yoga","Cuisiner maison 5 soirs par semaine","Me coucher avant 23 h pendant un mois","Essayer un nouveau sport","Faire un défi sportif de 30 jours","Faire un bilan de santé","Me baigner dans l'océan","Faire une nouvelle randonnée","Apprendre 5 nouvelles recettes","Zéro soda pendant un mois","M'étirer chaque matin pendant 2 semaines","Prendre un cours de danse"],
money:["Me constituer une épargne de précaution","Rembourser une dette","Économiser 1 000 €","Commencer à investir","Noter toutes mes dépenses pendant un mois","Demander une augmentation","Mettre à jour mon CV","Lancer un projet perso","Apprendre une nouvelle compétence pro","Lire un livre sur les finances perso","Résilier les abonnements inutiles","Un week-end sans dépenses","Suivre une formation en ligne","Rencontrer 5 nouvelles personnes du métier","Obtenir une certification pro"],
fun:["Visiter un nouveau pays","Partir en road trip le temps d'un week-end","Aller à un concert","Tester un nouveau restaurant chaque mois","Faire du camping","Regarder un lever de soleil","Visiter un musée","Apprendre un jeu de cartes","Faire un pique-nique","Tester un escape game","Visiter un parc national","Prendre une photo par jour pendant un mois","Aller voir un spectacle d'humour","Préparer une surprise pour quelqu'un","Faire un tour en montgolfière"],
growth:["Lire 12 livres","Apprendre 100 mots d'une nouvelle langue","Tenir un journal","Apprendre les bases d'un instrument","Écrire une nouvelle","Prendre un cours de poterie","Apprendre à dessiner","Finir un puzzle de 1 000 pièces","Écouter 10 nouveaux podcasts","Une journée de détox numérique","Méditer pendant 30 jours","Apprendre les bases du code","Faire du bénévolat","Prendre la parole en public","Oser une chose qui me fait peur"],
home:["Appeler ma famille chaque semaine","Désencombrer une pièce","Faire pousser une plante","Un dîner en amoureux chaque mois","Organiser un dîner entre amis","Écrire 5 mots de remerciement","Reprendre contact avec un vieil ami","Faire un album photo","Ranger le dressing","Apprendre une réparation à la maison","Une soirée jeux en famille","Faire mon pain maison","Repeindre une pièce","Envoyer des cartes d'anniversaire","Me faire un nouvel ami"]
};'''
fr = re.sub(r'const IDEAS=\{.*?\n\};', lambda m: IDEAS_FR, fr, count=1, flags=re.S)

JSONLD_FR = '''<script type="application/ld+json">
{"@context":"https://schema.org","@graph":[
{"@type":"WebApplication","name":"Générateur de bingo 2027","inLanguage":"fr","applicationCategory":"LifestyleApplication","operatingSystem":"Any","offers":{"@type":"Offer","price":"0","priceCurrency":"EUR"},"description":"Générateur gratuit pour créer une carte bingo objectifs 2027 à imprimer."},
{"@type":"FAQPage","mainEntity":[
{"@type":"Question","name":"Qu'est-ce qu'un bingo 2027 ?","acceptedAnswer":{"@type":"Answer","text":"Un bingo 2027 est une grille d'objectifs pour l'année. Chaque case contient un objectif : tu l'entoures quand il est atteint et tu essaies de compléter une ligne, une colonne ou une diagonale."}},
{"@type":"Question","name":"Le bingo de l'année, c'est quoi ?","acceptedAnswer":{"@type":"Answer","text":"C'est un autre nom du bingo objectifs. Tu remplis une grille avec ce que tu veux vivre ou réussir en 2027, puis tu entoures chaque case réalisée jusqu'au 31 décembre."}},
{"@type":"Question","name":"Combien d'objectifs mettre sur une carte bingo ?","acceptedAnswer":{"@type":"Answer","text":"Une carte classique 5x5 contient 24 objectifs et une case libre au centre. Si 24, c'est trop, choisis une carte 4x4 (16 objectifs) ou 3x3 (9 objectifs)."}},
{"@type":"Question","name":"Ce générateur est-il gratuit ?","acceptedAnswer":{"@type":"Answer","text":"Oui, sans inscription. Tu peux imprimer la carte ou la télécharger en PNG pour ton fond d'écran ou ton bullet journal."}},
{"@type":"Question","name":"Ma carte est-elle enregistrée ?","acceptedAnswer":{"@type":"Answer","text":"Elle est enregistrée uniquement dans ce navigateur. Utilise le lien de partage pour l'ouvrir sur un autre appareil."}}
]}]}
</script>'''
fr = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: JSONLD_FR, fr, count=1, flags=re.S)

R = [
 ('<html lang="en">', '<html lang="fr">'),
 ('<title>2027 Bingo Card – Free Printable Template &amp; Generator</title>', '<title>Bingo 2027 gratuit : crée ta carte à imprimer (24 objectifs)</title>'),
 ('content="Free 2027 bingo card generator. Add your New Year goals or pick from ready ideas, choose a color, then print it or save it as a PNG. No sign-up."',
  'content="Crée ta carte bingo 2027 (5×5, 4×4 ou 3×3) avec tes objectifs ou nos idées. Imprime-la ou télécharge-la en PNG pour ton fond d\'écran. Gratuit, sans compte."'),
 ('<link rel="canonical" href="https://www.bingocardgo.com/">', '<link rel="canonical" href="https://www.bingocardgo.com/fr/">'),
 ('content="2027 Bingo Card – Free Printable Template"', 'content="Bingo 2027 gratuit : crée ta carte à imprimer (24 objectifs)"'),
 ('content="Turn your 2027 goals into a bingo card. Edit, print or download free."', 'content="Transforme tes objectifs 2027 en carte bingo. Modifie, imprime ou télécharge gratuitement."'),
 ('<meta property="og:type" content="website">', '<meta property="og:type" content="website">\n<meta property="og:locale" content="fr_FR">'),
 ('<a class="logo" href="/"', '<a class="logo" href="/fr/"'),
 ('<h1>2027 Bingo Card Generator &amp; Free Printable Template</h1>', '<h1>Bingo 2027 : crée ta carte bingo objectifs gratuite</h1>'),
 ('<p class="lead">Jot down a few things you\'d love to do in 2027 (or borrow our ideas) and get a free 2027 bingo template to print (US Letter or A4) or save as an image. Then cross off a square each time you do one. No sign-up.</p>',
  '<p class="lead">Note ce que tu as envie de faire en 2027 (ou pioche dans nos idées) et ta carte bingo 2027 est prête. Choisis une couleur, imprime-la ou télécharge-la en image, puis entoure une case à chaque objectif atteint. Gratuit, sans inscription.</p>'),
 ('<nav class="rel" aria-label="More free tools"><span>Also free:</span><a href="/vision-board-maker/">2027 vision board</a><a href="/weekly-planner/">Weekly planner</a><a href="/monthly-budget-template/">Monthly budget</a><a href="/savings-challenge/">52 week savings challenge</a><a href="/wheel-of-life/">Wheel of life</a><a href="/habit-tracker/">Habit tracker</a><a href="/planners/">All printable planners</a></nav>', '<nav class="rel" aria-label="Autres outils gratuits"><span>Aussi gratuit :</span><a href="/fr/vision-board/">Vision board 2027</a><a href="/fr/defi-52-semaines/">Défi 52 semaines</a><a href="/fr/roue-de-la-vie/">Roue de la vie</a><a href="/fr/bingo-nouvel-an/">Bingo du Nouvel An</a><a href="/fr/semainier/">Semainier</a><a href="/fr/planning-de-revision/">Planning de révision</a><a href="/fr/planificateurs/">Tous les plannings</a></nav>'),
 ('<h2>1. Your card</h2>', '<h2>1. Ta carte</h2>'),
 ('<label for="title">Title</label>', '<label for="title">Titre</label>'),
 ('value="My 2027 Bingo"', 'value="Mon bingo 2027"'),
 ('<label for="size">Card size</label>', '<label for="size">Taille de la carte</label>'),
 ('5 × 5 (24 goals + free space)', '5 × 5 (24 objectifs + case libre)'),
 ('4 × 4 (16 goals)', '4 × 4 (16 objectifs)'),
 ('3 × 3 (9 goals)', '3 × 3 (9 objectifs)'),
 ('<label for="goals">Your goals (one per line)</label>', '<label for="goals">Tes objectifs (un par ligne)</label>'),
 ('placeholder="Read 12 books&#10;Run a 5K&#10;Visit a new country"', 'placeholder="Lire 12 livres&#10;Courir 5 km&#10;Visiter un nouveau pays"'),
 ('Empty squares are filled from the idea list below.', 'Les cases vides sont remplies avec les idées ci-dessous.'),
 ('<label for="cat">Fill empty squares with ideas from</label>', '<label for="cat">Remplir les cases vides avec des idées</label>'),
 ('>A mix of everything<', '>Un peu de tout<'),
 ('>Health &amp; fitness<', '>Santé &amp; sport<'),
 ('>Money &amp; career<', '>Argent &amp; carrière<'),
 ('>Fun &amp; travel<', '>Loisirs &amp; voyages<'),
 ('>Learning &amp; growth<', '>Apprendre &amp; grandir<'),
 ('>Home &amp; relationships<', '>Maison &amp; proches<'),
 ('id="make">Make my card<', 'id="make">Créer ma carte<'),
 ('id="shuffle">Shuffle<', 'id="shuffle">Mélanger<'),
 ('id="blank">Blank template<', 'id="blank">Modèle vierge<'),
 ('<h2 style="margin-top:20px">2. Style</h2>', '<h2 style="margin-top:20px">2. Style</h2>'),
 ('Show B I N G O letters (5×5 only)', 'Afficher les lettres B I N G O (5×5 uniquement)'),
 ('<h2 style="margin-top:20px">3. Save</h2>', '<h2 style="margin-top:20px">3. Enregistrer</h2>'),
 ('id="png">Download PNG<', 'id="png">Télécharger en PNG<'),
 ('id="print">Print<', 'id="print">Imprimer<'),
 ('id="share">Copy share link<', 'id="share">Copier le lien<'),
 ('aria-label="Card mode"', 'aria-label="Mode de la carte"'),
 ('>✏️ Edit goals<', '>✏️ Écrire<'),
 ('>✓ Mark done<', '>✓ Cocher<'),
 ('<div class="ttl" id="cardTitle">My 2027 Bingo</div>', '<div class="ttl" id="cardTitle">Mon bingo 2027</div>'),
 ('<div class="sub">Cross off a goal when it\'s done. Get 5 in a row!</div>', '<div class="sub">Entoure un objectif quand il est atteint. Aligne-en 5 !</div>'),
 # SEO sections
 ('<h2>How to make a 2027 bingo card</h2>', '<h2>Comment faire ton bingo 2027</h2>'),
 ('<p>A goal bingo card replaces a long resolution list with a grid. Each square is one goal. When you finish a goal, you circle it. A full row, column or diagonal is a "bingo".</p>',
  '<p>Le bingo objectifs remplace la longue liste de bonnes résolutions par une grille. Chaque case est un objectif. Quand tu en atteins un, tu l\'entoures. Une ligne, une colonne ou une diagonale complète, c\'est un « bingo ».</p>'),
 ('<h3>1. Write 24 goals</h3>', '<h3>1. Écris 24 objectifs</h3>'),
 ('<p>Mix big goals (run a half marathon) with small ones (try a new recipe). Small wins keep you going in February, when most resolutions stop.</p>',
  '<p>Mélange grands objectifs (courir un semi-marathon) et petits (tester une nouvelle recette). Les petites victoires t\'aident à tenir en février, quand la plupart des résolutions s\'arrêtent.</p>'),
 ('<h3>2. Make them specific</h3>', '<h3>2. Sois précis</h3>'),
 ('<p>"Read more" is hard to tick off. "Read 12 books" is not. Each square should be something you can clearly say is done.</p>',
  '<p>« Lire plus », c\'est difficile à cocher. « Lire 12 livres », non. Chaque case doit être un objectif dont tu peux dire clairement qu\'il est atteint.</p>'),
 ('<h3>3. Print it and put it where you\'ll see it</h3>', '<h3>3. Imprime-la et mets-la bien en vue</h3>'),
 ('<p>Print the card or download the PNG as a phone wallpaper. Come back to it at the start of each month and mark what you finished.</p>',
  '<p>Imprime la carte ou télécharge le PNG en fond d\'écran. Reviens-y au début de chaque mois et coche ce que tu as accompli.</p>'),
 ('<h3>4. Make one with friends</h3>', '<h3>4. Fais-le entre amis</h3>'),
 ('<p>Send your share link to friends or family. Everyone makes a card, and you compare bingos at the end of 2027.</p>',
  '<p>Envoie ton lien de partage à tes amis ou ta famille. Chacun crée sa carte, et vous comparez vos bingos fin 2027.</p>'),
 ('<h3>Where can I get a free 2027 bingo template?</h3>', '<h3>Existe-t-il un modèle de bingo 2027 vierge ?</h3>'),
 ('<p>On this page. The card above is a free 2027 bingo template in 5×5, 4×4 or 3×3. Fill it with your own goals or our ideas, or click "Blank template" to print it empty and write your goals by hand. Print it on US Letter or A4, or download it as a PNG. No sign-up.</p>', '<p>Oui. Clique sur « Modèle vierge », choisis une couleur, puis imprime la carte et écris tes objectifs à la main.</p>'),
 ('<h3>What is a 2027 bingo card?</h3>', '<h3>Qu\'est-ce qu\'un bingo 2027 ?</h3>'),
 ('<p>A grid of goals for the year. Each square holds one goal; you cross it off when it\'s done and try to get a full row, column or diagonal.</p>',
  '<p>Une grille d\'objectifs pour l\'année. Chaque case contient un objectif : tu l\'entoures quand il est atteint et tu essaies de compléter une ligne, une colonne ou une diagonale.</p>'),
 ('<h3>How many goals go on a bingo card?</h3>', '<h3>Le bingo de l\'année, c\'est quoi ?</h3>\n<p>C\'est un autre nom du bingo objectifs. Tu remplis une grille avec ce que tu veux vivre ou réussir en 2027, puis tu entoures chaque case réalisée jusqu\'au 31 décembre.</p>\n<h3>Combien d\'objectifs mettre sur une carte bingo ?</h3>'),
 ('<p>A classic 5×5 card holds 24 goals plus a free space in the middle. If 24 feels like too many, use a 4×4 (16 goals) or 3×3 (9 goals) card.</p>',
  '<p>Une carte classique 5×5 contient 24 objectifs et une case libre au centre. Si 24, c\'est trop, choisis une carte 4×4 (16 objectifs) ou 3×3 (9 objectifs).</p>'),
 ('<h3>Is this generator free?</h3>', '<h3>Ce générateur est-il gratuit ?</h3>'),
 ('<p>Yes. There is no sign-up. You can print the card or download it as a PNG.</p>', '<p>Oui, sans inscription. Tu peux imprimer la carte ou la télécharger en PNG.</p>'),
 ('<h3>How do I mark a goal as done?</h3>', '<h3>Comment cocher un objectif atteint ?</h3>'),
 ('<p>Switch to "✓ Mark done" above the card, then tap any square to circle it. The counter shows how many goals you finished and how many bingos you have.</p>',
  '<p>Passe en mode « ✓ Cocher » au-dessus de la carte, puis touche une case pour l\'entourer. Le compteur affiche le nombre d\'objectifs atteints et de bingos.</p>'),
 ('<h3>Is my card saved?</h3>', '<h3>Ma carte est-elle enregistrée ?</h3>'),
 ('<p>It is saved in this browser only. Use "Copy share link" to open the same card on another device.</p>', '<p>Elle est enregistrée uniquement dans ce navigateur. Utilise « Copier le lien » pour l\'ouvrir sur un autre appareil.</p>'),
 # script strings
 ('const GUMROAD_URL = "https://www.creem.io/payment/prod_1aF1XRSPQUw3oqLAdx09gO";', 'const GUMROAD_URL = ""; // pas de pack PDF en français pour l\'instant'),
 ('title:"My 2027 Bingo"', 'title:"Mon bingo 2027"'),
 ('const FREE_MSG="The middle square is your free space. It already counts as done.";', 'const FREE_MSG="La case du milieu est ta case libre : elle compte déjà comme faite.";'),
 ('"Tap a square to type your goal. Done one? Switch to ✓ Mark done."', '"Touche une case pour écrire ton objectif. Objectif atteint ? Passe en mode ✓ Cocher."'),
 ('"Tap a square to circle it. Tap again to undo."', '"Touche une case pour l\'entourer. Touche-la encore pour annuler."'),
 ('`${done} / ${total} done`', '`${done} / ${total} atteints`'),
 ('"🏆 BLACKOUT!"', '"🏆 CARTON PLEIN !"'),
 ('"🎉 BINGO!"', '"🎉 BINGO !"'),
 ('<div class="toast" id="toast">🎉 BINGO!</div>', '<div class="toast" id="toast">🎉 BINGO !</div>'),
 ('localStorage.setItem("bingo2027"', 'localStorage.setItem("bingo2027fr"'),
 ('localStorage.getItem("bingo2027")', 'localStorage.getItem("bingo2027fr")'),
 ('x.fillText("Cross off a goal when it\'s done. Get 5 in a row!",W/2,140)', 'x.fillText("Entoure un objectif quand il est atteint. Aligne-en 5 !",W/2,140)'),
 ('a.download="2027-bingo-card.png"', 'a.download="bingo-2027.png"'),
 ('msg("Blank card ready. Print it and write your goals by hand.")', 'msg("Carte vierge prête. Imprime-la et écris tes objectifs à la main.")'),
 ('msg("Link copied.")', 'msg("Lien copié.")'),
 ('prompt("Copy this link:",u)', 'prompt("Copie ce lien :",u)'),
 ('state.title=e.target.value||"My 2027 Bingo"', 'state.title=e.target.value||"Mon bingo 2027"'),
]
for a, b in R:
    n = fr.count(a)
    assert n == 1, (n, a[:80])
    fr = fr.replace(a, b)
fr = re.sub(r'\n  <div id="buy".*?</a>\n  </div>', "", fr, count=1, flags=re.S)
assert 'id="buy"' not in fr
# free square label
nfree = fr.count('"FREE"')
fr = fr.replace('"FREE"', '"LIBRE"')
# toast text in markup handled; check no leftovers of key English UI words
left = [w for w in ["Make my card", "Your goals", "Download PNG", "Copy share link", "Mark done", "Edit goals", "Want more?", "How to make"] if w in fr]
assert not left, left
import os
os.makedirs(f"{root}/fr", exist_ok=True)
open(f"{root}/fr/index.html", "w", encoding="utf-8").write(fr)
print("ok, FREE replaced:", nfree)
