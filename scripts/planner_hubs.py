"""Hub pages listing every planner and printable on the site:
/planners/ (EN), /fr/planificateurs/ (FR), /ja/planner/ (JA)."""
import html, json
from planner_engine import head_html, header_html, faq_ld, ANALYTICS, UI

HUB_ALTS = [("en", "/planners/"), ("fr", "/fr/planificateurs/"), ("ja", "/ja/planner/"), ("x-default", "/planners/")]

HUB_CSS = r'''
.hub h2.hg{font-size:20px;color:#1f3a5f;margin:28px 0 10px}
.cards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.card{display:flex;flex-direction:column;gap:4px;background:#fff;border:1px solid var(--line);border-radius:12px;padding:14px 16px;text-decoration:none;color:var(--ink);transition:border-color .15s,box-shadow .15s}
.card:hover{border-color:#1f3a5f;box-shadow:0 4px 14px rgba(31,58,95,.10)}
.card b{font-family:HFONT;font-size:16px;color:#1f3a5f}
.card span{font-size:13px;color:var(--muted);line-height:1.5}
.card i{font-style:normal;font-size:11px;font-weight:800;color:#a07a24;letter-spacing:.04em}
@media (max-width:900px){.cards{grid-template-columns:1fr 1fr}}
@media (max-width:560px){.cards{grid-template-columns:1fr}}
'''

HUBS = {
"en": dict(
    path="/planners/", title="Free Printable Planners & Templates (Weekly, Budget, Reading Log…)",
    desc="Every free printable planner on bingocardgo in one place: weekly planner, monthly budget template, reading log, habit tracker, 2027 calendar, savings challenge and goal-setting sheets. Fill in online, print on one page.",
    h1="Free Printable Planners &amp; Templates",
    lead=("All the planners and printable templates on bingocardgo, grouped by what you want to plan. Each one can be filled in on screen and printed on one page "
          "(US Letter or A4), or printed blank to write by hand. Free, no sign-up, and what you type is saved only in your browser."),
    groups=[
        ("Plan your days and weeks", [
            ("/weekly-planner/", "Weekly planner", "Seven dated days, top 3 priorities and a to-do list on one page.", ""),
            ("/2027-calendar-printable/", "2027 calendar", "One month per page with US holidays, Sunday or Monday start, PDF.", ""),
            ("/habit-tracker/", "Habit tracker", "Monthly, yearly or 30-day layouts; tick the days and see your streaks.", "")]),
        ("Money", [
            ("/monthly-budget-template/", "Monthly budget template", "Income, bills, spending and savings with budget vs actual and automatic totals.", "NEW"),
            ("/savings-challenge/", "52 week savings challenge", "Tick off each week of 2027, or do the 100 envelope challenge.", "")]),
        ("Reading and learning", [
            ("/reading-log/", "Reading log", "Book log with dates, stars and notes, or a kids' daily log with minutes.", "NEW"),
            ("/reading-bingo-2027/", "Reading bingo 2027", "24 book prompts on a bingo card: a reading challenge for the year.", "")]),
        ("Goals for 2027", [
            ("/", "2027 goal bingo card", "Put 24 goals on a bingo card, then print it or save it as a wallpaper.", ""),
            ("/vision-board-maker/", "Vision board maker", "Templates with your own photos and words; wallpaper or A4.", ""),
            ("/wheel-of-life/", "Wheel of life", "Score 8 areas of life from 0 to 10 and set a goal for each.", ""),
            ("/wellness-wheel/", "Wellness wheel", "The 8 dimensions of wellness, scored and printed on one page.", ""),
            ("/word-of-the-year-generator/", "Word of the year", "Three questions, word ideas and a card for your 2027 word.", ""),
            ("/new-years-resolution-ideas/", "Resolution ideas", "150 New Year's resolution ideas in 10 categories.", ""),
            ("/bucket-list-ideas/", "Bucket list", "200 ideas and a numbered list of up to 100 to print.", "")]),
        ("Seasonal and party printables", [
            ("/st-patricks-day-bingo/", "St. Patrick's Day bingo", "Up to 30 different cards for class or party, with a caller list.", "NEW"),
            ("/easter-bingo/", "Easter bingo", "Easter words for kids, or an egg hunt and family-day set.", "NEW"),
            ("/valentines-bingo/", "Valentine's Day bingo", "Classroom words or a party set, 2 cards per page.", ""),
            ("/blank-bingo-card-template/", "Blank bingo card", "5×5, 4×4 or 3×3 cards to fill in yourself.", "")]),
    ],
    seo='''<section class="seo" id="how">
<h2>Which planner do you need?</h2>
<p>Most people do not need a thick planner with every possible page. Start with the one problem you want to solve this month, and use the sheet for that:</p>
<ul>
<li><b>"My week feels chaotic."</b> Print a <a href="/weekly-planner/">weekly planner</a> every Sunday. Write your three priorities first, then give each one a day.</li>
<li><b>"I don't know where my money goes."</b> Fill in the <a href="/monthly-budget-template/">monthly budget template</a> at the start of the month and the Actual column once a week. Saving for something specific? Add the <a href="/savings-challenge/">savings challenge</a>.</li>
<li><b>"I want to build a habit."</b> The <a href="/habit-tracker/">habit tracker</a> shows a whole month of ticks at a glance, which is often enough motivation on its own.</li>
<li><b>"I want to read more."</b> Keep a <a href="/reading-log/">reading log</a> and set a yearly goal at the top. For variety, use the <a href="/reading-bingo-2027/">reading bingo card</a>.</li>
<li><b>"I want this year to be different."</b> Start with the big picture: the <a href="/wheel-of-life/">wheel of life</a> to see which areas need attention, then a <a href="/">goal bingo card</a> or a <a href="/vision-board-maker/">vision board</a> for the goals themselves.</li>
</ul>
</section>
<section class="seo">
<h2>How the printable planners work</h2>
<p>Every planner on this page is a single sheet. Click any line and type: the text stays where you put it, tick boxes can be ticked, and totals in the budget and reading log are added up for you. Your sheet is saved automatically in your browser, so you can close the page and come back later on the same device.</p>
<p>When the sheet is ready, press Print. Each planner is laid out to fit one portrait page of US Letter or A4; choose the paper size in the options first. To keep a digital copy, choose "Save as PDF" as the printer in the print window. To print a blank template for writing by hand, clear the sheet (or don't fill it in) and print.</p>
<p>Nothing you write is uploaded. That keeps your budget numbers and notes private, but it also means the sheet lives in one browser: print or save a PDF if you want it on another device.</p>
</section>
<section class="seo">
<h2>Build a simple planning routine</h2>
<p>A planner works when it is used a little and often. A routine that many people can keep:</p>
<table>
<tr><th>When</th><th>What</th><th>Sheet</th></tr>
<tr><td>Start of the year</td><td>Choose a few goals and a word for the year</td><td><a href="/">Goal bingo</a>, <a href="/word-of-the-year-generator/">word of the year</a></td></tr>
<tr><td>Start of each month</td><td>Plan the money; pick the habits to track</td><td><a href="/monthly-budget-template/">Budget</a>, <a href="/habit-tracker/">habit tracker</a></td></tr>
<tr><td>Every Sunday (15 min)</td><td>Look back at last week, plan the next</td><td><a href="/weekly-planner/">Weekly planner</a></td></tr>
<tr><td>Every day (2 min)</td><td>Tick habits, log what you read</td><td><a href="/habit-tracker/">Habit tracker</a>, <a href="/reading-log/">reading log</a></td></tr>
<tr><td>Mid-year and December</td><td>Score your life areas again and compare</td><td><a href="/wheel-of-life/">Wheel of life</a></td></tr>
</table>
<p>Keep the printed sheets together in a folder or binder. By December, you have a full record of your year without having kept a diary.</p>
</section>
<section class="seo">
<h2>Printables for parties and the classroom</h2>
<p>Besides planners, bingocardgo makes bingo cards for the holidays of the year: <a href="/valentines-bingo/">Valentine's Day</a> in February, <a href="/st-patricks-day-bingo/">St. Patrick's Day</a> in March and <a href="/easter-bingo/">Easter</a> in spring, plus <a href="/new-years-eve-bingo/">New Year's Eve</a> and <a href="/couples-bingo/">couples bingo</a>. Each generator makes up to 30 different cards so players don't all win at once, and the classroom sets come with a caller list. For any other theme, use the <a href="/blank-bingo-card-template/">blank bingo card template</a>.</p>
<p>Planners are also available in other languages: in French, a <a href="/fr/semainier/">semainier</a> and a <a href="/fr/planning-de-revision/">planning de révision</a>; in Japanese, a <a href="/ja/1nichi-schedule/">daily schedule</a>, a <a href="/ja/kakeibo/">household budget book</a> and <a href="/ja/furikaeri-sheet/">reflection sheets</a>.</p>
</section>
''',
    faq=[("Are these planners really free?", "Yes. Every planner and template on this page is free to fill in, print and save as a PDF, with no sign-up and no watermark."),
         ("Can I print the planners blank?", "Yes. Open a planner, choose the options (dates, paper size), and print without filling it in to get a template for writing by hand."),
         ("Do they fit on US Letter and A4?", "Yes. Each planner is one portrait page; choose US Letter or A4 in its options before printing."),
         ("Where is my data saved?", "Only in your browser, on your device. Nothing is sent to a server. Print or save a PDF to keep a copy or move it to another device."),
         ("Can I use them on my phone?", "Yes. You can fill in the sheets on a phone or tablet. For printing, save a PDF and print it from your phone or computer.")]),
"fr": dict(
    path="/fr/planificateurs/", title="Planificateurs et modèles à imprimer gratuits (semainier, révisions…)",
    desc="Tous les planificateurs gratuits de bingocardgo au même endroit : semainier, planning de révision, défi 52 semaines, roue de la vie, vision board et bingo 2027. À remplir en ligne et à imprimer sur une page.",
    h1="Planificateurs et modèles à imprimer gratuits",
    lead=("Tous les plannings et modèles à imprimer de bingocardgo, classés selon ce que tu veux organiser. Chacun se remplit à l'écran et s'imprime sur une page A4, "
          "ou s'imprime vierge pour l'écrire à la main. Gratuit, sans inscription, et ce que tu écris reste uniquement dans ton navigateur."),
    groups=[
        ("Organiser ta semaine", [
            ("/fr/semainier/", "Semainier", "Les 7 jours datés, tes 3 priorités et une liste à faire sur une page A4.", "NOUVEAU"),
            ("/fr/to-do-list/", "To do list", "Liste simple, par priorité, par jour ou tâches + courses, avec cases à cocher.", "NOUVEAU")]),
        ("Études et examens", [
            ("/fr/planning-de-revision/", "Planning de révision", "Créneaux sur 7 jours, compte à rebours jusqu'à l'examen et suivi des révisions.", "NOUVEAU")]),
        ("Argent", [
            ("/fr/defi-52-semaines/", "Défi 52 semaines", "Coche chaque semaine de 2027, ou fais le défi des 100 enveloppes.", "")]),
        ("Objectifs 2027", [
            ("/fr/", "Carte bingo 2027", "24 objectifs sur une carte bingo, à imprimer ou en fond d'écran.", ""),
            ("/fr/roue-de-la-vie/", "Roue de la vie", "Note 8 domaines de ta vie de 0 à 10 et fixe un objectif pour chacun.", ""),
            ("/fr/vision-board/", "Vision board 2027", "Modèles avec tes photos et tes mots, en fond d'écran ou en A4.", "")]),
        ("Fêtes et soirées", [
            ("/fr/bingo-nouvel-an/", "Bingo du Nouvel An", "Jusqu'à 30 cartes différentes pour le réveillon, 2 par page.", "")]),
    ],
    seo='''<section class="seo" id="how">
<h2>Quel planning choisir ?</h2>
<p>Pas besoin d'un gros agenda avec des dizaines de pages. Commence par le problème que tu veux régler ce mois-ci et utilise la feuille qui y répond :</p>
<ul>
<li><b>« Mes semaines partent dans tous les sens. »</b> Imprime un <a href="/fr/semainier/">semainier</a> chaque dimanche. Note d'abord tes trois priorités, puis donne un jour à chacune.</li>
<li><b>« J'ai des examens qui arrivent. »</b> Le <a href="/fr/planning-de-revision/">planning de révision</a> répartit les matières sur la semaine, affiche le compte à rebours jusqu'au jour J et t'aide à revoir chaque chapitre au bon moment.</li>
<li><b>« J'ai mille petites choses à faire. »</b> Vide ta tête sur une <a href="/fr/to-do-list/">to do list</a>, puis trie avec le modèle par priorité : urgent, important, à déléguer, à abandonner.</li>
<li><b>« Je n'arrive pas à mettre de côté. »</b> Le <a href="/fr/defi-52-semaines/">défi 52 semaines</a> transforme l'épargne en petit jeu : une case à cocher par semaine.</li>
<li><b>« Je veux que cette année soit différente. »</b> Fais d'abord le point avec la <a href="/fr/roue-de-la-vie/">roue de la vie</a>, puis note tes objectifs sur ta <a href="/fr/">carte bingo 2027</a> ou ton <a href="/fr/vision-board/">vision board</a>.</li>
</ul>
</section>
<section class="seo">
<h2>Comment fonctionnent les plannings à imprimer</h2>
<p>Chaque planning est une seule feuille. Clique sur une ligne et écris : le texte reste à sa place, les cases se cochent d'un clic, et la feuille est enregistrée automatiquement dans ton navigateur. Tu peux fermer la page et revenir plus tard sur le même appareil.</p>
<p>Quand la feuille est prête, clique sur Imprimer. Chaque planning tient sur une page A4 en portrait (le format US Letter est aussi proposé). Pour en garder une copie numérique, choisis « Enregistrer au format PDF » comme imprimante. Pour un modèle vierge à remplir à la main, imprime simplement la feuille sans rien écrire.</p>
<p>Rien de ce que tu écris n'est envoyé sur un serveur. Tes notes restent privées, mais la feuille ne vit que dans ce navigateur : imprime-la ou enregistre un PDF pour la retrouver ailleurs.</p>
</section>
<section class="seo">
<h2>Une routine simple pour t'organiser</h2>
<table>
<tr><th>Quand</th><th>Quoi</th><th>Feuille</th></tr>
<tr><td>Début d'année</td><td>Choisir quelques objectifs</td><td><a href="/fr/">Bingo 2027</a>, <a href="/fr/vision-board/">vision board</a></td></tr>
<tr><td>Chaque dimanche (15 min)</td><td>Faire le bilan de la semaine passée, préparer la suivante</td><td><a href="/fr/semainier/">Semainier</a></td></tr>
<tr><td>Chaque semaine</td><td>Mettre de côté et cocher sa case</td><td><a href="/fr/defi-52-semaines/">Défi 52 semaines</a></td></tr>
<tr><td>Période d'examens</td><td>Répartir les révisions, revoir à J+1, J+3, J+7</td><td><a href="/fr/planning-de-revision/">Planning de révision</a></td></tr>
<tr><td>En juin et en décembre</td><td>Refaire sa roue de la vie et comparer</td><td><a href="/fr/roue-de-la-vie/">Roue de la vie</a></td></tr>
</table>
<p>Range les feuilles imprimées dans une pochette. En décembre, tu auras un vrai journal de ton année, sans avoir tenu de journal.</p>
</section>
<section class="seo">
<h2>Pour les fêtes</h2>
<p>En plus des plannings, bingocardgo crée des cartes bingo pour les soirées : le <a href="/fr/bingo-nouvel-an/">bingo du Nouvel An</a> fait jusqu'à 30 cartes différentes pour que tout le monde ne gagne pas en même temps. D'autres outils existent aussi en anglais, comme le <a href="/monthly-budget-template/">monthly budget template</a> (budget mensuel) et le <a href="/reading-log/">reading log</a> (carnet de lecture).</p>
<p>Pour les petites tâches du quotidien, la <a href="/fr/to-do-list/">to do list à imprimer</a> propose quatre modèles : liste simple, par priorité (matrice d'Eisenhower), par jour de la semaine, ou tâches + courses. Elle fonctionne comme les autres : tu la remplis à l'écran ou à la main, tu l'imprimes, et tu la gardes sous les yeux.</p>
<p>Chaque outil est pensé pour être simple : une page, quelques options, et le reste c'est toi qui l'écris. Si tu as une idée de planning qui te manque, écris-nous à support@bingocardgo.com.</p>
</section>
''',
    faq=[("Ces plannings sont-ils vraiment gratuits ?", "Oui. Tous les plannings et modèles de cette page sont gratuits à remplir, imprimer et enregistrer en PDF, sans inscription et sans filigrane."),
         ("Puis-je les imprimer vierges ?", "Oui. Ouvre un planning, choisis les options (dates, papier) et imprime-le sans le remplir pour obtenir un modèle à écrire à la main."),
         ("Quel format de papier ?", "A4 portrait, sur une seule page. Le format US Letter est aussi disponible dans les options."),
         ("Où sont enregistrées mes données ?", "Uniquement dans ton navigateur, sur ton appareil. Rien n'est envoyé sur un serveur."),
         ("Puis-je les utiliser sur téléphone ?", "Oui, les feuilles se remplissent aussi sur téléphone et tablette. Pour imprimer, enregistre un PDF.")]),
"ja": dict(
    path="/ja/planner/", title="無料で使える計画表・テンプレート一覧（印刷・PDF）｜スケジュール表・家計簿・振り返りシート",
    desc="bingocardgoの無料の計画表・テンプレートをまとめて紹介。1日のスケジュール表、家計簿、振り返りシート、マンダラチャート、封筒貯金、2027年カレンダーなど。画面で書き込んでA4・1枚で印刷できます。",
    h1="無料で使える計画表・テンプレート一覧",
    lead=("bingocardgoの計画表と印刷用テンプレートを、目的別にまとめました。どれも画面で書き込んでA4・1枚で印刷でき、何も書かずに印刷すれば手書き用のテンプレートになります。"
          "無料・登録不要で、書いた内容はお使いのブラウザにだけ保存されます。"),
    groups=[
        ("1日・1週間の計画", [
            ("/ja/1nichi-schedule/", "1日のスケジュール表", "縦型の時間割タイプと24時間の円グラフ。社会人・受験生・夏休みの例つき。", "NEW"),
            ("/ja/shuukan-tracker/", "習慣トラッカー", "1か月の習慣化チェックシート。達成日数を自動で数えます。", "NEW"),
            ("/ja/2027-calendar/", "2027年カレンダー", "A4横・1か月1ページ、祝日つき。PDFで12か月まとめて保存。", "")]),
        ("勉強と暮らし", [
            ("/ja/benkyou-keikaku/", "勉強計画表", "定期テスト・受験・資格の1週間の計画。試験日までのカウントダウンつき。", "NEW"),
            ("/ja/kondate/", "献立表", "1週間の朝・昼・夜の献立と、チェックできる買い物リスト。", "NEW")]),
        ("お金", [
            ("/ja/kakeibo/", "家計簿テンプレート", "収入・固定費・変動費・貯金の予算と実績を自動計算。", "NEW"),
            ("/ja/fuutou-chokin/", "封筒貯金シート", "目的別の封筒ラベルと計画表、100封筒チャレンジの記録表。", ""),
            ("/ja/otoshidama/", "お年玉の相場", "学年別の相場と、人数から合計金額を計算。", "")]),
        ("ふりかえりと目標", [
            ("/ja/furikaeri-sheet/", "振り返りシート", "KPT・YWT・1週間・1か月・1年の5種類。", "NEW"),
            ("/ja/mandala-chart/", "マンダラチャート", "9×9の目標達成シートをオンラインで作成。記入例つき。", ""),
            ("/ja/", "目標ビンゴ 2027", "1年の目標を24マスのビンゴカードに。", ""),
            ("/ja/vision-board/", "ビジョンボード", "写真と言葉でつくる、スマホ待ち受けやA4印刷用のボード。", ""),
            ("/ja/kotoshi-no-houfu/", "今年の抱負 例文100", "場面と長さに合わせた抱負の例文と、A4の抱負シート。", ""),
            ("/ja/yaritaikoto-list/", "やりたいことリスト100", "150個の例から選んでつくる100項目のリスト。", "")]),
        ("イベント", [
            ("/ja/bonenkai-bingo/", "忘年会ビンゴ", "1〜100枚まですべて違う数字のビンゴカードを印刷。", "")]),
    ],
    seo='''<section class="seo" id="how">
<h2>目的別のおすすめ</h2>
<ul>
<li><b>毎日を整えたい</b>：<a href="/ja/1nichi-schedule/">1日のスケジュール表</a>で、起床から就寝までの流れを決めます。平日用と休日用を1枚ずつ作って印刷しておくと便利です。</li>
<li><b>テストや資格の勉強を進めたい</b>：<a href="/ja/benkyou-keikaku/">勉強計画表</a>に1週間の勉強を割り振り、試験日までの日数を確認しながら進めます。</li>
<li><b>習慣を身につけたい</b>：<a href="/ja/shuukan-tracker/">習慣トラッカー</a>で、できた日に●をつけていきます。1か月の記録が目に見えると続けやすくなります。</li>
<li><b>毎日のごはんづくりを楽にしたい</b>：<a href="/ja/kondate/">献立表</a>で1週間分の献立と買い物リストをまとめて作ります。</li>
<li><b>お金の流れをつかみたい</b>：<a href="/ja/kakeibo/">家計簿テンプレート</a>に月の予算を入れ、週に1回実績を記入します。旅行や車検など目的別に貯めるなら<a href="/ja/fuutou-chokin/">封筒貯金</a>も。</li>
<li><b>仕事や勉強を見直したい</b>：<a href="/ja/furikaeri-sheet/">振り返りシート</a>のKPTやYWTで、うまくいったこと・次に試すことを整理します。</li>
<li><b>1年の目標を立てたい</b>：大きな目標を<a href="/ja/mandala-chart/">マンダラチャート</a>で81マスに分解するか、<a href="/ja/">目標ビンゴ</a>で24個の目標を楽しく管理します。</li>
</ul>
</section>
<section class="seo">
<h2>計画表テンプレートの使い方</h2>
<p>どの計画表も、1枚のシートになっています。行をクリックするとそのまま書き込め、□はタップするとチェックがつきます。家計簿は金額を入れると合計や差額が自動で計算されます。書いた内容はブラウザに自動で保存されるので、ページを閉じても同じ端末なら続きから書けます。</p>
<p>書き終わったら「印刷する・PDFで保存」を押してください。A4・縦1枚に収まるように作ってあります。印刷画面でプリンターを「PDFに保存」にすると、PDFファイルとして保存できます。手書きで使いたいときは、何も書かずにそのまま印刷してください。</p>
<p>入力した内容はサーバーに送信されません。家計簿の金額などを人に見られる心配はありませんが、別の端末では表示されないので、残したいときは印刷するかPDFで保存しておきましょう。</p>
</section>
<section class="seo">
<h2>続けやすい計画のリズム</h2>
<table>
<tr><th>タイミング</th><th>やること</th><th>使うシート</th></tr>
<tr><td>年のはじめ</td><td>1年の目標を決める</td><td><a href="/ja/mandala-chart/">マンダラチャート</a>、<a href="/ja/">目標ビンゴ</a></td></tr>
<tr><td>月のはじめ</td><td>今月の予算を決める</td><td><a href="/ja/kakeibo/">家計簿</a></td></tr>
<tr><td>毎日</td><td>1日の予定を確認する</td><td><a href="/ja/1nichi-schedule/">1日のスケジュール表</a></td></tr>
<tr><td>週末・月末</td><td>できたこと・次にやることを書く</td><td><a href="/ja/furikaeri-sheet/">振り返りシート</a></td></tr>
<tr><td>年末</td><td>1年をふりかえり、来年の目標を考える</td><td><a href="/ja/furikaeri-sheet/">振り返りシート（1年）</a>、<a href="/ja/kotoshi-no-houfu/">今年の抱負</a></td></tr>
</table>
<p>印刷したシートはファイルにまとめておくと、1年分の記録になります。年末のふりかえりのときに見返すと、思っていた以上にいろいろなことをしてきたと気づけるはずです。</p>
</section>
<section class="seo">
<h2>そのほかの無料ツール</h2>
<p>忘年会や新年会には、1〜100枚まですべて違うカードを作れる<a href="/ja/bonenkai-bingo/">忘年会ビンゴ</a>が使えます。お正月の準備には<a href="/ja/otoshidama/">お年玉の相場</a>、1年の予定には<a href="/ja/2027-calendar/">2027年カレンダー</a>もどうぞ。</p>
<p>英語版では、週の予定を立てる<a href="/weekly-planner/">ウィークリープランナー</a>、読んだ本を記録する<a href="/reading-log/">読書記録（Reading log）</a>なども公開しています。ほしい計画表があれば、support@bingocardgo.com までお気軽にお知らせください。</p>
</section>
''',
    faq=[("本当に無料ですか？", "はい。このページで紹介しているテンプレートは、すべて無料で書き込み・印刷・PDF保存ができます。会員登録も不要です。"),
         ("手書き用に印刷できますか？", "はい。何も書かずに印刷すれば、手書き用のテンプレートとして使えます。"),
         ("用紙のサイズは？", "A4縦・1枚に収まります。米国のレターサイズも選べます（カレンダーはA4横）。"),
         ("書いた内容はどこに保存されますか？", "お使いのブラウザ（端末）にだけ保存されます。サーバーには送信されません。"),
         ("スマホでも使えますか？", "はい、スマホやタブレットでも書き込めます。印刷はPDFで保存してから行ってください。")]),
}


def hub_page(lang):
    h = HUBS[lang]
    path = h["path"]
    ui = UI[lang]
    items = [(p, n, d) for _, its in h["groups"] for p, n, d, _ in its]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "name": html.unescape(h["h1"]), "description": h["desc"], "inLanguage": lang,
         "mainEntity": {"@type": "ItemList", "itemListElement": [
             {"@type": "ListItem", "position": i + 1, "name": n, "url": "https://www.bingocardgo.com" + p} for i, (p, n, d) in enumerate(items)]}},
        faq_ld(h["faq"])]}
    groups = "".join(f'<h2 class="hg">{g}</h2>\n<div class="cards">' + "".join(
        f'<a class="card" href="{p}">' + (f"<i>{tag}</i>" if tag else "") + f'<b>{n}</b><span>{d}</span></a>' for p, n, d, tag in its) + "</div>\n"
        for g, its in h["groups"])
    body = f'''<main class="wrap hub">
<h1>{h["h1"]}</h1>
<p class="lead">{h["lead"]}</p>
{groups}
{h["seo"]}
<section class="seo" id="faq">
<h2>{ui["faq"]}</h2>
''' + "".join(f"<h3>{q}</h3>\n<p>{a}</p>\n" for q, a in h["faq"]) + "</section>\n</main>\n"
    return (head_html(lang, path, h["title"], h["desc"], HUB_ALTS, ld, HUB_CSS) + header_html(lang, path, HUB_ALTS) + body +
            f'<footer class="sf"></footer>\n{ANALYTICS}\n</body>\n</html>\n')


PAGES = [(HUBS[l]["path"], hub_page) for l in ("en", "fr", "ja")]
