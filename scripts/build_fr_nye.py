"""Build /fr/bingo-nouvel-an/ from /new-years-eve-bingo/, and add hreflang + the
EN/FR switch to both pages. Idempotent. Run before bingo_play.py and site_chrome.py:

    python3 scripts/build_fr_nye.py .
"""
import os, re, sys

root = sys.argv[1] if len(sys.argv) > 1 else "."
EN_P = os.path.join(root, "new-years-eve-bingo/index.html")
FR_P = os.path.join(root, "fr/bingo-nouvel-an/index.html")
SITE = "https://www.bingocardgo.com"
EN_URL, FR_URL = "/new-years-eve-bingo/", "/fr/bingo-nouvel-an/"

HREFLANG = (f'<link rel="alternate" hreflang="en" href="{SITE}{EN_URL}">\n'
            f'<link rel="alternate" hreflang="fr" href="{SITE}{FR_URL}">\n'
            f'<link rel="alternate" hreflang="x-default" href="{SITE}{EN_URL}">\n')
LANG_CSS = ('<style id="lang-css">.topr{display:flex;align-items:center}'
            '.langs{display:flex;gap:2px;margin-left:16px;border:1.5px solid #d6dde6;border-radius:999px;padding:3px}'
            '.langs a{font-family:"Fredoka",sans-serif;font-weight:600;font-size:13px;text-decoration:none;color:#5b6672;border-radius:999px;padding:3px 9px}'
            '.langs a.on{background:#1f3a5f;color:#fff}</style>\n')


def langs(on):
    a = lambda h, l: f'<a href="{h}" hreflang="{l}"' + (' class="on"' if l == on else "") + f'>{l.upper()}</a>'
    return '<div class="langs">' + a(EN_URL, "en") + a(FR_URL, "fr") + "</div>"


def switch(s, on):
    """hreflang links, EN/FR pills in the header (idempotent)."""
    s = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\n', "", s)
    s = s.replace('<link rel="icon"', HREFLANG + '<link rel="icon"', 1)
    s = re.sub(r'<style id="lang-css">.*?</style>\n', "", s, flags=re.S)
    s = s.replace("</head>", LANG_CSS + "</head>", 1)
    s = re.sub(r'<div class="langs">.*?</div>', "", s, flags=re.S)
    if '<div class="topr">' not in s:
        s = re.sub(r"(<nav>.*?</nav>)", r'<div class="topr">\1</div>', s, count=1, flags=re.S)
    s = re.sub(r'(<div class="topr"><nav>.*?</nav>)', lambda m: m.group(1) + langs(on), s, count=1, flags=re.S)
    return s


en = open(EN_P, encoding="utf-8").read()
en = switch(en, "en")
open(EN_P, "w", encoding="utf-8").write(en)

# ------------------------------------------------------------------ French copy
FAMILY = ["Le compte à rebours démarre trop tôt", "Quelqu'un bâille avant 22 h", "Les vœux du président à la télé", "Un chapeau de fête sur la tête",
          "Quelqu'un dit « À l'année prochaine ! »", "Toast au jus pétillant", "Quelqu'un partage une bonne résolution", "Un jeu de société sort du placard",
          "Selfie de groupe", "Des confettis par terre", "Les enfants encore debout à minuit", "Quelqu'un regarde l'heure", "Le bol de chips est vide",
          "Quelqu'un danse", "Un cotillon éclate", "Quelqu'un s'endort sur le canapé", "Bisous à minuit", "Quelqu'un chante faux",
          "Le chat se cache à cause du bruit", "Quelqu'un porte des paillettes", "Appel à la famille", "Quelqu'un a le hoquet",
          "Quelqu'un dit « 2026 est passée si vite »", "Une part de bûche", "Un verre renversé", "Un serpentin lancé", "Quelqu'un est en pyjama",
          "La tour Eiffel à la télé", "Quelqu'un se trompe d'année", "Appel vidéo avec les grands-parents", "Quelqu'un mange le dernier chocolat",
          "Un vœu pour 2027", "Quelqu'un raconte son meilleur moment de 2026", "La chanson de l'année passe", "Fou rire général", "Feux d'artifice dehors",
          "Quelqu'un triche aux cartes", "Chocolat chaud pour tout le monde", "Quelqu'un écrit un objectif", "Quelqu'un oublie un prénom",
          "Un serre-tête 2027", "« Bonne année ! » dit trop tôt", "Quelqu'un fait une sieste", "Quelqu'un joue aux jeux vidéo", "Une blague de tonton"]
PARTY = ["Le compte à rebours démarre trop tôt", "Un bouchon de champagne saute", "Quelqu'un dit « Nouvelle année, nouveau moi »", "Bisou sous le gui",
         "Selfie de groupe", "Quelqu'un perd une chaussure", "Des confettis dans un verre", "Quelqu'un verse une larme de joie", "Quelqu'un porte des paillettes",
         "Battle de danse", "Quelqu'un écrit à son ex", "Quelqu'un s'endort avant minuit", "Quelqu'un chante faux", "Un verre renversé",
         "Quelqu'un fait un discours", "Un cotillon éclate", "Quelqu'un arrive en retard", "Quelqu'un part tôt", "Quelqu'un regarde ses stories Instagram",
         "Un serre-tête 2027", "Une résolution très ambitieuse", "Une résolution déjà oubliée", "Feux d'artifice dehors", "Quelqu'un appelle sa mère",
         "Quelqu'un enlève ses chaussures", "Une chenille démarre", "Quelqu'un monopolise la playlist", "Quelqu'un dit « 2026 est passée si vite »",
         "Commande de nourriture à 1 h du matin", "Quelqu'un rate minuit", "Quelqu'un fait la bise à un inconnu", "Photo de groupe avec des cierges magiques",
         "Quelqu'un oublie un prénom", "Quelqu'un parle de son ex", "Quelqu'un a le hoquet", "Quelqu'un dit « Cette année, c'est la mienne »",
         "Des paillettes partout", "Un chapeau de fête sur la tête", "Quelqu'un trinque deux fois", "Les vœux du président à la télé", "Karaoké",
         "« Bonne année ! » dit trop tôt", "Quelqu'un fait un vœu", "Quelqu'un danse sur une chaise", "Des huîtres sur la table"]
assert len(set(FAMILY)) == len(FAMILY) == 45 and len(set(PARTY)) == len(PARTY) == 45


def js_list(a):
    return "[" + ",".join('"' + x.replace('"', '\\"') + '"' for x in a) + "]"


fr = re.sub(r"<!--more-->.*?<!--/more-->\n?|<!--mfaq-->.*?<!--/mfaq-->", "", en, flags=re.S)  # page_more.py adds the French ones
for tag in ("bp-css", "bp-js", "bp-init"):
    fr = re.sub(rf'<(style|script) id="{tag}">.*?</\1>\n?', "", fr, flags=re.S)
fr = switch(fr, "fr")
fr = re.sub(r"family:\[.*?\],\nparty:\[.*?\]\n", "family:" + js_list(FAMILY) + ",\nparty:" + js_list(PARTY) + "\n", fr, count=1, flags=re.S)

TITLE = "Bingo Nouvel An : cartes gratuites à imprimer (réveillon)"
DESC = ("Cartes bingo du Nouvel An gratuites pour le réveillon, en famille ou entre amis. "
        "Crée jusqu'à 30 cartes différentes, 2 par page. Sans inscription.")
assert len(TITLE) <= 60 and len(DESC) <= 155, (len(TITLE), len(DESC))

R = [
 ('<html lang="en">', '<html lang="fr">'),
 ("<title>New Year's Eve Bingo Cards – Free Printable Generator (Family &amp; Party)</title>", f"<title>{TITLE}</title>"),
 ('content="Free New Year\'s Eve bingo cards for family or party games. Make up to 30 different cards, then print 2 per page or download them. No sign-up."', f'content="{DESC}"'),
 (f'<link rel="canonical" href="{SITE}{EN_URL}">', f'<link rel="canonical" href="{SITE}{FR_URL}">'),
 ('content="New Year\'s Eve Bingo – Free Printable Cards"', f'content="{TITLE}"'),
 ('content="Make up to 30 different New Year\'s Eve bingo cards for your party and print them free."',
  'content="Crée jusqu\'à 30 cartes bingo du Nouvel An différentes pour ton réveillon et imprime-les gratuitement."'),
 ('<meta property="og:type" content="website">', '<meta property="og:type" content="website">\n<meta property="og:locale" content="fr_FR">'),
 ('{"@type":"WebApplication","name":"New Year\'s Eve Bingo Card Generator","applicationCategory":"GameApplication","operatingSystem":"Any","offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"description":"Free generator for printable New Year\'s Eve bingo cards with Family and Party prompts."}',
  '{"@type":"WebApplication","name":"Générateur de bingo du Nouvel An","inLanguage":"fr","applicationCategory":"GameApplication","operatingSystem":"Any","offers":{"@type":"Offer","price":"0","priceCurrency":"EUR"},"description":"Générateur gratuit de cartes bingo du Nouvel An à imprimer, avec des cases Famille et Soirée."}'),
 ('{"@type":"Question","name":"How do you play New Year\'s Eve bingo?","acceptedAnswer":{"@type":"Answer","text":"Give every guest a different card and a pen. When something on the card happens during the evening, they cross it off. The first person with a full row, column or diagonal shouts BINGO and wins."}}',
  '{"@type":"Question","name":"Comment jouer au bingo du Nouvel An ?","acceptedAnswer":{"@type":"Answer","text":"Donne à chaque invité une carte différente et un stylo. Quand une chose de sa carte arrive pendant la soirée, il la coche. Le premier qui complète une ligne, une colonne ou une diagonale crie BINGO et gagne."}}'),
 ('{"@type":"Question","name":"Is every card different?","acceptedAnswer":{"@type":"Answer","text":"Yes. Each card uses a different mix and order of prompts, so guests won\'t get a bingo at the same moment."}}',
  '{"@type":"Question","name":"Toutes les cartes sont-elles différentes ?","acceptedAnswer":{"@type":"Answer","text":"Oui. Chaque carte mélange les cases autrement, donc les invités ne font pas bingo au même moment."}}'),
 ('{"@type":"Question","name":"Is it suitable for kids?","acceptedAnswer":{"@type":"Answer","text":"Choose the Family set. Its prompts are about countdowns, snacks, games and resolutions, so the whole family can play."}}',
  '{"@type":"Question","name":"Les enfants peuvent-ils jouer ?","acceptedAnswer":{"@type":"Answer","text":"Choisis les cases Famille : compte à rebours, grignotage, jeux et bonnes résolutions. Toute la famille peut jouer."}}'),
 ('{"@type":"Question","name":"Is it free?","acceptedAnswer":{"@type":"Answer","text":"Yes. No sign-up. Print as many cards as you need."}}',
  '{"@type":"Question","name":"Est-ce gratuit ?","acceptedAnswer":{"@type":"Answer","text":"Oui, sans inscription. Imprime autant de cartes que tu veux."}}'),
 ('aria-label="bingocardgo home"', 'aria-label="Accueil bingocardgo"'),
 ('href="/" aria-label="Accueil bingocardgo"', 'href="/fr/" aria-label="Accueil bingocardgo"'),
 ("<h1>New Year's Eve Bingo Cards (Free &amp; Printable)</h1>", "<h1>Bingo du Nouvel An : cartes gratuites à imprimer</h1>"),
 ('<p class="lead">Give every guest a different bingo card. When something on their card happens during the night, they cross it off. First full row wins. Pick Family or Party prompts, make up to 30 different cards, then print them 2 per page. Free, no sign-up.</p>',
  '<p class="lead">Donne une carte différente à chaque invité. Quand une chose de sa carte arrive pendant la soirée, il la coche. La première ligne complète gagne. Choisis les cases Famille ou Soirée, crée jusqu\'à 30 cartes différentes, puis imprime-les 2 par page. Gratuit, sans inscription.</p>'),
 ('<h2>1. Your cards</h2>', '<h2>1. Tes cartes</h2>'),
 ('<label for="theme">Prompts</label>', '<label for="theme">Cases</label>'),
 ('<option value="family">Family (all ages)</option><option value="party">Party (friends)</option>', '<option value="family">Famille (tous âges)</option><option value="party">Soirée (entre amis)</option>'),
 ('<label for="own">Your own squares (optional, one per line)</label>', '<label for="own">Tes propres cases (facultatif, une par ligne)</label>'),
 ('placeholder="Grandpa dances&#10;Someone mentions the snow"', 'placeholder="Papy danse&#10;Quelqu\'un parle de la neige"'),
 ('<input type="checkbox" id="onlyOwn" style="width:auto"> Only use my squares', '<input type="checkbox" id="onlyOwn" style="width:auto"> Utiliser seulement mes cases'),
 ('<label for="count">How many guests?</label>', '<label for="count">Combien d\'invités ?</label>'),
 ('<div class="hint">Every card gets a different mix of prompts.</div>', '<div class="hint">Chaque carte reçoit un mélange de cases différent.</div>'),
 ('<label for="size">Card size</label>', '<label for="size">Taille de la carte</label>'),
 ('<option value="5">5 × 5 (classic)</option><option value="4">4 × 4 (shorter game)</option>', '<option value="5">5 × 5 (classique)</option><option value="4">4 × 4 (partie plus courte)</option>'),
 ('<label for="title">Title on the cards</label>', '<label for="title">Titre sur les cartes</label>'),
 ('value="New Year\'s Eve Bingo"', 'value="Bingo du Nouvel An"'),
 ('<button class="btn primary" id="make">Make cards</button>', '<button class="btn primary" id="make">Créer les cartes</button>'),
 ('<h2 style="margin-top:20px">2. Print or save</h2>', '<h2 style="margin-top:20px">2. Imprimer ou enregistrer</h2>'),
 ('<button class="btn primary" id="print">Print all (2 per page)</button><button class="btn" id="png">Download this card (PNG)</button>',
  '<button class="btn primary" id="print">Tout imprimer (2 par page)</button><button class="btn" id="png">Télécharger cette carte (PNG)</button>'),
 ('aria-label="Previous card"', 'aria-label="Carte précédente"'),
 ('aria-label="Next card"', 'aria-label="Carte suivante"'),
 ('<h2>How to play New Year\'s Eve bingo</h2>', '<h2>Comment jouer au bingo du Nouvel An</h2>'),
 ('<p>Print one card per guest and hand out pens before the countdown starts. Through the evening, everyone watches for the things on their card: someone starting the countdown too early, a toast to the new year, confetti on the floor. When it happens, they cross off the square. The middle square is free.</p>',
  '<p>Imprime une carte par invité et distribue des stylos avant le compte à rebours. Pendant la soirée, chacun guette ce qui est écrit sur sa carte : quelqu\'un qui lance le compte à rebours trop tôt, un toast à la nouvelle année, des confettis par terre. Quand ça arrive, on coche la case. La case du milieu est libre.</p>'),
 ('<p>The first person with a full row, column or diagonal shouts "Bingo!" and wins. Keep playing for a second line or a full card if the night is still young.</p>',
  '<p>Le premier qui complète une ligne, une colonne ou une diagonale crie « Bingo ! » et gagne. Si la nuit est encore jeune, continuez pour une deuxième ligne ou un carton plein.</p>'),
 ('<h3>Small prize ideas</h3>', '<h3>Idées de petits lots</h3>'),
 ('<p>Party poppers, a mini bottle of sparkling juice, a chocolate bar, a funny 2027 calendar, or the right to choose the next song.</p>',
  '<p>Des cotillons, une mini-bouteille de jus pétillant, une tablette de chocolat, un calendrier 2027 rigolo, ou le droit de choisir la prochaine chanson.</p>'),
 ('<h3>Family or Party?</h3>', '<h3>Famille ou Soirée ?</h3>'),
 ('<p>The Family set is about countdowns, snacks, games and resolutions, so kids can play too. The Party set has more grown-up moments for a night out with friends, but it stays friendly.</p>',
  '<p>Les cases Famille parlent de compte à rebours, de grignotage, de jeux et de bonnes résolutions : les enfants peuvent jouer aussi. Les cases Soirée visent les moments d\'un réveillon entre amis, tout en restant bon enfant.</p>'),
 ('<p>Planning your own year next? Make a <a href="/">2027 goal bingo card</a> or a <a href="/vision-board-maker/">vision board</a>.</p>',
  '<p>Et pour ta propre année ? Crée ta <a href="/fr/">carte bingo objectifs 2027</a> ou ton <a href="/fr/vision-board/">vision board</a>.</p>'),
 ('<h3>Is every card different?</h3>', '<h3>Toutes les cartes sont-elles différentes ?</h3>'),
 ('<p>Yes. Each card uses a different mix and order of prompts, so guests won\'t all get bingo at the same moment.</p>',
  '<p>Oui. Chaque carte mélange les cases autrement, donc les invités ne font pas tous bingo au même moment.</p>'),
 ('<h3>Can I print on Letter or A4?</h3>', '<h3>Je peux imprimer en A4 ?</h3>'),
 ('<p>Both work. Each page holds two cards. In the print window, choose your paper size and keep the scale at 100%.</p>',
  '<p>Oui, en A4 comme en US Letter. Chaque page contient deux cartes. Dans la fenêtre d\'impression, choisis ton format de papier et garde l\'échelle à 100 %.</p>'),
 ('<h3>Can kids play?</h3>', '<h3>Les enfants peuvent-ils jouer ?</h3>'),
 ('<p>Yes. Choose the Family set.</p>', '<p>Oui. Choisis les cases Famille.</p>'),
 ('<h3>Is it free?</h3>', '<h3>Est-ce gratuit ?</h3>'),
 ('<p>Yes. No sign-up. Print as many cards as you need.</p>', '<p>Oui, sans inscription. Imprime autant de cartes que tu veux.</p>'),
 # script
 ('x&&x.toUpperCase()!=="FREE"', 'x&&x.toUpperCase()!=="FREE"&&x.toUpperCase()!=="LIBRE"'),
 ('$("msg").textContent=P.length<need?`Add ${need-P.length} more square${need-P.length>1?"s":""}, or fill the empty ones with "Edit text".`:"";',
  '$("msg").textContent=P.length<need?`Ajoute encore ${need-P.length} case${need-P.length>1?"s":""}, ou remplis les cases vides avec « Modifier le texte ».`:"";'),
 ('const t=($("title").value||"New Year\'s Eve Bingo")', 'const t=($("title").value||"Bingo du Nouvel An")'),
 ('`<div class="cell free">FREE</div>`', '`<div class="cell free">LIBRE</div>`'),
 ('<p class="no">Card ${i+1} of ${total} · Cross it off when it happens. First full line wins!</p>',
  '<p class="no">Carte ${i+1} sur ${total} · Coche quand ça arrive. La première ligne complète gagne !</p>'),
 ('$("pos").textContent=`Card ${cur+1} / ${cards.length}`', '$("pos").textContent=`Carte ${cur+1} / ${cards.length}`'),
 ('x.fillText($("title").value||"New Year\'s Eve Bingo",W/2,90)', 'x.fillText($("title").value||"Bingo du Nouvel An",W/2,90)'),
 ('x.fillText("Cross it off when it happens. First full line wins!",W/2,150)', 'x.fillText("Coche quand ça arrive. La première ligne complète gagne !",W/2,150)'),
 ('let L=wrap(x,t,cell-22);', 'const tx=free?"LIBRE":t;let L=wrap(x,tx,cell-22);'),
 ('L=wrap(x,t,cell-22)}', 'L=wrap(x,tx,cell-22)}'),
 ('a.download="new-years-eve-bingo-card-"+(cur+1)+".png"', 'a.download="bingo-nouvel-an-carte-"+(cur+1)+".png"'),
 ('localStorage.setItem("nye-bingo"', 'localStorage.setItem("nye-bingo-fr"'),
 ('localStorage.getItem("nye-bingo")', 'localStorage.getItem("nye-bingo-fr")'),
]
for a, b in R:
    n = fr.count(a)
    assert n == 1, (n, a[:90])
    fr = fr.replace(a, b)
left = [w for w in ["Make cards", "Your own squares", "How many guests", "Print all", "Cross it off", "Only use my squares", "Small prize", "New Year's Eve Bingo"] if w in fr]
assert not left, left
os.makedirs(os.path.dirname(FR_P), exist_ok=True)
open(FR_P, "w", encoding="utf-8").write(fr)
print("ok", FR_P)
