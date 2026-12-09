"""Build the vision board maker pages (EN / FR / JA) from one template.

    python3 scripts/build_vision_board.py .

Writes vision-board-maker/index.html, fr/vision-board/index.html, ja/vision-board/index.html.
"""
import json, os, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
SITE = "https://www.bingocardgo.com"
PATHS = {"en": "/vision-board-maker/", "fr": "/fr/vision-board/", "ja": "/ja/vision-board/"}

LOGO = '<svg viewBox="0 0 64 64" xmlns="http://www.w3.org/2000/svg"><rect width="64" height="64" rx="16" fill="#1f3a5f"/><g fill="#ffffff" fill-opacity=".9"><rect x="12" y="12" width="11" height="11" rx="3"/><rect x="26.5" y="12" width="11" height="11" rx="3"/><rect x="41" y="12" width="11" height="11" rx="3"/><rect x="12" y="26.5" width="11" height="11" rx="3"/><rect x="41" y="26.5" width="11" height="11" rx="3"/><rect x="12" y="41" width="11" height="11" rx="3"/><rect x="26.5" y="41" width="11" height="11" rx="3"/><rect x="41" y="41" width="11" height="11" rx="3"/></g><circle cx="32" cy="32" r="7" fill="#f2b544"/></svg>'

ANALYTICS_TOP = '''<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-K22ZLTQ5"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
</script>'''
ANALYTICS_END = '''<script defer src="https://www.pvuv.ai/f.js"
        data-site="TRjdgaAN"
        data-api="https://in.pvuv.ai"></script>
<!-- Clarity tracking code for https://bingocardgo.com/ -->
<script>
    (function(c,l,a,r,i,t,y){
        c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};
        t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i+"?ref=bwt";
        y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);
    })(window, document, "clarity", "script", "zpsslwgmyq");
</script>'''

# Layout: 3 columns x 4 rows under the title. kind: p = photo slot, w = word tile.
TEMPLATES = {
 "goal":      {"pal": 0, "tiles": [("p",0,0,2,2,"health"),("w",2,0,1,1,"grow"),("p",2,1,1,2,"travel"),("p",0,2,1,1,"home"),("w",1,2,1,1,"yes"),("p",0,3,1,1,"love"),("p",1,3,2,1,"career")]},
 "career":    {"pal": 3, "tiles": [("w",0,0,3,1,"q_career"),("p",0,1,2,2,"career"),("p",2,1,1,1,"learning"),("w",2,2,1,1,"focus"),("p",0,3,1,1,"money"),("p",1,3,1,1,"team"),("p",2,3,1,1,"balance")]},
 "travel":    {"pal": 1, "tiles": [("p",0,0,3,2,"dream_trip"),("p",0,2,1,1,"sea"),("w",1,2,1,1,"explore"),("p",2,2,1,2,"mountains"),("p",0,3,1,1,"food"),("p",1,3,1,1,"city")]},
 "aesthetic": {"pal": 2, "tiles": [("w",0,0,1,1,"calm"),("p",1,0,2,2,"self"),("p",0,1,1,2,"morning"),("w",1,2,2,1,"q_soft"),("p",0,3,1,1,"books"),("p",1,3,1,1,"flowers"),("w",2,3,1,1,"year")]},
}
PALETTES = [
 {"bg":"#F6F1EA","tiles":["#E9DCCB","#D9C3A5","#C9A27E","#EFE6DA"],"word":"#3B302A","wordInk":"#F6F1EA","ink":"#3B302A"},
 {"bg":"#F1F4EE","tiles":["#DCE5D5","#B9CBB0","#8FAF93","#E8EFE3"],"word":"#2F4A3B","wordInk":"#F1F4EE","ink":"#2F4A3B"},
 {"bg":"#FBF1EF","tiles":["#F3D9D4","#E8B9B0","#D4A3A3","#F8E8E4"],"word":"#7B3F4A","wordInk":"#FBF1EF","ink":"#6B2F3A"},
 {"bg":"#1F2A3A","tiles":["#2C3B52","#3D506D","#4A5F80","#33445E"],"word":"#C9A24B","wordInk":"#1F2A3A","ink":"#F5EFE3"},
]

L = {}
L["en"] = {
 "lang": "en", "locale": "en_US", "dir": "",
 "title": "2027 Vision Board Maker – Free, No Sign-up (Phone Wallpaper &amp; Print)",
 "desc": "Make your 2027 vision board in minutes. Free online vision board maker: pick a template, add your own photos and words, then download a phone wallpaper or print it on A4. No sign-up.",
 "og_title": "2027 Vision Board Maker – Free", "og_desc": "Pick a template, add your photos and words, download a phone wallpaper or print. Free, no sign-up.",
 "fonts": "family=Fredoka:wght@500;600&family=Nunito:wght@400;600;700&family=Playfair+Display:ital,wght@0,600;1,500&display=swap",
 "ui_font": '"Nunito",system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif', "head_font": '"Fredoka",sans-serif',
 "board_font": "'Playfair Display',Georgia,serif", "board_italic": True,
 "logo_href": "/", "nav": [("/", "Goal bingo"), ("/new-years-eve-bingo/", "NYE bingo"), ("/vision-board-maker/", "Vision board")],
 "h1": "2027 Vision Board Maker (Free)",
 "lead": 'Pick a template, add your own photos and a few words, and download your 2027 vision board as a phone wallpaper or print it on A4. Free, no sign-up. Prefer a checklist? Try the <a href="/">2027 goal bingo card</a>.',
 "s_tpl": "1. Template", "s_style": "2. Style", "s_save": "3. Save",
 "tpl_names": {"goal": "Goals", "career": "Career", "travel": "Travel", "aesthetic": "Aesthetic"},
 "pal_names": ["Sand", "Sage", "Blush", "Night"],
 "size_phone": "Phone wallpaper", "size_a4": "A4 print", "board_title": "Board title", "default_title": "My 2027 Vision",
 "btn_png": "Download PNG", "btn_print": "Print A4", "btn_reset": "Start over",
 "edit_hint": "Tap a tile on the board to change its photo or words.",
 "tile": "Tile", "photo_tile": "Photo tile", "word_tile": "Word tile",
 "add_photo": "Add photo", "change_photo": "Change photo", "remove_photo": "Remove photo", "text_label": "Words on this tile",
 "tap_add": "+ photo", "confirm_reset": "Start over with an empty board?",
 "msg_saved_local": "Your photos stay in this browser. Nothing is uploaded.",
 "msg_full": "Browser storage is full, so photos won't be kept after you close this page. Download your board before leaving.",
 "msg_photo_err": "That file couldn't be opened. Try a JPG or PNG photo.",
 "file_prefix": "vision-board-2027",
 "labels": {"health":"Health","grow":"Grow","travel":"Travel","home":"Home","yes":"Say yes","love":"Love","career":"Career",
   "q_career":"Build work I'm proud of","learning":"Learn","focus":"Focus","money":"Money","team":"People","balance":"Balance",
   "dream_trip":"Dream trip","sea":"Sea","explore":"Explore","mountains":"Mountains","food":"Food","city":"New city",
   "calm":"Calm","self":"Me","morning":"Slow mornings","q_soft":"Slow down, glow up","books":"Books","flowers":"Flowers","year":"2027"},
 "seo": '''
<section class="seo" id="what">
<h2>What is a vision board?</h2>
<p>A vision board is a collage of pictures and words that shows what you want your year to look like. Instead of a list of resolutions, you get one page you actually like looking at. Put it on your phone's lock screen or on the wall and you see your goals every day.</p>
</section>
<section class="seo" id="how">
<h2>How to make a 2027 vision board</h2>
<h3>1. Pick a template</h3>
<p>Start from Goals, Career, Travel or Aesthetic. Each template mixes photo tiles with word tiles, so the board looks good even before you add anything.</p>
<h3>2. Add your own photos</h3>
<p>Tap a photo tile and choose a picture from your phone or computer: a place you want to visit, a habit you want to build, people you want to spend more time with. Your photos are processed in your browser and never uploaded.</p>
<h3>3. Change the words</h3>
<p>Short words work best: "Calm", "Explore", "Say yes". Use the word tiles for the feeling you want 2027 to have.</p>
<h3>4. Download or print</h3>
<p>Choose "Phone wallpaper" for a 1080×1920 image you can set as your lock screen, or "A4 print" for a page to hang on the wall.</p>
</section>
<section class="seo" id="ideas">
<h2>2027 vision board ideas</h2>
<p>Not sure what to put on your board? Pick a few areas and find one photo for each: health and movement, a trip you want to take, your home, career or study, money and saving, friends and family, a new skill, rest and self-care. Then add two or three words that describe how you want to feel. If you prefer goals you can tick off, make a <a href="/">2027 bingo card</a> as well.</p>
</section>
<section class="seo" id="faq">
<h2>FAQ</h2>
<h3>Is this vision board maker free?</h3>
<p>Yes. There is no sign-up and no watermark on the board. Download as many versions as you like.</p>
<h3>Are my photos uploaded anywhere?</h3>
<p>No. Photos are resized and kept in your browser only. Nothing is sent to a server.</p>
<h3>What size is the phone wallpaper?</h3>
<p>1080 × 1920 pixels, which fits most phones. The A4 version is sized for printing at home.</p>
<h3>Can I make a vision board without photos?</h3>
<p>Yes. Empty photo tiles show a soft color block with a word, so a board with words only still looks finished.</p>
</section>''',
 "faq": [("Is this vision board maker free?","Yes. There is no sign-up and no watermark on the board."),
         ("Are my photos uploaded anywhere?","No. Photos are resized and kept in your browser only. Nothing is sent to a server."),
         ("What size is the phone wallpaper?","1080 × 1920 pixels, which fits most phones. The A4 version is sized for printing."),
         ("Can I make a vision board without photos?","Yes. Empty photo tiles show a soft color block with a word.")],
 "app_name": "2027 Vision Board Maker", "app_desc": "Free online vision board maker with templates, phone wallpaper and A4 print export.",
 "footer": '© bingocardgo.com · <a href="/">2027 Bingo Card Generator</a> · 2027 Vision Board Maker · <a href="/about/">About</a> · <a href="/privacy/">Privacy</a>',
}
L["fr"] = dict(L["en"])
L["fr"].update({
 "lang": "fr", "locale": "fr_FR",
 "title": "Vision board 2027 – Crée ton vision board en ligne (gratuit)",
 "desc": "Crée ton vision board 2027 en quelques minutes. Choisis un modèle, ajoute tes photos et tes mots, puis télécharge un fond d'écran pour ton téléphone ou imprime-le en A4. Gratuit, sans inscription.",
 "og_title": "Vision board 2027 – gratuit, en ligne", "og_desc": "Choisis un modèle, ajoute tes photos et tes mots, télécharge un fond d'écran ou imprime. Gratuit.",
 "logo_href": "/fr/", "nav": [("/fr/", "Bingo objectifs"), ("/fr/vision-board/", "Vision board")],
 "h1": "Vision board 2027 : crée le tien en ligne (gratuit)",
 "lead": 'Choisis un modèle, ajoute tes propres photos et quelques mots, puis télécharge ton vision board 2027 en fond d\'écran ou imprime-le en A4. Gratuit, sans inscription. Tu préfères une liste à cocher ? Essaie le <a href="/fr/">bingo 2027</a>.',
 "s_tpl": "1. Modèle", "s_style": "2. Style", "s_save": "3. Enregistrer",
 "tpl_names": {"goal": "Objectifs", "career": "Carrière", "travel": "Voyage", "aesthetic": "Esthétique"},
 "pal_names": ["Sable", "Sauge", "Rose poudré", "Nuit"],
 "size_phone": "Fond d'écran", "size_a4": "Impression A4", "board_title": "Titre", "default_title": "Mon année 2027",
 "btn_png": "Télécharger en PNG", "btn_print": "Imprimer en A4", "btn_reset": "Recommencer",
 "edit_hint": "Touche une case du tableau pour changer sa photo ou ses mots.",
 "tile": "Case", "photo_tile": "Case photo", "word_tile": "Case texte",
 "add_photo": "Ajouter une photo", "change_photo": "Changer la photo", "remove_photo": "Retirer la photo", "text_label": "Texte de la case",
 "tap_add": "+ photo", "confirm_reset": "Recommencer avec un tableau vide ?",
 "msg_saved_local": "Tes photos restent dans ce navigateur. Rien n'est envoyé.",
 "msg_full": "Le stockage du navigateur est plein : les photos ne seront pas gardées après fermeture. Télécharge ton tableau avant de partir.",
 "msg_photo_err": "Impossible d'ouvrir ce fichier. Essaie une photo JPG ou PNG.",
 "file_prefix": "vision-board-2027",
 "labels": {"health":"Santé","grow":"Grandir","travel":"Voyage","home":"Maison","yes":"Dire oui","love":"Amour","career":"Carrière",
   "q_career":"Un travail dont je suis fier","learning":"Apprendre","focus":"Focus","money":"Argent","team":"Les autres","balance":"Équilibre",
   "dream_trip":"Voyage rêvé","sea":"La mer","explore":"Explorer","mountains":"Montagne","food":"Cuisine","city":"Nouvelle ville",
   "calm":"Calme","self":"Moi","morning":"Matins lents","q_soft":"Ralentir et rayonner","books":"Lire","flowers":"Fleurs","year":"2027"},
 "seo": '''
<section class="seo" id="what">
<h2>Qu'est-ce qu'un vision board ?</h2>
<p>Un vision board (ou tableau de vision) est un collage d'images et de mots qui montre à quoi tu veux que ton année ressemble. Au lieu d'une liste de bonnes résolutions, tu as une seule page agréable à regarder. Mets-la en fond d'écran ou au mur, et tu vois tes objectifs chaque jour.</p>
</section>
<section class="seo" id="how">
<h2>Comment faire ton vision board 2027</h2>
<h3>1. Choisis un modèle</h3>
<p>Pars d'Objectifs, Carrière, Voyage ou Esthétique. Chaque modèle mélange cases photo et cases texte, donc le tableau est joli même avant d'ajouter quoi que ce soit.</p>
<h3>2. Ajoute tes photos</h3>
<p>Touche une case photo et choisis une image : un endroit où tu veux aller, une habitude à prendre, des proches à voir plus souvent. Tes photos sont traitées dans ton navigateur et ne sont jamais envoyées.</p>
<h3>3. Change les mots</h3>
<p>Les mots courts marchent le mieux : « Calme », « Explorer », « Dire oui ». Utilise les cases texte pour l'énergie que tu veux donner à 2027.</p>
<h3>4. Télécharge ou imprime</h3>
<p>Choisis « Fond d'écran » pour une image 1080×1920 à mettre sur ton écran de verrouillage, ou « Impression A4 » pour l'afficher au mur.</p>
</section>
<section class="seo" id="faq">
<h2>FAQ</h2>
<h3>Ce créateur de vision board est-il gratuit ?</h3>
<p>Oui, sans inscription et sans filigrane sur le tableau.</p>
<h3>Mes photos sont-elles envoyées quelque part ?</h3>
<p>Non. Les photos sont redimensionnées et gardées uniquement dans ton navigateur.</p>
<h3>Quelle est la taille du fond d'écran ?</h3>
<p>1080 × 1920 pixels, adapté à la plupart des téléphones. La version A4 est prévue pour l'impression.</p>
<h3>Peut-on faire un vision board sans photos ?</h3>
<p>Oui. Les cases photo vides affichent un aplat de couleur avec un mot : un tableau avec seulement des mots reste joli. Pour des objectifs à cocher, essaie aussi le <a href="/fr/">bingo 2027</a>.</p>
</section>''',
 "faq": [("Ce créateur de vision board est-il gratuit ?","Oui, sans inscription et sans filigrane sur le tableau."),
         ("Mes photos sont-elles envoyées quelque part ?","Non. Les photos sont redimensionnées et gardées uniquement dans ton navigateur."),
         ("Quelle est la taille du fond d'écran ?","1080 × 1920 pixels, adapté à la plupart des téléphones."),
         ("Peut-on faire un vision board sans photos ?","Oui. Les cases photo vides affichent un aplat de couleur avec un mot.")],
 "app_name": "Vision board 2027", "app_desc": "Créateur de vision board gratuit en ligne : modèles, fond d'écran et impression A4.",
 "footer": '© bingocardgo.com · <a href="/fr/">Bingo 2027</a> · Vision board 2027 · <a href="/fr/about/">À propos</a> · <a href="/fr/privacy/">Confidentialité</a>',
})
L["ja"] = dict(L["en"])
L["ja"].update({
 "lang": "ja", "locale": "ja_JP",
 "title": "ビジョンボード作成ツール｜無料・登録不要（スマホ待ち受け・A4印刷）",
 "desc": "ビジョンボードを無料でオンライン作成。テンプレートを選んで、自分の写真と言葉を入れるだけ。スマホの待ち受け画像やA4印刷用に保存できます。アプリ不要・登録不要。",
 "og_title": "ビジョンボード作成ツール（無料）", "og_desc": "テンプレートに写真と言葉を入れて、スマホ待ち受けやA4印刷用に保存。登録不要・無料。",
 "fonts": "family=Fredoka:wght@600&family=M+PLUS+Rounded+1c:wght@500;700;800&family=Shippori+Mincho:wght@600;700&display=swap",
 "ui_font": '"M PLUS Rounded 1c",system-ui,-apple-system,"Hiragino Sans","Yu Gothic",sans-serif', "head_font": '"M PLUS Rounded 1c",sans-serif',
 "board_font": "'Shippori Mincho','Hiragino Mincho ProN','Yu Mincho',serif", "board_italic": False,
 "logo_href": "/ja/", "nav": [("/ja/", "目標ビンゴ"), ("/ja/mandala-chart/", "マンダラチャート"), ("/ja/bonenkai-bingo/", "忘年会ビンゴ"), ("/ja/vision-board/", "ビジョンボード")],
 "h1": "ビジョンボード作成ツール（無料・登録不要）",
 "lead": 'テンプレートを選んで、自分の写真と短い言葉を入れるだけ。スマホの待ち受け画像やA4の印刷用に保存できます。アプリのインストールも登録も不要です。目標を行動まで落とし込みたい人は<a href="/ja/mandala-chart/">マンダラチャート</a>もどうぞ。',
 "s_tpl": "1. テンプレート", "s_style": "2. デザイン", "s_save": "3. 保存する",
 "tpl_names": {"goal": "目標", "career": "仕事", "travel": "旅行", "aesthetic": "おしゃれ"},
 "pal_names": ["ベージュ", "セージ", "ピンク", "ネイビー"],
 "size_phone": "スマホ待ち受け", "size_a4": "A4印刷", "board_title": "タイトル", "default_title": "2027年のわたし",
 "btn_png": "画像（PNG）を保存", "btn_print": "A4で印刷", "btn_reset": "最初からやり直す",
 "edit_hint": "ボードのマスをタップすると、写真や言葉を変えられます。",
 "tile": "マス", "photo_tile": "写真のマス", "word_tile": "言葉のマス",
 "add_photo": "写真を追加", "change_photo": "写真を変更", "remove_photo": "写真を外す", "text_label": "このマスの言葉",
 "tap_add": "＋写真", "confirm_reset": "空のボードから作り直しますか？",
 "msg_saved_local": "写真はこのブラウザの中だけで使われ、どこにも送信されません。",
 "msg_full": "ブラウザの保存容量がいっぱいのため、ページを閉じると写真は消えます。閉じる前に画像を保存してください。",
 "msg_photo_err": "このファイルは開けませんでした。JPGかPNGの写真を選んでください。",
 "file_prefix": "vision-board",
 "labels": {"health":"健康","grow":"成長","travel":"旅","home":"暮らし","yes":"挑戦する","love":"大切な人","career":"仕事",
   "q_career":"誇れる仕事をする","learning":"学び","focus":"集中","money":"お金","team":"仲間","balance":"バランス",
   "dream_trip":"行きたい場所","sea":"海","explore":"冒険","mountains":"山","food":"食","city":"新しい街",
   "calm":"穏やかに","self":"わたし","morning":"ゆっくりな朝","q_soft":"丁寧に、軽やかに","books":"読書","flowers":"花のある暮らし","year":"2027"},
 "seo": '''
<section class="seo" id="what">
<h2>ビジョンボードとは</h2>
<p>ビジョンボードは、叶えたいことや理想の暮らしを写真と言葉でまとめたボードです。文字だけの目標リストと違い、見るたびに「こうなりたい」というイメージがわきます。スマホの待ち受けにしたり、部屋に貼ったりして、毎日目に入る場所に置くのがポイントです。</p>
</section>
<section class="seo" id="how">
<h2>ビジョンボードの作り方</h2>
<h3>1. テンプレートを選ぶ</h3>
<p>「目標」「仕事」「旅行」「おしゃれ」の4つから選べます。写真のマスと言葉のマスが組み合わせてあるので、何も入れなくても整ったボードになります。</p>
<h3>2. 自分の写真を入れる</h3>
<p>写真のマスをタップして、スマホやパソコンから画像を選びます。行きたい場所、身につけたい習慣、もっと会いたい人など、見て気分が上がる写真を選びましょう。写真はブラウザの中だけで処理され、送信されません。</p>
<h3>3. 言葉を書き換える</h3>
<p>「穏やかに」「挑戦する」など、短い言葉がおすすめです。2027年をどんな気持ちで過ごしたいかを書きましょう。</p>
<h3>4. 保存・印刷する</h3>
<p>「スマホ待ち受け」を選ぶと1080×1920の画像で保存でき、そのまま待ち受けに設定できます。「A4印刷」なら部屋に貼る用に印刷できます。</p>
</section>
<section class="seo" id="faq">
<h2>よくある質問</h2>
<h3>無料で使えますか？</h3>
<p>はい、登録不要・無料です。アプリをインストールする必要もありません。</p>
<h3>写真はどこかに送信されますか？</h3>
<p>いいえ。写真はブラウザの中で縮小して使うだけで、サーバーには送信されません。</p>
<h3>スマホの待ち受けのサイズは？</h3>
<p>1080×1920ピクセルで、ほとんどのスマホに合うサイズです。A4版は家庭のプリンターでの印刷向けです。</p>
<h3>写真がなくても作れますか？</h3>
<p>作れます。写真のないマスは淡い色と言葉で表示されるので、言葉だけのボードでも仕上がります。やりたいことを25マスに並べる<a href="/ja/">目標ビンゴ</a>もおすすめです。</p>
</section>''',
 "faq": [("無料で使えますか？","はい、登録不要・無料です。アプリのインストールも不要です。"),
         ("写真はどこかに送信されますか？","いいえ。写真はブラウザの中で縮小して使うだけで、サーバーには送信されません。"),
         ("スマホの待ち受けのサイズは？","1080×1920ピクセルで、ほとんどのスマホに合うサイズです。"),
         ("写真がなくても作れますか？","作れます。写真のないマスは淡い色と言葉で表示されます。")],
 "app_name": "ビジョンボード作成ツール", "app_desc": "テンプレートに写真と言葉を入れて、スマホ待ち受けやA4印刷用に保存できる無料ツール。",
 "footer": '© bingocardgo.com · <a href="/ja/">目標ビンゴ</a> · <a href="/ja/mandala-chart/">マンダラチャート</a> · ビジョンボード作成ツール · <a href="/ja/about/">このサイトについて</a> · <a href="/ja/privacy/">プライバシーポリシー</a>',
})

PAGE = r'''<!DOCTYPE html>
<html lang="{lang}">
<head>
{analytics_top}
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<meta property="og:title" content="{og_title}">
<meta property="og:description" content="{og_desc}">
<meta property="og:type" content="website">
<meta property="og:locale" content="{locale}">
<meta name="theme-color" content="#1f3a5f">
{hreflang}
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{fonts}" rel="stylesheet">
<script type="application/ld+json">
{jsonld}
</script>
<style>
:root{{--c1:#1f3a5f;--ink:#1d232b;--muted:#5b6672;--line:#d6dde6;--accent:#e2a33b}}
*{{box-sizing:border-box}}
body{{margin:0;font-family:{ui_font};color:var(--ink);background:#f7f8fa;line-height:1.6}}
header{{background:#fff;border-bottom:1px solid var(--line)}}
.wrap{{max-width:1080px;margin:0 auto;padding:0 18px}}
.top{{display:flex;align-items:center;justify-content:space-between;height:56px}}
.logo{{display:flex;align-items:center;gap:9px;text-decoration:none;font-family:"Fredoka",sans-serif;font-weight:600;font-size:22px;color:#1f3a5f}}.logo svg{{width:32px;height:32px}}.logo b{{color:#e2a33b;font-weight:600}}
.topr{{display:flex;align-items:center}}
.top nav a{{color:var(--muted);text-decoration:none;margin-left:16px;font-size:14px;font-weight:700}}.top nav a.on{{color:var(--c1)}}
.langs{{display:flex;gap:2px;margin-left:16px;border:1.5px solid #d6dde6;border-radius:999px;padding:3px}}.langs a{{font-family:"Fredoka",sans-serif;font-weight:600;font-size:13px;text-decoration:none;color:#5b6672;border-radius:999px;padding:3px 9px}}.langs a.on{{background:#1f3a5f;color:#fff}}
h1,h2,h3,.btn,.seg button{{font-family:{head_font}}}
h1{{font-size:32px;font-weight:600;margin:26px 0 6px;line-height:1.25;color:var(--c1)}}
.lead{{color:var(--muted);margin:0 0 20px;max-width:760px}}
.app{{display:grid;grid-template-columns:330px 1fr;gap:22px;align-items:start}}
.panel{{background:#fff;border:1px solid var(--line);border-radius:12px;padding:16px}}
.panel h2{{font-size:15px;margin:0 0 10px}}.panel h2+*{{margin-top:0}}
.panel section+section{{margin-top:18px}}
label.sm{{display:block;font-size:13px;color:var(--muted);margin:12px 0 4px}}
input[type=text]{{width:100%;padding:8px 10px;border:1px solid var(--line);border-radius:8px;font:inherit;font-size:14px}}
.tpls{{display:grid;grid-template-columns:1fr 1fr;gap:8px}}
.tpls button{{border:1.5px solid var(--line);background:#fff;border-radius:10px;padding:10px 8px;font:inherit;font-weight:700;font-size:14px;cursor:pointer}}
.tpls button.on{{border-color:var(--c1);box-shadow:0 0 0 2px rgba(31,58,95,.15)}}
.pals{{display:flex;gap:8px;flex-wrap:wrap}}
.pals button{{width:44px;height:44px;border-radius:50%;border:2px solid #fff;box-shadow:0 0 0 1px var(--line);cursor:pointer;padding:0;overflow:hidden;display:flex}}
.pals button span{{flex:1}}
.pals button.on{{box-shadow:0 0 0 2px var(--ink)}}
.seg{{display:inline-flex;background:#eef1f5;border-radius:999px;padding:4px;margin-top:12px}}
.seg button{{border:0;background:transparent;font-size:14px;font-weight:600;padding:8px 14px;border-radius:999px;cursor:pointer;color:var(--muted)}}
.seg button.on{{background:var(--c1);color:#fff}}
.row{{display:flex;gap:8px;flex-wrap:wrap}}
.btn{{border:1px solid var(--line);background:#fff;border-radius:8px;padding:9px 13px;font-size:14px;font-weight:600;cursor:pointer;color:var(--ink)}}
.btn:hover{{border-color:var(--c1)}}.btn.primary{{background:var(--c1);color:#fff;border-color:var(--c1)}}.btn.ghost{{color:var(--muted)}}
.stage{{background:#fff;border:1px solid var(--line);border-radius:12px;padding:18px;text-align:center}}
#board{{max-width:100%;height:auto;border-radius:10px;box-shadow:0 6px 24px rgba(20,30,50,.12);cursor:pointer;touch-action:manipulation}}
.editor{{margin:14px auto 0;max-width:520px;text-align:left;border:1.5px solid var(--line);border-radius:12px;padding:12px 14px;background:#fbfcfd}}
.editor .ttl{{font-weight:700;font-size:14px;color:var(--c1);margin-bottom:8px}}
.hint{{font-size:13px;color:var(--muted);margin-top:10px}}
.msg{{font-size:13px;color:var(--c1);min-height:18px;margin-top:6px}}
section.seo{{background:#fff;border:1px solid var(--line);border-radius:12px;padding:20px 22px;margin:24px 0}}
section.seo h2{{font-size:21px;margin:0 0 8px;color:var(--c1)}}section.seo h3{{font-size:16px;margin:16px 0 4px}}
footer{{color:var(--muted);font-size:13px;text-align:center;padding:24px 0 40px}}footer a{{color:var(--muted)}}
#printArea{{display:none}}
@media (max-width:820px){{
  .app{{grid-template-columns:1fr}}.stage{{order:-1;padding:10px}}h1{{font-size:24px}}
  .top nav{{display:none}}
}}
@media print{{
  @page{{size:A4 portrait;margin:0}}
  body>*{{display:none!important}}
  #printArea{{display:block!important}}#printArea img{{width:210mm;height:297mm;display:block}}
}}
</style>
</head>
<body>
<header><div class="wrap top"><a class="logo" href="{logo_href}" aria-label="bingocardgo">{logo}<span>bingocard<b>go</b></span></a><div class="topr"><nav>{nav}</nav>{langs}</div></div></header>
<main class="wrap">
<h1>{h1}</h1>
<p class="lead">{lead}</p>
<div class="app">
  <div class="panel">
    <section><h2>{s_tpl}</h2><div class="tpls" id="tpls"></div></section>
    <section><h2>{s_style}</h2><div class="pals" id="pals"></div>
      <label class="sm" for="title">{board_title}</label><input type="text" id="title" maxlength="40">
      <div class="seg" id="sizes"><button type="button" data-s="phone">{size_phone}</button><button type="button" data-s="a4">{size_a4}</button></div>
    </section>
    <section><h2>{s_save}</h2><div class="row"><button class="btn primary" id="png">{btn_png}</button><button class="btn" id="print">{btn_print}</button><button class="btn ghost" id="reset">{btn_reset}</button></div>
    <div class="msg" id="msg"></div></section>
  </div>
  <div class="stage">
    <canvas id="board" width="720" height="1280" aria-label="vision board preview"></canvas>
    <div class="hint" id="hint">{edit_hint}</div>
    <div class="editor" id="editor" hidden>
      <div class="ttl" id="edTitle"></div>
      <div class="row" id="photoRow"><button class="btn" id="addPhoto"></button><button class="btn ghost" id="rmPhoto">{remove_photo}</button></div>
      <label class="sm" for="tileText">{text_label}</label><input type="text" id="tileText" maxlength="40">
      <input type="file" id="file" accept="image/*" hidden>
    </div>
  </div>
</div>
{seo}
</main>
<footer>{footer}</footer>
<div id="printArea"><img id="printImg" alt=""></div>
<script>
const T={t_json};
const TEMPLATES={templates_json};
const PALETTES={palettes_json};
const STORE="vb2027-{lang}";
const BOARD_FONT="{board_font}",ITALIC={italic};
const $=id=>document.getElementById(id);
let S=null,sel=-1,rects=[];
const imgCache={{}};
function freshTiles(tpl,keepImgs){{const imgs=(keepImgs||[]).slice();return TEMPLATES[tpl].tiles.map(t=>({{k:t[0],text:T.labels[t[5]]||"",img:t[0]==="p"&&imgs.length?imgs.shift():null}}))}}
function fresh(tpl){{return{{tpl,pal:TEMPLATES[tpl].pal,size:"phone",title:T.default_title,tiles:freshTiles(tpl)}}}}
function save(){{try{{localStorage.setItem(STORE,JSON.stringify(S));return true}}catch(e){{try{{localStorage.setItem(STORE,JSON.stringify(Object.assign({{}},S,{{tiles:S.tiles.map(t=>Object.assign({{}},t,{{img:null}}))}})))}}catch(e2){{}}msg(T.msg_full,6000);return false}}}}
function load(){{try{{const x=JSON.parse(localStorage.getItem(STORE));if(x&&TEMPLATES[x.tpl]&&x.tiles&&x.tiles.length===TEMPLATES[x.tpl].tiles.length)return x}}catch(e){{}}return null}}
function msg(t,ms){{$("msg").textContent=t;clearTimeout(msg.t);msg.t=setTimeout(()=>{{$("msg").textContent=""}},ms||3500)}}
function getImg(src){{if(!src)return null;if(imgCache[src])return imgCache[src];const im=new Image();im.onload=()=>draw();im.src=src;imgCache[src]=im;return im}}
function rr(x,X,Y,w,h,r){{x.beginPath();x.moveTo(X+r,Y);x.arcTo(X+w,Y,X+w,Y+h,r);x.arcTo(X+w,Y+h,X,Y+h,r);x.arcTo(X,Y+h,X,Y,r);x.arcTo(X,Y,X+w,Y,r);x.closePath()}}
function wrap(x,text,maxW){{const cjk=/[　-鿿＀-￯]/.test(text);const parts=cjk?Array.from(text.replace(/\s+/g,"")):text.split(/\s+/);const sp=cjk?"":" ",lines=[];let line="";for(const w of parts){{const t=line?line+sp+w:w;if(x.measureText(t).width>maxW&&line){{lines.push(line);line=w}}else line=t}}if(line)lines.push(line);return lines}}
function font(px,weight){{return (ITALIC?"italic ":"")+(weight||600)+" "+px+"px "+BOARD_FONT}}
function fitText(x,text,maxW,maxH,start,min){{let fs=start,lines;do{{x.font=font(fs);lines=wrap(x,text,maxW);if(lines.length*fs*1.18<=maxH&&lines.every(l=>x.measureText(l).width<=maxW))break;fs-=2}}while(fs>min);return{{fs,lines}}}}
function render(cv,W,H,preview){{
  const x=cv.getContext("2d"),P=PALETTES[S.pal],tpl=TEMPLATES[S.tpl];
  const m=Math.round(W*0.055),gap=Math.round(W*0.022),titleH=Math.round(H*(S.size==="phone"?0.13:0.11)),footH=Math.round(H*0.035);
  x.fillStyle=P.bg;x.fillRect(0,0,W,H);
  x.fillStyle=P.ink;x.textAlign="center";x.textBaseline="middle";
  const tt=fitText(x,S.title||"",W-2*m,titleH*0.8,Math.round(W*0.085),12);
  x.font=font(tt.fs);tt.lines.forEach((l,i)=>x.fillText(l,W/2,m*0.6+titleH/2+(i-(tt.lines.length-1)/2)*tt.fs*1.15));
  const gx=m,gy=m*0.6+titleH,gw=W-2*m,gh=H-gy-m*0.6-footH,cw=(gw-2*gap)/3,ch=(gh-3*gap)/4;
  rects=[];
  tpl.tiles.forEach((t,i)=>{{
    const [k,c,r,cs,rs]=t,X=gx+c*(cw+gap),Y=gy+r*(ch+gap),w=cs*cw+(cs-1)*gap,h=rs*ch+(rs-1)*gap,rad=Math.round(W*0.025);
    rects.push([X,Y,w,h]);const tile=S.tiles[i];
    x.save();rr(x,X,Y,w,h,rad);x.clip();
    const im=k==="p"?getImg(tile.img):null;
    if(im&&im.complete&&im.naturalWidth){{const s=Math.max(w/im.naturalWidth,h/im.naturalHeight),dw=im.naturalWidth*s,dh=im.naturalHeight*s;x.drawImage(im,X+(w-dw)/2,Y+(h-dh)/2,dw,dh);
      if(tile.text){{x.font=font(Math.round(W*0.034));const tw=Math.min(x.measureText(tile.text).width+W*0.05,w-W*0.04),ph=W*0.06;x.fillStyle="rgba(255,255,255,.88)";rr(x,X+W*0.02,Y+h-ph-W*0.02,tw,ph,ph/2);x.fill();x.fillStyle="#2b2622";x.textAlign="left";x.fillText(tile.text,X+W*0.045,Y+h-ph/2-W*0.02,tw-W*0.05);x.textAlign="center"}}
    }}else{{
      const isWord=k==="w";x.fillStyle=isWord?P.word:P.tiles[i%P.tiles.length];x.fillRect(X,Y,w,h);
      x.fillStyle=isWord?P.wordInk:P.ink;
      const f=fitText(x,tile.text||"",w-W*0.06,h-W*0.08,Math.round(W*(isWord?0.07:0.055)*(Math.min(cs,2)>1?1.15:1)),10);
      x.font=font(f.fs);f.lines.forEach((l,j)=>x.fillText(l,X+w/2,Y+h/2+(j-(f.lines.length-1)/2)*f.fs*1.18));
      if(preview&&k==="p"){{x.font="600 "+Math.round(W*0.03)+"px sans-serif";x.globalAlpha=.55;x.fillText(T.tap_add,X+w/2,Y+h-W*0.045);x.globalAlpha=1}}
    }}
    x.restore();
    if(preview&&i===sel){{x.lineWidth=Math.max(3,W*0.008);x.strokeStyle="#e2a33b";rr(x,X,Y,w,h,rad);x.stroke()}}
  }});
  x.font="500 "+Math.round(W*0.022)+"px sans-serif";x.fillStyle=P.ink;x.globalAlpha=.45;x.fillText("bingocardgo.com",W/2,H-m*0.45-footH/2);x.globalAlpha=1;
}}
const SIZES={{phone:[1080,1920],a4:[1654,2339]}};
function draw(){{const cv=$("board"),[W,H]=SIZES[S.size],pw=720;cv.width=pw;cv.height=Math.round(pw*H/W);cv.style.width=(S.size==="phone"?360:400)+"px";render(cv,cv.width,cv.height,true)}}
function full(){{const [W,H]=SIZES[S.size],cv=document.createElement("canvas");cv.width=W;cv.height=H;render(cv,W,H,false);return cv}}
function ui(){{
  $("tpls").innerHTML=Object.keys(TEMPLATES).map(k=>`<button type="button" data-t="${{k}}" class="${{k===S.tpl?"on":""}}">${{T.tpl_names[k]}}</button>`).join("");
  $("pals").innerHTML=PALETTES.map((p,i)=>`<button type="button" data-p="${{i}}" title="${{T.pal_names[i]}}" aria-label="${{T.pal_names[i]}}" class="${{i===S.pal?"on":""}}"><span style="background:${{p.bg}}"></span><span style="background:${{p.tiles[2]}}"></span><span style="background:${{p.word}}"></span></button>`).join("");
  document.querySelectorAll("#sizes button").forEach(b=>b.classList.toggle("on",b.dataset.s===S.size));
  $("title").value=S.title;editor();draw();
}}
function editor(){{
  const ed=$("editor");if(sel<0){{ed.hidden=true;return}}ed.hidden=false;
  const t=S.tiles[sel],isP=t.k==="p";
  $("edTitle").textContent=T.tile+" "+(sel+1)+" · "+(isP?T.photo_tile:T.word_tile);
  $("photoRow").style.display=isP?"flex":"none";$("addPhoto").textContent=t.img?T.change_photo:T.add_photo;$("rmPhoto").style.display=t.img?"":"none";
  $("tileText").value=t.text;
}}
function pick(e){{const cv=$("board"),b=cv.getBoundingClientRect(),sx=cv.width/b.width,px=(e.clientX-b.left)*sx,py=(e.clientY-b.top)*sx;
  const i=rects.findIndex(([X,Y,w,h])=>px>=X&&px<=X+w&&py>=Y&&py<=Y+h);sel=i;
  if(i>=0&&S.tiles[i].k==="p"&&!S.tiles[i].img)$("file").click();
  editor();requestAnimationFrame(draw)}}
function readPhoto(file){{return new Promise((res,rej)=>{{const url=URL.createObjectURL(file),im=new Image();im.onload=()=>{{const max=1400,s=Math.min(1,max/Math.max(im.naturalWidth,im.naturalHeight)),c=document.createElement("canvas");c.width=Math.round(im.naturalWidth*s);c.height=Math.round(im.naturalHeight*s);c.getContext("2d").drawImage(im,0,0,c.width,c.height);URL.revokeObjectURL(url);res(c.toDataURL("image/jpeg",0.85))}};im.onerror=()=>{{URL.revokeObjectURL(url);rej()}};im.src=url}})}}
function ready(){{const f=document.fonts;if(!f)return Promise.resolve();return Promise.all([f.load(font(40)),f.ready]).catch(()=>{{}})}}
function download(){{ready().then(()=>full().toBlob(b=>{{const u=URL.createObjectURL(b),a=document.createElement("a");a.href=u;a.download=T.file_prefix+"-"+S.size+".png";document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(u),4000)}},"image/png"))}}
function printA4(){{const keep=S.size;S.size="a4";ready().then(()=>{{const src=full().toDataURL("image/jpeg",0.92);S.size=keep;const img=$("printImg");img.onload=()=>{{window.print()}};img.src=src}})}}
function init(){{
  S=load()||fresh("goal");ui();
  $("tpls").addEventListener("click",e=>{{const k=e.target.closest("button")&&e.target.closest("button").dataset.t;if(!k||k===S.tpl)return;const imgs=S.tiles.filter(t=>t.img).map(t=>t.img);S.tpl=k;S.pal=TEMPLATES[k].pal;S.tiles=freshTiles(k,imgs);sel=-1;save();ui()}});
  $("pals").addEventListener("click",e=>{{const b=e.target.closest("button");if(!b)return;S.pal=+b.dataset.p;save();ui()}});
  $("sizes").addEventListener("click",e=>{{const b=e.target.closest("button");if(!b)return;S.size=b.dataset.s;save();ui()}});
  $("title").addEventListener("input",e=>{{S.title=e.target.value;save();draw()}});
  $("board").addEventListener("click",pick);
  $("addPhoto").addEventListener("click",()=>$("file").click());
  $("rmPhoto").addEventListener("click",()=>{{if(sel<0)return;S.tiles[sel].img=null;save();editor();draw()}});
  $("tileText").addEventListener("input",e=>{{if(sel<0)return;S.tiles[sel].text=e.target.value;save();draw()}});
  $("file").addEventListener("change",async e=>{{const f=e.target.files[0];e.target.value="";if(!f||sel<0)return;try{{S.tiles[sel].img=await readPhoto(f);if(save())msg(T.msg_saved_local);editor();draw()}}catch(err){{msg(T.msg_photo_err)}}}});
  $("png").addEventListener("click",download);$("print").addEventListener("click",printA4);
  $("reset").addEventListener("click",()=>{{if(confirm(T.confirm_reset)){{S=fresh(S.tpl);sel=-1;save();ui()}}}});
  if(document.fonts&&document.fonts.ready)document.fonts.ready.then(draw);
}}
init();
</script>
{analytics_end}
</body>
</html>
'''

def build(code):
    d = L[code]
    canonical = SITE + PATHS[code]
    hreflang = "\n".join(f'<link rel="alternate" hreflang="{c}" href="{SITE}{p}">' for c, p in PATHS.items()) + \
               f'\n<link rel="alternate" hreflang="x-default" href="{SITE}{PATHS["en"]}">'
    nav = "".join(f'<a href="{h}"{" class=\"on\"" if h == PATHS[code] else ""}>{t}</a>' for h, t in d["nav"])
    lab = {"en": "EN", "fr": "FR", "ja": "日本語"}
    langs = '<div class="langs">' + "".join(
        f'<a href="{PATHS[c]}" hreflang="{c}"{" class=\"on\"" if c == code else ""}>{lab[c]}</a>' for c in ("en", "fr", "ja")) + "</div>"
    jsonld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "WebApplication", "name": d["app_name"], "inLanguage": code, "applicationCategory": "LifestyleApplication",
         "operatingSystem": "Any", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "description": d["app_desc"]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d["faq"]]}]},
        ensure_ascii=False)
    tkeys = ["default_title", "tpl_names", "pal_names", "tile", "photo_tile", "word_tile", "add_photo", "change_photo", "tap_add",
             "confirm_reset", "msg_saved_local", "msg_full", "msg_photo_err", "file_prefix", "labels"]
    t_json = json.dumps({k: d[k] for k in tkeys}, ensure_ascii=False)
    templates_json = json.dumps({k: {"pal": v["pal"], "tiles": [list(t) for t in v["tiles"]]} for k, v in TEMPLATES.items()})
    html = PAGE.format(
        lang=code, analytics_top=ANALYTICS_TOP, analytics_end=ANALYTICS_END, title=d["title"], desc=d["desc"], canonical=canonical,
        og_title=d["og_title"], og_desc=d["og_desc"], locale=d["locale"], hreflang=hreflang, fonts=d["fonts"], jsonld=jsonld,
        ui_font=d["ui_font"], head_font=d["head_font"], logo_href=d["logo_href"], logo=LOGO, nav=nav, langs=langs, h1=d["h1"],
        lead=d["lead"], s_tpl=d["s_tpl"], s_style=d["s_style"], s_save=d["s_save"], board_title=d["board_title"],
        size_phone=d["size_phone"], size_a4=d["size_a4"], btn_png=d["btn_png"], btn_print=d["btn_print"], btn_reset=d["btn_reset"],
        edit_hint=d["edit_hint"], remove_photo=d["remove_photo"], text_label=d["text_label"], seo=d["seo"], footer=d["footer"],
        t_json=t_json, templates_json=templates_json, palettes_json=json.dumps(PALETTES), board_font=d["board_font"],
        italic="true" if d["board_italic"] else "false")
    out = os.path.join(ROOT, PATHS[code].strip("/"), "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(html)
    print("wrote", out)

for c in ("en", "fr", "ja"):
    build(c)
