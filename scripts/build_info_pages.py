"""Build About and Privacy pages in EN / FR / JA.

    python3 scripts/build_info_pages.py .
"""
import os, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
SITE = "https://www.bingocardgo.com"
EMAIL = "shizukastephen@gmail.com"
UPDATED = {"en": "Last updated: 9 December 2026", "fr": "Dernière mise à jour : 9 décembre 2026", "ja": "最終更新日：2026年12月9日"}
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
"en": ("About bingocardgo", "Why bingocardgo exists: free, simple tools to set your goals for the year and check in on them, made by Stephen.", f'''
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
<p class="more">Other project by Stephen: <a href="https://hiragana-chart.com/">hiragana-chart.com</a>, free kana charts and games for learning Japanese.</p>
'''),
"fr": ("À propos de bingocardgo", "Pourquoi bingocardgo existe : des outils simples et gratuits pour fixer ses objectifs de l'année et les suivre, créés par Stephen.", f'''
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
<p class="more">Autre projet de Stephen : <a href="https://hiragana-chart.com/">hiragana-chart.com</a>, des tableaux de kana et des jeux gratuits pour apprendre le japonais.</p>
'''),
"ja": ("このサイトについて｜bingocardgo", "bingocardgoは、1年の目標を立てて見直すための無料ツールを集めたサイトです。運営：Stephen", f'''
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
"en": ("Privacy Policy | bingocardgo", "How bingocardgo handles your data: what stays in your browser, which analytics we use, and how to contact us.", f'''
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
<h2>3. Other services the site relies on</h2>
<ul>
<li><b>Vercel</b> hosts the site. Like any web server, it may log technical data such as your IP address and browser for security and performance.</li>
<li><b>Google Fonts</b> provides the fonts. Your browser requests them from Google's servers, which receive your IP address.</li>
<li><b>Gumroad</b> handles purchases of our printable pack. If you buy something, your payment and contact details are processed by Gumroad under <a href="https://gumroad.com/privacy" rel="nofollow">its own privacy policy</a>. We receive the order details Gumroad shares with sellers, such as your email address, and use them only to deliver your purchase and answer your questions.</li>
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
"fr": ("Politique de confidentialité | bingocardgo", "Comment bingocardgo traite tes données : ce qui reste dans ton navigateur, les outils de mesure d'audience utilisés et comment nous contacter.", f'''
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
<h2>3. Autres services utilisés par le site</h2>
<ul>
<li><b>Vercel</b> héberge le site. Comme tout serveur web, il peut enregistrer des données techniques (adresse IP, navigateur) pour la sécurité et les performances.</li>
<li><b>Google Fonts</b> fournit les polices. Ton navigateur les demande aux serveurs de Google, qui reçoivent ton adresse IP.</li>
<li><b>Gumroad</b> gère les achats de notre pack à imprimer. Si tu achètes, tes données de paiement et de contact sont traitées par Gumroad selon <a href="https://gumroad.com/privacy" rel="nofollow">sa propre politique de confidentialité</a>. Nous recevons les informations de commande que Gumroad transmet aux vendeurs, comme ton adresse e-mail, et nous les utilisons uniquement pour te livrer et répondre à tes questions.</li>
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
"ja": ("プライバシーポリシー｜bingocardgo", "bingocardgoでのデータの取り扱いについて。入力内容はブラウザ内に保存され、アクセス解析ツールを利用しています。", f'''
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
<h2>3. 当サイトが利用しているその他のサービス</h2>
<ul>
<li><b>Vercel</b>：サイトのホスティング。一般的なWebサーバーと同様に、セキュリティと性能のためにIPアドレスやブラウザなどの技術情報を記録することがあります。</li>
<li><b>Google Fonts</b>：フォントの提供。ブラウザがGoogleのサーバーからフォントを読み込む際、IPアドレスがGoogleに送られます。</li>
<li><b>Gumroad</b>：印刷用パックの販売。購入時の決済情報や連絡先はGumroadが<a href="https://gumroad.com/privacy" rel="nofollow">同社のプライバシーポリシー</a>に基づいて処理します。当サイトはGumroadから販売者に共有される注文情報（メールアドレスなど）を受け取り、商品のお届けとお問い合わせへの対応にのみ使用します。</li>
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
.top nav a{{color:#5b6672;text-decoration:none;margin-left:16px;font-size:14px;font-weight:700}}
.langs{{display:flex;gap:2px;margin-left:16px;border:1.5px solid #d6dde6;border-radius:999px;padding:3px}}.langs a{{font-family:"Fredoka",sans-serif;font-weight:600;font-size:13px;text-decoration:none;color:#5b6672;border-radius:999px;padding:3px 9px}}.langs a.on{{background:#1f3a5f;color:#fff}}
article{{background:#fff;border:1px solid #d6dde6;border-radius:12px;padding:28px 32px;margin:28px auto;max-width:780px}}
article h1{{font-size:30px;color:#1f3a5f;margin:0 0 14px;line-height:1.3}}
article h2{{font-size:19px;color:#1f3a5f;margin:26px 0 6px}}
article a{{color:#1f3a5f}}
.q{{font-size:20px;font-weight:700;color:#1f3a5f}}
.sign{{font-weight:700;margin-top:18px}}
.more{{border-top:1px solid #e6eaef;padding-top:14px;margin-top:22px;color:#5b6672;font-size:15px}}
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

def build(code, kind, data):
    title, desc, body = data[code]
    canonical = SITE + url(code, kind)
    hreflang = "\n".join(f'<link rel="alternate" hreflang="{c}" href="{SITE}{url(c, kind)}">' for c in ("en", "fr", "ja")) + \
               f'\n<link rel="alternate" hreflang="x-default" href="{SITE}{url("en", kind)}">'
    nav = "".join(f'<a href="{h}">{t}</a>' for h, t in NAV[code])
    lab = {"en": "EN", "fr": "FR", "ja": "日本語"}
    langs = '<div class="langs">' + "".join(
        f'<a href="{url(c, kind)}" hreflang="{c}"{" class=\"on\"" if c == code else ""}>{lab[c]}</a>' for c in ("en", "fr", "ja")) + "</div>"
    html = PAGE.format(lang=code, analytics_top=ANALYTICS_TOP, analytics_end=ANALYTICS_END, title=title, desc=desc,
        canonical=canonical, hreflang=hreflang, fonts=FONTS[code], uifont=UIFONT[code], home=PREFIX[code], logo=LOGO,
        nav=nav, langs=langs, body=body, about_url=url(code, "about"), about_label=FOOT[code][0],
        privacy_url=url(code, "privacy"), privacy_label=FOOT[code][1])
    out = os.path.join(ROOT, url(code, kind).strip("/"), "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(html)
    print("wrote", out)

for c in ("en", "fr", "ja"):
    build(c, "about", ABOUT)
    build(c, "privacy", PRIVACY)
