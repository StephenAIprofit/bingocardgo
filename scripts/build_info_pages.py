"""Build About, Privacy, Terms and Refund pages in EN / FR / JA, and the thank-you page (EN / FR).

    python3 scripts/build_info_pages.py .
"""
import os, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
SITE = "https://www.bingocardgo.com"
EMAIL = "support@bingocardgo.com"
UPDATED = {"en": "Last updated: 21 December 2026", "fr": "Dernière mise à jour : 21 décembre 2026", "ja": "最終更新日：2026年12月21日"}
PREFIX = {"en": "/", "fr": "/fr/", "ja": "/ja/"}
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

NAV = {
 "en": [("/", "Goal bingo"), ("/new-years-eve-bingo/", "NYE bingo"), ("/vision-board-maker/", "Vision board")],
 "fr": [("/fr/", "Bingo objectifs"), ("/fr/vision-board/", "Vision board")],
 "ja": [("/ja/", "目標ビンゴ"), ("/ja/mandala-chart/", "マンダラチャート"), ("/ja/bonenkai-bingo/", "忘年会ビンゴ"), ("/ja/vision-board/", "ビジョンボード")],
}
FOOT = {
 "en": ("About", "Privacy"), "fr": ("À propos", "Confidentialité"), "ja": ("このサイトについて", "プライバシーポリシー"),
}
FONTS = {
 "en": "family=Fredoka:wght@600&family=Nunito:wght@400;600;700&display=swap",
 "fr": "family=Fredoka:wght@600&family=Nunito:wght@400;600;700&display=swap",
 "ja": "family=Fredoka:wght@600&family=M+PLUS+Rounded+1c:wght@500;700&display=swap",
}
UIFONT = {"en": '"Nunito",system-ui,sans-serif', "fr": '"Nunito",system-ui,sans-serif', "ja": '"M PLUS Rounded 1c","Hiragino Sans","Yu Gothic",sans-serif'}

MAIL = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'

ABOUT = {
"en": ("About bingocardgo – Free 2027 Goal Bingo & Planner Tools", "Why bingocardgo exists: free, simple tools to set your goals for the year and check in on them, made by Stephen.", f'''
<h1>About bingocardgo</h1>
<p class="q">How many of the goals you set in January did you actually reach?</p>
<p>Every January we start with big plans. By spring most of them have faded, and in December we look back and say what we said last year: where did the time go? Plans change, work gets busy, life happens. Big plans, forgetting, regret, and then the same again next year.</p>
<p>The good news is that this isn't just you or me. Almost everyone goes through the same loop.</p>
<p>When I looked at search data in English, French and Japanese, I could see how many people try to break it. Every year from December to January, searches for goal bingo cards climb sharply. In the US, "2026 bingo card" was searched about 50,000 times in January 2026 alone. In Japan, people reach for a different tool, the mandala chart. Lots of people are planning their next year, ready to give it their best.</p>
<p>So, with the help of AI, I built bingocardgo: a few simple, free tools to plan your year and come back to it.</p>
<ul>
<li><a href="/">2027 bingo card generator</a>: put your goals in a grid and circle them as you go</li>
<li><a href="/vision-board-maker/">2027 vision board maker</a>: your goals in pictures, for your phone or your wall</li>
<li><a href="/ja/mandala-chart/">Mandala chart</a> (in Japanese): break one big goal into 64 concrete actions</li>
</ul>
<p>Everything is free and needs no sign-up. What you type and the photos you add stay in your own browser.</p>
<p>To me, building a website is about solving a problem, your own and other people's. Even a small or seasonal one is worth solving well.</p>
<p>Give it a try. A year from now, you may find that this year's effort was not wasted, however ordinary we are.</p>
<p class="sign">— Stephen</p>
<p>Questions or ideas? Write to me at {MAIL}.</p>
<p class="nextp">Other project by Stephen: <a href="https://hiragana-chart.com/?utm_source=bingocardgo&amp;utm_medium=referral&amp;utm_campaign=sister-site&amp;utm_content=about-en">hiragana-chart.com</a>, free kana charts and games for learning Japanese.</p>
'''),
"fr": ("À propos de bingocardgo – outils gratuits pour tes objectifs 2027", "Pourquoi bingocardgo existe : des outils simples et gratuits pour fixer ses objectifs de l'année et les suivre, créés par Stephen.", f'''
<h1>À propos de bingocardgo</h1>
<p class="q">Combien des objectifs fixés en janvier as-tu vraiment atteints ?</p>
<p>Chaque mois de janvier, on commence avec de grands projets. Au printemps, la plupart se sont effacés, et en décembre on se dit la même chose que l'année précédente : où est passé le temps ? Les plans changent, le travail prend toute la place, la vie suit son cours. Grands projets, oubli, regrets, puis on recommence l'année suivante.</p>
<p>La bonne nouvelle, c'est que ce n'est pas propre à toi ou à moi. Presque tout le monde vit la même boucle.</p>
<p>En regardant les données de recherche en anglais, en français et en japonais, j'ai vu combien de personnes essaient d'en sortir. Chaque année, de décembre à janvier, les recherches de cartes de bingo d'objectifs montent en flèche. Aux États-Unis, « 2026 bingo card » a été recherché environ 50 000 fois rien qu'en janvier 2026. Au Japon, on utilise un autre outil, le mandala chart. Beaucoup de gens préparent l'année suivante, prêts à tout donner.</p>
<p>Alors, avec l'aide de l'IA, j'ai créé bingocardgo : quelques outils simples et gratuits pour planifier ton année et y revenir.</p>
<ul>
<li><a href="/fr/">Bingo 2027</a> : tes objectifs dans une grille, que tu entoures au fur et à mesure</li>
<li><a href="/fr/vision-board/">Vision board 2027</a> : tes objectifs en images, pour ton téléphone ou ton mur</li>
<li><a href="/ja/mandala-chart/">Mandala chart</a> (en japonais) : découpe un grand objectif en 64 actions concrètes</li>
</ul>
<p>Tout est gratuit et sans inscription. Ce que tu écris et les photos que tu ajoutes restent dans ton navigateur.</p>
<p>Pour moi, créer un site, c'est résoudre un problème, le sien et celui des autres. Même un petit problème, ou un besoin saisonnier, mérite d'être bien résolu.</p>
<p>Essaie. Dans un an, tu verras peut-être que les efforts de cette année n'ont pas été vains, aussi ordinaires que nous soyons.</p>
<p class="sign">— Stephen</p>
<p>Une question, une idée ? Écris-moi à {MAIL}.</p>
<p class="nextp">Autre projet de Stephen : <a href="https://hiragana-chart.com/?utm_source=bingocardgo&amp;utm_medium=referral&amp;utm_campaign=sister-site&amp;utm_content=about-fr">hiragana-chart.com</a>, des tableaux de kana et des jeux gratuits pour apprendre le japonais.</p>
'''),
"ja": ("このサイトについて｜目標ビンゴ・計画表の無料ツール bingocardgo", "bingocardgoは、1年の目標を立てて見直すための無料ツールを集めたサイトです。運営：Stephen", f'''
<h1>このサイトについて</h1>
<p class="q">年初に立てた目標、いくつ達成できましたか？</p>
<p>1月には大きな目標を立てるのに、春にはほとんど忘れていて、12月になると「1年って早いな」と去年と同じことをつぶやく。計画どおりにいかない、仕事が忙しい、理由はいろいろあります。意気込み、忘れる、後悔する。そしてまた次の年も同じことを繰り返してしまいます。</p>
<p>ただ、これはあなたや私だけの話ではありません。世界中のほとんどの人が、同じことを繰り返しています。</p>
<p>英語・フランス語・日本語の検索データを調べてみると、このくり返しから抜け出そうとしている人がどれだけ多いかがわかりました。毎年12月から1月にかけて、目標ビンゴの検索が大きく増えます。アメリカでは「2026 bingo card」が2026年1月の1か月だけで約5万回検索されていました。日本ではマンダラチャートがよく使われています。多くの人が、来年こそはと計画を立てているのです。</p>
<p>そこで、AIの力を借りてbingocardgoを作りました。1年の計画を立てて、ときどき見直すための、シンプルで無料のツールです。</p>
<ul>
<li><a href="/ja/">目標ビンゴ</a>：目標をマスに書いて、達成したら丸をつける</li>
<li><a href="/ja/mandala-chart/">マンダラチャート</a>：大きな目標を64の具体的な行動に分解する</li>
<li><a href="/ja/vision-board/">ビジョンボード</a>：目標を写真と言葉で見える化して、待ち受けや部屋に</li>
</ul>
<p>どれも無料・登録不要です。入力した内容や写真は、あなたのブラウザの中だけに保存されます。</p>
<p>サイトを作るということは、自分や誰かの困りごとを解決することだと思っています。小さな悩みでも、季節限定の需要でも、きちんと応えたいと考えています。</p>
<p>ぜひ使ってみてください。来年の今ごろ、今年の努力がむだではなかったと思えるはずです。平凡な私たちでも。</p>
<p class="sign">— Stephen</p>
<p>ご質問やご意見は {MAIL} までお送りください。</p>
'''),
}

PRIVACY = {
"en": ("Privacy Policy | bingocardgo – How We Handle Your Data", "How bingocardgo handles your data: what stays in your browser, which analytics we use, and how to contact us.", f'''
<h1>Privacy Policy</h1>
<p class="upd">{UPDATED["en"]}</p>
<p>bingocardgo.com ("the site") is run by Stephen. This page explains what data the site handles and why. If you have any question, write to {MAIL}.</p>
<h2>1. What you create stays in your browser</h2>
<p>Your bingo cards, mandala charts, vision boards, the words you type and the photos you add are saved only in your own browser (local storage). They are not sent to us and we cannot see them. Photos are resized inside your browser and never uploaded. You can delete this data at any time by clearing your browser's site data or by using the "Start over" or "Clear" buttons in the tools.</p>
<p>If you use "Copy share link", the content of your card is written into the link itself. Anyone you send the link to can see that card.</p>
<h2>2. Analytics</h2>
<p>To understand how the site is used and improve it, we use these services. They may set cookies or similar technologies and collect information such as the pages you visit, clicks, device and browser type, and approximate location (based on your IP address).</p>
<ul>
<li><b>Google Analytics</b>, loaded through Google Tag Manager (Google LLC): visit statistics. <a href="https://policies.google.com/privacy" rel="nofollow">Google privacy policy</a>.</li>
<li><b>Microsoft Clarity</b> (Microsoft Corporation): heatmaps and session recordings that show how visitors use the pages. Recordings can include text shown on the page. <a href="https://privacy.microsoft.com/privacystatement" rel="nofollow">Microsoft privacy statement</a>.</li>
<li><b>pvuv.ai</b>: page view and visitor counts.</li>
</ul>
<p>We use this data only in aggregate to improve the site. We do not sell it and do not use it to identify you.</p>
<p><b>If you visit from the European Economic Area, the United Kingdom or Switzerland</b>, these three services stay off until you accept them in the cookie notice. If you decline, every tool still works. You can change your choice at any time with “Cookie settings” at the bottom of each page. Your choice is kept in a cookie named <b>bcg_ck</b> for 180 days.</p>
<h2>3. Other services the site relies on</h2>
<ul>
<li><b>Vercel</b> hosts the site. Like any web server, it may log technical data such as your IP address and browser for security and performance.</li>
<li><b>Google Fonts</b> provides the fonts. Your browser requests them from Google's servers, which receive your IP address.</li>
<li><b>Coconala</b>, <b>Creem</b> and <b>Gumroad</b> handle purchases of our printable products (Japanese products are sold on Coconala). If you buy something, your payment and contact details are processed by that service under its own privacy policy (<a href="https://coconala.com/pages/privacy" rel="nofollow">Coconala</a>, <a href="https://www.creem.io/privacy" rel="nofollow">Creem</a>, <a href="https://gumroad.com/privacy" rel="nofollow">Gumroad</a>). We receive the order details these services share with sellers (such as your email address) and use them only to deliver your files and answer your questions.</li>
</ul>
<h2>4. Affiliate links</h2>
<p>Some pages may in the future include affiliate links to products we recommend. If you buy through such a link, we may earn a small commission at no extra cost to you. These links will be clearly marked.</p>
<h2>5. Your choices</h2>
<ul>
<li>You can block or delete cookies in your browser settings.</li>
<li>You can opt out of Google Analytics with the <a href="https://tools.google.com/dlpage/gaoptout" rel="nofollow">Google Analytics opt-out browser add-on</a>.</li>
<li>Content blockers and privacy browsers can stop the analytics scripts from loading. The tools still work without them.</li>
</ul>
<p>Depending on where you live (for example in the EU or UK), you may have the right to access, correct or delete personal data about you, or to object to its use. We do not keep personal data ourselves beyond emails you send us, but we will help with any request: write to {MAIL}.</p>
<h2>6. Children</h2>
<p>The site is meant for a general audience and is not aimed at children under 13. We do not knowingly collect personal data from children.</p>
<h2>7. Changes</h2>
<p>We may update this policy when the site changes, for example when we add a new service. The date at the top shows the latest version.</p>
<h2>8. Contact</h2>
<p>Stephen, bingocardgo.com — {MAIL}</p>
'''),
"fr": ("Politique de confidentialité | bingocardgo – tes données", "Comment bingocardgo traite tes données : ce qui reste dans ton navigateur, les outils de mesure d'audience utilisés et comment nous contacter.", f'''
<h1>Politique de confidentialité</h1>
<p class="upd">{UPDATED["fr"]}</p>
<p>bingocardgo.com (« le site ») est édité par Stephen. Cette page explique quelles données le site traite et pourquoi. Pour toute question, écris à {MAIL}.</p>
<h2>1. Ce que tu crées reste dans ton navigateur</h2>
<p>Tes cartes de bingo, mandala charts, vision boards, les mots que tu écris et les photos que tu ajoutes sont enregistrés uniquement dans ton navigateur (stockage local). Ils ne nous sont pas envoyés et nous ne pouvons pas les voir. Les photos sont redimensionnées dans ton navigateur et ne sont jamais envoyées. Tu peux supprimer ces données à tout moment en effaçant les données du site dans ton navigateur ou avec les boutons « Recommencer » des outils.</p>
<p>Si tu utilises « Copier le lien », le contenu de ta carte est écrit dans le lien lui-même. Toute personne qui reçoit ce lien peut voir la carte.</p>
<h2>2. Mesure d'audience</h2>
<p>Pour comprendre l'utilisation du site et l'améliorer, nous utilisons les services suivants. Ils peuvent déposer des cookies ou des technologies similaires et collecter des informations comme les pages visitées, les clics, le type d'appareil et de navigateur, et une localisation approximative (déduite de ton adresse IP).</p>
<ul>
<li><b>Google Analytics</b>, chargé via Google Tag Manager (Google LLC) : statistiques de visite. <a href="https://policies.google.com/privacy?hl=fr" rel="nofollow">Règles de confidentialité de Google</a>.</li>
<li><b>Microsoft Clarity</b> (Microsoft Corporation) : cartes de chaleur et enregistrements de session montrant comment les visiteurs utilisent les pages. Les enregistrements peuvent inclure le texte affiché sur la page. <a href="https://privacy.microsoft.com/fr-fr/privacystatement" rel="nofollow">Déclaration de confidentialité de Microsoft</a>.</li>
<li><b>pvuv.ai</b> : nombre de pages vues et de visiteurs.</li>
</ul>
<p>Nous utilisons ces données uniquement de façon agrégée pour améliorer le site. Nous ne les vendons pas et ne cherchons pas à t'identifier.</p>
<p><b>Si tu nous rends visite depuis l'Espace économique européen, le Royaume-Uni ou la Suisse</b>, ces trois services restent désactivés tant que tu ne les acceptes pas dans le bandeau cookies. Si tu refuses, tous les outils fonctionnent quand même. Tu peux changer ton choix à tout moment avec « Paramètres des cookies » en bas de chaque page. Ton choix est conservé 180 jours dans un cookie nommé <b>bcg_ck</b>.</p>
<h2>3. Autres services utilisés par le site</h2>
<ul>
<li><b>Vercel</b> héberge le site. Comme tout serveur web, il peut enregistrer des données techniques (adresse IP, navigateur) pour la sécurité et les performances.</li>
<li><b>Google Fonts</b> fournit les polices. Ton navigateur les demande aux serveurs de Google, qui reçoivent ton adresse IP.</li>
<li><b>Coconala</b>, <b>Creem</b> et <b>Gumroad</b> gèrent les achats de nos fichiers à imprimer (les produits en japonais sont vendus sur Coconala). Si tu achètes, tes données de paiement et de contact sont traitées par ce service selon sa propre politique de confidentialité (<a href="https://coconala.com/pages/privacy" rel="nofollow">Coconala</a>, <a href="https://www.creem.io/privacy" rel="nofollow">Creem</a>, <a href="https://gumroad.com/privacy" rel="nofollow">Gumroad</a>). Nous recevons les informations de commande que ces services partagent avec les vendeurs (comme ton adresse e-mail) et ne les utilisons que pour t'envoyer tes fichiers et répondre à tes questions.</li>
</ul>
<h2>4. Liens d'affiliation</h2>
<p>Certaines pages pourront contenir à l'avenir des liens d'affiliation vers des produits que nous recommandons. Si tu achètes via un tel lien, nous pouvons toucher une petite commission, sans coût supplémentaire pour toi. Ces liens seront clairement signalés.</p>
<h2>5. Tes choix et tes droits</h2>
<ul>
<li>Tu peux bloquer ou supprimer les cookies dans les réglages de ton navigateur.</li>
<li>Tu peux refuser Google Analytics avec le <a href="https://tools.google.com/dlpage/gaoptout?hl=fr" rel="nofollow">module complémentaire de désactivation de Google Analytics</a>.</li>
<li>Les bloqueurs de contenu et navigateurs respectueux de la vie privée peuvent empêcher le chargement des outils de mesure. Les outils du site fonctionnent sans eux.</li>
</ul>
<p>Si tu résides dans l'Union européenne, tu disposes notamment d'un droit d'accès, de rectification, d'effacement et d'opposition concernant tes données personnelles, ainsi que du droit d'introduire une réclamation auprès de la CNIL. Nous ne conservons pas nous-mêmes de données personnelles en dehors des e-mails que tu nous envoies, mais nous t'aiderons pour toute demande : écris à {MAIL}.</p>
<h2>6. Enfants</h2>
<p>Le site s'adresse au grand public et ne vise pas les enfants de moins de 13 ans. Nous ne collectons pas sciemment de données personnelles d'enfants.</p>
<h2>7. Modifications</h2>
<p>Nous pouvons mettre à jour cette politique lorsque le site évolue, par exemple en ajoutant un nouveau service. La date en haut de page indique la dernière version.</p>
<h2>8. Contact</h2>
<p>Stephen, bingocardgo.com — {MAIL}</p>
'''),
"ja": ("プライバシーポリシー｜データの取り扱い・アクセス解析について｜bingocardgo", "bingocardgoでのデータの取り扱いについて。入力内容はブラウザ内に保存され、アクセス解析ツールを利用しています。", f'''
<h1>プライバシーポリシー</h1>
<p class="upd">{UPDATED["ja"]}</p>
<p>bingocardgo.com（以下「当サイト」）はStephenが運営しています。このページでは、当サイトが扱うデータとその目的を説明します。ご質問は {MAIL} までお送りください。</p>
<h2>1. 作成した内容はブラウザの中だけに保存されます</h2>
<p>目標ビンゴ、マンダラチャート、ビジョンボードに入力した言葉や追加した写真は、お使いのブラウザ内（ローカルストレージ）にのみ保存されます。当サイトに送信されることはなく、運営者が見ることもできません。写真はブラウザの中で縮小して使われ、アップロードされません。ブラウザのサイトデータを削除するか、各ツールの「最初からやり直す」「すべて消す」ボタンで、いつでも削除できます。</p>
<p>「共有リンクをコピー」を使うと、カードの内容がリンクの中に書き込まれます。リンクを受け取った人は、そのカードを見ることができます。</p>
<h2>2. アクセス解析</h2>
<p>当サイトの利用状況を把握し改善するため、以下のサービスを利用しています。これらはCookieなどの技術を使い、閲覧したページ、クリック、端末やブラウザの種類、おおよその地域（IPアドレスから推定）などの情報を収集することがあります。</p>
<ul>
<li><b>Google アナリティクス</b>（Google タグマネージャー経由、Google LLC）：アクセス統計。<a href="https://policies.google.com/privacy?hl=ja" rel="nofollow">Google プライバシーポリシー</a></li>
<li><b>Microsoft Clarity</b>（Microsoft Corporation）：ヒートマップと操作の録画により、ページの使われ方を確認します。録画にはページ上に表示された文字が含まれることがあります。<a href="https://privacy.microsoft.com/ja-jp/privacystatement" rel="nofollow">Microsoft プライバシーに関する声明</a></li>
<li><b>pvuv.ai</b>：ページビュー数・訪問者数の計測</li>
</ul>
<p>これらのデータは集計した形でのみサイト改善に利用し、販売することや個人を特定する目的で使うことはありません。</p>
<p><b>ヨーロッパ経済領域・イギリス・スイスからご覧の場合</b>、これら3つのサービスは、Cookieのお知らせで同意をいただくまで動きません。同意しなくても、すべてのツールを使えます。選択は、各ページ下の「Cookieの設定」からいつでも変えられます。選択は <b>bcg_ck</b> というCookieに180日間保存します。</p>
<h2>3. 当サイトが利用しているその他のサービス</h2>
<ul>
<li><b>Vercel</b>：サイトのホスティング。一般的なWebサーバーと同様に、セキュリティと性能のためにIPアドレスやブラウザなどの技術情報を記録することがあります。</li>
<li><b>Google Fonts</b>：フォントの提供。ブラウザがGoogleのサーバーからフォントを読み込む際、IPアドレスがGoogleに送られます。</li>
<li><b>ココナラ・Creem・Gumroad</b>：印刷用データの販売。購入時の決済情報や連絡先は、各販売サービスがそれぞれのプライバシーポリシーに基づいて処理します。当サイトは販売者に共有される注文情報（メールアドレスなど）を受け取り、商品のお届けとお問い合わせへの対応にのみ使用します。</li>
</ul>
<h2>4. アフィリエイトリンク</h2>
<p>今後、おすすめの商品へのアフィリエイトリンクを掲載することがあります。リンク経由で購入された場合、当サイトが紹介料を受け取ることがありますが、購入者の負担が増えることはありません。該当するリンクにはその旨を明記します。</p>
<h2>5. 利用者の選択</h2>
<ul>
<li>ブラウザの設定で、Cookieをブロック・削除できます。</li>
<li><a href="https://tools.google.com/dlpage/gaoptout?hl=ja" rel="nofollow">Google アナリティクス オプトアウト アドオン</a>で、Google アナリティクスによる計測を無効にできます。</li>
<li>広告ブロッカーなどで解析用スクリプトの読み込みを止めても、各ツールはそのまま使えます。</li>
</ul>
<p>当サイトは、お問い合わせメール以外の個人情報を保有していませんが、個人情報に関するご依頼があれば {MAIL} までご連絡ください。</p>
<h2>6. お子さまについて</h2>
<p>当サイトは一般の方を対象としており、13歳未満のお子さまを対象としたものではありません。</p>
<h2>7. 改定</h2>
<p>新しいサービスを導入するなど、サイトの変更に合わせて本ポリシーを改定することがあります。最新の改定日はページ上部に記載します。</p>
<h2>8. お問い合わせ</h2>
<p>運営者：Stephen（bingocardgo.com）　連絡先：{MAIL}</p>
'''),
}

TERMS = {
"en": ("Terms of Service | bingocardgo – Free Tools & Printable PDFs", "Terms for using bingocardgo.com and buying our printable products: what you get, personal-use licence, payments and contact.", f'''
<h1>Terms of Service</h1>
<p class="upd">{UPDATED["en"]}</p>
<p>These terms apply to bingocardgo.com ("the site"), run by Stephen, and to the printable products sold through it. By using the site or buying a product, you agree to them. Questions: {MAIL}.</p>
<h2>1. Free tools</h2>
<p>The bingo cards, trackers, calendars and other tools on the site are free to use. They are provided as they are, without any guarantee that they will always be available or free of errors. What you create stays in your browser (see the <a href="/privacy/">privacy policy</a>), so please save or print anything you want to keep.</p>
<h2>2. Printable products</h2>
<p>We also sell printable PDF files, such as goal bingo packs, trackers and planners. Each product page describes what is included, the number of pages and the paper sizes. The price is shown before you buy.</p>
<p>All products are digital downloads. Nothing is shipped. After payment you receive a download link by email or on the service you bought through, and you can download the files again from that service.</p>
<h2>3. Payments</h2>
<p>Orders are processed by the service you buy through: Creem or Gumroad for our English and French products, and Coconala for our Japanese products. That service handles payment, sales tax or VAT, and your receipt or invoice, under its own terms and privacy policy.</p>
<h2>4. Licence</h2>
<p>When you buy a product, you may print and use it as many times as you like for yourself, your family, or your own classroom or group. You may not resell, share, upload or distribute the files, in whole or in part, or use them in products of your own.</p>
<p>The free tools and everything you make with them (for example your own bingo card) are yours to print, share and use as you like.</p>
<h2>5. Refunds</h2>
<p>Because the files are delivered immediately, all sales are final. See the <a href="/refund-policy/">refund policy</a> for details and what we do if a file does not work.</p>
<h2>6. Liability</h2>
<p>We do our best to keep the site and the files accurate and working, but we are not liable for any indirect loss arising from using them. Nothing in these terms limits any rights you have under the consumer laws that apply to you.</p>
<h2>7. Changes</h2>
<p>We may update these terms when the site or our products change. The date at the top shows the latest version. The terms in force when you made a purchase apply to that purchase.</p>
<h2>8. Contact</h2>
<p>Stephen, bingocardgo.com — {MAIL}</p>
'''),
"fr": ("Conditions générales | bingocardgo – outils et PDF à imprimer", "Conditions d'utilisation de bingocardgo.com et d'achat de nos fichiers à imprimer : contenu, licence d'usage personnel, paiement et contact.", f'''
<h1>Conditions générales</h1>
<p class="upd">{UPDATED["fr"]}</p>
<p>Ces conditions s'appliquent au site bingocardgo.com (« le site »), édité par Stephen, et aux fichiers à imprimer vendus sur le site. En utilisant le site ou en achetant un produit, tu les acceptes. Questions : {MAIL}.</p>
<h2>1. Outils gratuits</h2>
<p>Les cartes de bingo, trackers, calendriers et autres outils du site sont gratuits. Ils sont fournis tels quels, sans garantie qu'ils soient toujours disponibles ou sans erreur. Ce que tu crées reste dans ton navigateur (voir la <a href="/fr/privacy/">politique de confidentialité</a>) : pense à enregistrer ou imprimer ce que tu veux garder.</p>
<h2>2. Fichiers à imprimer</h2>
<p>Nous vendons aussi des fichiers PDF à imprimer (cahiers, défis, trackers). Chaque page produit indique le contenu, le nombre de pages et les formats de papier. Le prix est affiché avant l'achat.</p>
<p>Tous les produits sont des téléchargements numériques : rien n'est envoyé par la poste. Après le paiement, tu reçois un lien de téléchargement par e-mail ou sur le service utilisé pour l'achat, et tu peux retélécharger les fichiers depuis ce service.</p>
<h2>3. Paiement</h2>
<p>Les commandes sont traitées par le service sur lequel tu achètes : Creem ou Gumroad pour nos produits en anglais et en français, Coconala pour nos produits en japonais. Ce service gère le paiement, la TVA et ton reçu ou ta facture, selon ses propres conditions et sa politique de confidentialité.</p>
<h2>4. Licence</h2>
<p>Après l'achat, tu peux imprimer et utiliser les fichiers autant de fois que tu veux pour toi, ta famille, ta classe ou ton groupe. Tu ne peux pas revendre, partager, mettre en ligne ou distribuer les fichiers, en tout ou en partie, ni les utiliser dans tes propres produits.</p>
<p>Les outils gratuits et ce que tu crées avec (par exemple ta carte de bingo) t'appartiennent : imprime-les, partage-les et utilise-les comme tu veux.</p>
<h2>5. Remboursement</h2>
<p>Les fichiers étant livrés immédiatement, toutes les ventes sont définitives. Consulte la <a href="/fr/refund-policy/">politique de remboursement</a> pour les détails et ce que nous faisons si un fichier ne fonctionne pas.</p>
<h2>6. Responsabilité</h2>
<p>Nous faisons de notre mieux pour que le site et les fichiers soient exacts et fonctionnent, mais nous ne sommes pas responsables des pertes indirectes liées à leur utilisation. Ces conditions ne limitent pas les droits que te donne la loi applicable aux consommateurs.</p>
<h2>7. Modifications</h2>
<p>Nous pouvons mettre à jour ces conditions quand le site ou nos produits évoluent. La date en haut de page indique la dernière version. Les conditions en vigueur au moment de l'achat s'appliquent à cet achat.</p>
<h2>8. Contact</h2>
<p>Stephen, bingocardgo.com — {MAIL}</p>
'''),
"ja": ("利用規約｜無料ツールと印刷用データの利用条件｜bingocardgo", "bingocardgo.com の利用規約。無料ツールの利用条件、印刷用データの販売、ライセンス、お問い合わせ先について。", f'''
<h1>利用規約</h1>
<p class="upd">{UPDATED["ja"]}</p>
<p>この規約は、Stephenが運営する bingocardgo.com（以下「当サイト」）と、当サイトで紹介・販売する印刷用データに適用されます。当サイトの利用または商品の購入により、本規約に同意したものとみなします。ご質問は {MAIL} までお送りください。</p>
<h2>1. 無料ツール</h2>
<p>当サイトのビンゴカード、トラッカー、カレンダーなどのツールは無料でご利用いただけます。常に利用できることや誤りがないことを保証するものではありません。作成した内容はブラウザ内に保存されます（<a href="/ja/privacy/">プライバシーポリシー</a>参照）。残したい内容は保存または印刷してください。</p>
<h2>2. 印刷用データ</h2>
<p>当サイトでは、印刷用のPDFデータも紹介・販売しています。内容、ページ数、用紙サイズ、価格は各商品ページに記載しています。商品はすべてデータでのお渡しで、郵送はありません。</p>
<h2>3. お支払い</h2>
<p>ご注文とお支払いは、各販売サービス（ココナラ、Creem、Gumroad）で行われ、決済・税金・領収書は各サービスの規約に従って処理されます。</p>
<h2>4. ご利用範囲</h2>
<p>購入したデータは、ご本人、ご家族、ご自身のクラスやグループの中で、何度でも印刷して使えます。データの全部または一部を転売・共有・アップロード・配布すること、ご自身の商品に使うことはできません。</p>
<p>無料ツールで作成したもの（ご自身のビンゴカードなど）は、自由に印刷・共有・利用できます。</p>
<h2>5. 返金</h2>
<p>データはすぐにお渡しする商品のため、購入後の返金はお受けしていません。詳しくは<a href="/ja/refund-policy/">返金ポリシー</a>をご覧ください。</p>
<h2>6. 免責</h2>
<p>当サイトとデータの内容が正確で正しく動作するよう努めていますが、利用によって生じた間接的な損害について責任を負いません。本規約は、適用される消費者保護法上のお客様の権利を制限するものではありません。</p>
<h2>7. 改定</h2>
<p>サイトや商品の変更に合わせて本規約を改定することがあります。最新の改定日はページ上部に記載します。購入時に有効だった規約がその購入に適用されます。</p>
<h2>8. お問い合わせ</h2>
<p>運営者：Stephen（bingocardgo.com）　連絡先：{MAIL}</p>
'''),
}

REFUND = {
"en": ("Refund Policy | bingocardgo – Printable PDF Purchases", "All sales of our printable PDF products are final. If a file is damaged or will not download, we send you a working copy.", f'''
<h1>Refund Policy</h1>
<p class="upd">{UPDATED["en"]}</p>
<h2>All sales are final</h2>
<p>Our products are digital files that you can download as soon as you pay. Because of this, we do not offer refunds, returns or exchanges once a purchase is complete, including if you change your mind.</p>
<p>Please read the product description (contents, number of pages, paper sizes) before you buy. If anything is unclear, email us first and we will answer before you purchase.</p>
<h2>If something is wrong with your files</h2>
<p>If a file is damaged, does not open, or the download link does not work, email {MAIL} with the email address you used to buy and the product name. We reply within 2 business days and send you a working copy. If you bought on Coconala, you can also contact us through Coconala messages.</p>
<h2>Your legal rights</h2>
<p>This policy does not affect any rights you have under the consumer laws of the country where you live.</p>
<h2>Contact</h2>
<p>{MAIL}</p>
'''),
"fr": ("Politique de remboursement | bingocardgo – fichiers PDF", "Les ventes de nos fichiers PDF à imprimer sont définitives. Si un fichier est endommagé ou ne se télécharge pas, nous t'envoyons une copie qui fonctionne.", f'''
<h1>Politique de remboursement</h1>
<p class="upd">{UPDATED["fr"]}</p>
<h2>Toutes les ventes sont définitives</h2>
<p>Nos produits sont des fichiers numériques que tu peux télécharger dès le paiement. Pour cette raison, nous ne proposons ni remboursement, ni retour, ni échange une fois l'achat effectué, y compris en cas de changement d'avis.</p>
<p>Lis la description du produit (contenu, nombre de pages, formats de papier) avant l'achat. Si quelque chose n'est pas clair, écris-nous d'abord : nous te répondrons avant que tu achètes.</p>
<h2>Si un fichier pose problème</h2>
<p>Si un fichier est endommagé, ne s'ouvre pas ou si le lien de téléchargement ne fonctionne pas, écris à {MAIL} en indiquant l'adresse e-mail utilisée pour l'achat et le nom du produit. Nous répondons sous 2 jours ouvrés et t'envoyons une copie qui fonctionne. Si tu as acheté sur Coconala, tu peux aussi nous écrire via la messagerie Coconala.</p>
<h2>Tes droits</h2>
<p>Cette politique ne limite pas les droits que te donne la loi applicable aux consommateurs dans ton pays.</p>
<h2>Contact</h2>
<p>{MAIL}</p>
'''),
"ja": ("返金ポリシー｜印刷用PDFデータの購入について｜bingocardgo", "印刷用PDFデータは購入後の返金をお受けしていません。データが開けない場合などは、正常なデータをお送りします。", f'''
<h1>返金ポリシー</h1>
<p class="upd">{UPDATED["ja"]}</p>
<h2>購入後の返金はお受けしていません</h2>
<p>当サイトの商品は、お支払い後すぐにダウンロードできるデータです。そのため、購入完了後の返金・返品・交換は、お客様のご都合による場合も含めてお受けしていません。</p>
<p>ご購入前に、商品の内容（収録内容、ページ数、用紙サイズ）をご確認ください。わからない点があれば、購入前にお問い合わせください。</p>
<h2>データに問題があった場合</h2>
<p>データが破損している、開けない、ダウンロードリンクが使えないといった場合は、購入時のメールアドレスと商品名を添えて {MAIL} までご連絡ください。2営業日以内に返信し、正常なデータをお送りします。ココナラで購入された場合は、ココナラのメッセージからもご連絡いただけます。</p>
<h2>法律上の権利</h2>
<p>本ポリシーは、お住まいの国の消費者保護法上の権利に影響するものではありません。</p>
<h2>お問い合わせ</h2>
<p>{MAIL}</p>
'''),
}

THANKS = {
"en": ("Thank you for your order | bingocardgo", "Your download link is on its way.", f'''
<h1>Thank you for your order!</h1>
<p class="q">Your download link is on its way to your inbox.</p>
<h2>Getting your files</h2>
<ul>
<li>The email with your download link usually arrives within a few minutes. If you can't find it, check your spam or promotions folder.</li>
<li>You can download the files again at any time from the payment provider's customer page, using the link in that email.</li>
<li>Most packs include two PDFs: US Letter and A4. Pick the one that matches your paper.</li>
</ul>
<h2>Printing tips</h2>
<ul>
<li>Print at 100% ("actual size"), not "fit to page".</li>
<li>Pages print well in color or in black and white, at home or at a print shop.</li>
</ul>
<h2>Need help?</h2>
<p>If a file doesn't open or the link doesn't work, email {MAIL} with the email you used to buy. We reply within 2 business days.</p>
<p class="nextp">While you're here: make a free <a href="/">2027 goal bingo card</a>, track your days with the <a href="/habit-tracker/">habit tracker</a>, or print a <a href="/2027-calendar-printable/">2027 calendar</a>.</p>
'''),
"fr": ("Merci pour ta commande | bingocardgo", "Ton lien de téléchargement arrive.", f'''
<h1>Merci pour ta commande !</h1>
<p class="q">Ton lien de téléchargement arrive dans ta boîte mail.</p>
<h2>Récupérer tes fichiers</h2>
<ul>
<li>L'e-mail avec ton lien de téléchargement arrive en général en quelques minutes. Si tu ne le trouves pas, regarde dans tes spams ou l'onglet Promotions.</li>
<li>Tu peux retélécharger les fichiers à tout moment depuis l'espace client du prestataire de paiement, avec le lien de cet e-mail.</li>
<li>Les cahiers contiennent deux PDF : A4 et US Letter. En France, choisis le format A4.</li>
</ul>
<h2>Conseils d'impression</h2>
<ul>
<li>Imprime à 100 % (« taille réelle »), pas « ajuster à la page ».</li>
<li>Les pages s'impriment bien en couleur ou en noir et blanc, chez toi ou en boutique.</li>
</ul>
<h2>Besoin d'aide ?</h2>
<p>Si un fichier ne s'ouvre pas ou si le lien ne fonctionne pas, écris à {MAIL} avec l'adresse e-mail utilisée pour l'achat. Nous répondons sous 2 jours ouvrés.</p>
<p class="nextp">Pendant que tu es là : crée ta <a href="/fr/">carte bingo 2027</a>, fais le point avec la <a href="/fr/roue-de-la-vie/">roue de la vie</a> ou lance le <a href="/fr/defi-52-semaines/">défi 52 semaines</a>.</p>
'''),
}

PAGE = '''<!DOCTYPE html>
<html lang="{lang}">
<head>
{analytics_top}
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
{hreflang}
<meta name="theme-color" content="#1f3a5f">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{fonts}" rel="stylesheet">
<style>
*{{box-sizing:border-box}}
body{{margin:0;font-family:{uifont};color:#1d232b;background:#f7f8fa;line-height:1.75}}
header{{background:#fff;border-bottom:1px solid #d6dde6}}
.wrap{{max-width:1080px;margin:0 auto;padding:0 18px}}
.top{{display:flex;align-items:center;justify-content:space-between;height:56px}}
.logo{{display:flex;align-items:center;gap:9px;text-decoration:none;font-family:"Fredoka",sans-serif;font-weight:600;font-size:22px;color:#1f3a5f}}.logo svg{{width:32px;height:32px}}.logo b{{color:#e2a33b;font-weight:600}}
.topr{{display:flex;align-items:center}}
.top nav{{display:flex;align-items:center}}
.top nav a{{color:#5b6672;text-decoration:none;margin-left:16px;font-size:14px;font-weight:700}}
.langs{{flex:none;display:flex;gap:2px;margin-left:16px;border:1.5px solid #d6dde6;border-radius:999px;padding:3px}}.langs a{{white-space:nowrap;font-family:"Fredoka",sans-serif;font-weight:600;font-size:13px;text-decoration:none;color:#5b6672;border-radius:999px;padding:3px 9px}}.langs a.on{{background:#1f3a5f;color:#fff}}
article{{background:#fff;border:1px solid #d6dde6;border-radius:12px;padding:28px 32px;margin:28px auto;max-width:780px}}
article h1{{font-size:30px;color:#1f3a5f;margin:0 0 14px;line-height:1.3}}
article h2{{font-size:19px;color:#1f3a5f;margin:26px 0 6px}}
article a{{color:#1f3a5f}}
article ul{{padding-left:1.3em}}
.q{{font-size:20px;font-weight:700;color:#1f3a5f}}
.sign{{font-weight:700;margin-top:18px}}
.nextp{{border-top:1px solid #e6eaef;padding-top:14px;margin-top:22px;color:#5b6672;font-size:15px}}
.upd{{color:#5b6672;font-size:14px;margin-top:-8px}}
footer{{color:#5b6672;font-size:13px;text-align:center;padding:10px 0 40px}}footer a{{color:#5b6672}}
@media (max-width:760px){{.top nav{{display:none}}article{{padding:20px 18px;margin:18px 0}}article h1{{font-size:24px}}}}
</style>
</head>
<body>
<header><div class="wrap top"><a class="logo" href="{home}" aria-label="bingocardgo">{logo}<span>bingocard<b>go</b></span></a><div class="topr"><nav>{nav}</nav>{langs}</div></div></header>
<main class="wrap"><article>{body}</article></main>
<footer>© bingocardgo.com · <a href="{about_url}">{about_label}</a> · <a href="{privacy_url}">{privacy_label}</a></footer>
{analytics_end}
</body>
</html>
'''

def url(code, kind):
    return PREFIX[code] + kind + "/"

def build(code, kind, data, langs=("en", "fr", "ja"), noindex=False):
    title, desc, body = data[code]
    canonical = SITE + url(code, kind)
    hreflang = "\n".join(f'<link rel="alternate" hreflang="{c}" href="{SITE}{url(c, kind)}">' for c in langs) + \
               f'\n<link rel="alternate" hreflang="x-default" href="{SITE}{url("en", kind)}">'
    nav = "".join(f'<a href="{h}">{t}</a>' for h, t in NAV[code])
    lab = {"en": "EN", "fr": "FR", "ja": "日本語"}
    langs = '<div class="langs">' + "".join(
        f'<a href="{url(c, kind)}" hreflang="{c}"{" class=\"on\"" if c == code else ""}>{lab[c]}</a>' for c in langs) + "</div>"
    html = PAGE.format(lang=code, analytics_top=ANALYTICS_TOP, analytics_end=ANALYTICS_END, title=title, desc=desc,
        canonical=canonical, hreflang=hreflang, fonts=FONTS[code], uifont=UIFONT[code], home=PREFIX[code], logo=LOGO,
        nav=nav, langs=langs, body=body, about_url=url(code, "about"), about_label=FOOT[code][0],
        privacy_url=url(code, "privacy"), privacy_label=FOOT[code][1])
    if noindex:
        html = html.replace('<meta name="viewport"', '<meta name="robots" content="noindex, follow">\n<meta name="viewport"', 1)
    out = os.path.join(ROOT, url(code, kind).strip("/"), "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(html)
    print("wrote", out)

for c in ("en", "fr", "ja"):
    build(c, "about", ABOUT)
    build(c, "privacy", PRIVACY)
    build(c, "terms", TERMS)
    build(c, "refund-policy", REFUND)
for c in ("en", "fr"):
    build(c, "thank-you", THANKS, langs=("en", "fr"), noindex=True)
