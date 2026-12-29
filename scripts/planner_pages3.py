"""Planner pages, batch 3: to do list (FR), 勉強計画表 (JA), 献立表 (JA), 習慣トラッカー (JA)."""
from planner_pages2 import month_opts

TODO_FR = dict(
    lang="fr", path="/fr/to-do-list/", app_name="To do list à imprimer",
    title="To do list à imprimer gratuite – modèle à remplir et à cocher (A4)",
    desc="To do list gratuite à remplir en ligne puis à imprimer : liste simple, par priorité (matrice d'Eisenhower), par jour de la semaine ou tâches + courses. Cases à cocher, A4, PDF.",
    h1="To do list à imprimer (gratuite)",
    lead=("Choisis un modèle de to do list, clique sur une ligne pour écrire tes tâches et coche-les quand c'est fait. Quatre modèles : liste simple, par priorité "
          "(urgent / important), par jour de la semaine, ou tâches + courses. Imprime-la sur une page A4 ou enregistre-la en PDF. "
          'Tout reste dans ce navigateur. Pour planifier la semaine heure par heure, utilise le <a href="/fr/semainier/">semainier</a>.'),
    controls=[dict(id="layout", label="Modèle", type="select", options=[("simple", "Liste simple"), ("prio", "Par priorité (Eisenhower)"),
                                                                     ("week", "Par jour de la semaine"), ("mix", "Tâches + courses")]),
              dict(id="date", label="Date", type="date")],
    cfg={"kind": "boxes", "key": "todo_fr", "sheetTitle": "To do list", "def": {"layout": "simple", "date": "TODAY"},
         "layouts": [
             {"id": "simple", "title": "To do list", "cols": 2, "rows": "minmax(0,3.4fr) minmax(0,0.8fr)",
              "boxes": [{"t": "À faire", "n": 24, "ck": True, "cols": 2, "span": 2}, {"t": "Priorité du jour", "n": 2, "ck": True}, {"t": "Notes", "n": 2}]},
             {"id": "prio", "title": "To do list par priorité", "cols": 2,
              "boxes": [{"t": "Urgent et important", "small": "à faire tout de suite", "n": 8, "ck": True},
                        {"t": "Important, pas urgent", "small": "à planifier", "n": 8, "ck": True},
                        {"t": "Urgent, pas important", "small": "à déléguer ou faire vite", "n": 8, "ck": True},
                        {"t": "Ni urgent ni important", "small": "à abandonner ?", "n": 8, "ck": True}]},
             {"id": "week", "title": "To do list de la semaine", "cols": 2,
              "boxes": [{"t": "Lundi", "n": 5, "ck": True}, {"t": "Mardi", "n": 5, "ck": True}, {"t": "Mercredi", "n": 5, "ck": True}, {"t": "Jeudi", "n": 5, "ck": True},
                        {"t": "Vendredi", "n": 5, "ck": True}, {"t": "Samedi", "n": 5, "ck": True}, {"t": "Dimanche", "n": 5, "ck": True}, {"t": "Cette semaine", "n": 5, "ck": True}]},
             {"id": "mix", "title": "To do list", "cols": 2, "rows": "minmax(0,1.6fr) minmax(0,1fr)",
              "boxes": [{"t": "À faire", "n": 12, "ck": True}, {"t": "Courses", "n": 12, "ck": True},
                        {"t": "Appels et mails", "n": 6, "ck": True}, {"t": "Notes", "n": 6}]}]},
    seo='''<section class="seo" id="how">
<h2>Quatre modèles de to do list</h2>
<table>
<tr><th>Modèle</th><th>Pour qui</th><th>Ce qu'il y a sur la feuille</th></tr>
<tr><td>Liste simple</td><td>Tout le monde, au quotidien</td><td>24 lignes à cocher sur deux colonnes, la priorité du jour et un peu de place pour les notes.</td></tr>
<tr><td>Par priorité</td><td>Quand il y a trop à faire</td><td>Quatre cases selon l'urgence et l'importance (la matrice d'Eisenhower).</td></tr>
<tr><td>Par jour de la semaine</td><td>Pour répartir les tâches</td><td>Une case par jour, du lundi au dimanche, et une case « Cette semaine » pour le reste.</td></tr>
<tr><td>Tâches + courses</td><td>Pour la maison et la famille</td><td>À faire, liste de courses, appels et mails, notes.</td></tr>
</table>
<p>Ce que tu écris dans un modèle reste enregistré quand tu passes à un autre : tu peux remplir la liste simple et la liste de courses sans rien perdre.</p>
</section>
<section class="seo">
<h2>Comment faire une to do list efficace</h2>
<ol>
<li><b>Vide ta tête d'abord.</b> Note tout ce qui te passe par l'esprit, même les petites choses : « racheter du dentifrice », « répondre à Julie ». Une fois écrit, tu n'as plus besoin d'y penser.</li>
<li><b>Écris des actions, pas des projets.</b> « Organiser les vacances » est trop vague pour être coché. « Comparer trois locations » ou « réserver le train » se font en une fois.</li>
<li><b>Choisis la priorité du jour.</b> Une ou deux tâches qui comptent vraiment. Fais-les en premier, avant les mails.</li>
<li><b>Regroupe les petites tâches.</b> Les appels, les courses, les papiers : fais-les à la suite, dans un même créneau.</li>
<li><b>Coche, puis recommence.</b> Le soir, reporte ce qui n'est pas fait sur la liste du lendemain, ou raye-le s'il n'est plus utile.</li>
</ol>
</section>
<section class="seo">
<h2>La matrice d'Eisenhower en pratique</h2>
<p>Le modèle « Par priorité » range chaque tâche dans l'une des quatre cases :</p>
<ul>
<li><b>Urgent et important</b> : à faire aujourd'hui. Une échéance, un problème à régler, un rendez-vous médical.</li>
<li><b>Important, pas urgent</b> : à planifier. C'est la case qui fait avancer tes projets et tes objectifs : sport, apprentissage, épargne, temps en famille. Donne une date à ces tâches dans ton <a href="/fr/semainier/">semainier</a>.</li>
<li><b>Urgent, pas important</b> : à déléguer ou à faire vite. Beaucoup de mails et de petites demandes arrivent ici.</li>
<li><b>Ni urgent ni important</b> : à abandonner. Si une tâche reste dans cette case semaine après semaine, raye-la sans regret.</li>
</ul>
<p>Le plus souvent, on passe trop de temps dans les cases « urgentes » et pas assez dans « important, pas urgent ». Essaie de faire au moins une tâche de cette case chaque jour.</p>
</section>
<section class="seo">
<h2>Idées d'utilisation</h2>
<h3>Au bureau</h3>
<p>Imprime une liste simple le lundi matin et garde-la à côté de ton clavier. Le vendredi, regarde ce qui est coché : c'est un bon résumé de ta semaine pour un point avec ton équipe.</p>
<h3>À la maison</h3>
<p>Le modèle « Tâches + courses » accroché sur le frigo sert à toute la famille : chacun ajoute ce qui manque, et la liste de courses part au supermarché avec toi.</p>
<h3>Pour les étudiants</h3>
<p>La to do list par jour aide à répartir les devoirs et les rendus de la semaine. Pour les révisions avant un examen, utilise le <a href="/fr/planning-de-revision/">planning de révision</a> avec son compte à rebours.</p>
<h3>Pour tes objectifs de l'année</h3>
<p>Une to do list règle les tâches du jour ; tes objectifs ont besoin d'une vue plus large. Note-les sur ta <a href="/fr/">carte bingo 2027</a>, puis ajoute chaque semaine une petite action qui t'en rapproche.</p>
<p>Tous les modèles gratuits sont réunis sur la page <a href="/fr/planificateurs/">planificateurs à imprimer</a>.</p>
</section>
''',
    faq=[("La to do list est-elle gratuite ?", "Oui. Tu peux la remplir, l'imprimer et l'enregistrer en PDF autant de fois que tu veux, sans inscription."),
         ("Puis-je imprimer une to do list vierge ?", "Oui. Choisis un modèle et imprime-le sans rien écrire : tu obtiens une liste à remplir à la main."),
         ("Ma liste est-elle enregistrée ?", "Oui, dans ce navigateur sur cet appareil. Chaque modèle garde ses propres tâches. Rien n'est envoyé sur un serveur."),
         ("Qu'est-ce que la matrice d'Eisenhower ?", "Une façon de trier ses tâches selon deux questions : est-ce urgent ? est-ce important ? Cela donne quatre cases : faire, planifier, déléguer, abandonner."),
         ("Comment cocher une tâche ?", "Touche ou clique sur la petite case devant la ligne. La tâche est barrée ; touche à nouveau pour la décocher."),
         ("Quel format ?", "A4 portrait sur une seule page. Le format US Letter est aussi disponible dans les options.")],
)

BENKYOU_JA = dict(
    lang="ja", path="/ja/benkyou-keikaku/", app_name="勉強計画表",
    title="勉強計画表 テンプレート（無料・印刷）｜定期テスト・受験・資格に使える1週間の計画",
    desc="勉強計画表を無料で作成・印刷。1週間の時間帯×曜日の表に勉強することを書き込み、試験日までのカウントダウン、今週の目標、テスト範囲のチェック表つき。A4・1枚でPDF保存も。登録不要。",
    h1="勉強計画表（無料テンプレート）",
    lead=("定期テスト・高校受験・大学受験・資格試験の1週間の勉強計画を、A4・1枚で作れます。時間帯と曜日の表に勉強する内容を書き込み、"
          "試験日を入れると「あと◯日」が表示されます。下の表ではテスト範囲を3回復習できたかチェックできます。時間帯は自由に変更可能。"
          '書いた内容はこのブラウザに保存されます。1日の流れを決めるなら<a href="/ja/1nichi-schedule/">1日のスケジュール表</a>もどうぞ。'),
    controls=[dict(id="start", label="週のはじまり", type="date"),
              dict(id="exam", label="試験日（任意）", type="date", hint="シートの上に「あと◯日」と表示されます。"),
              dict(id="rows", label="時間帯（1行に1つ）", type="textarea", rows=5, hint="例：朝（登校前）、放課後、夕食後、寝る前")],
    cfg={"kind": "grid", "key": "benkyou_ja", "sheetTitle": "勉強計画表", "exam": True, "corner": "時間帯",
         "rows": ["朝（登校前・出勤前）", "放課後・昼", "夕食前", "夕食後", "寝る前"], "def": {"start": "WEEK", "exam": ""},
         "hf": ["目標", "テスト・試験名"],
         "extra": [{"type": "lines", "t": "今週の目標", "n": 5, "ck": True},
                   {"type": "table", "t": "テスト範囲・復習チェック", "heads": ["教科・範囲", "1回目", "2回目", "3回目"], "w": ["55%"], "ck": [1, 2, 3], "n": 6}]},
    seo='''<section class="seo" id="how">
<h2>勉強計画表の作り方</h2>
<ol>
<li><b>ゴールを決める。</b>上の「目標」に、試験名と目標（例：「数学で80点」「英検2級に合格」）を書きます。試験日を入れると、シートの右上に「あと◯日」と表示されます。</li>
<li><b>やることを全部書き出す。</b>テスト範囲や問題集のページ、覚える単語の数など、試験までにやることを下の「テスト範囲・復習チェック」に書き出します。</li>
<li><b>1週間に割り振る。</b>時間帯×曜日の表に、いつ・何をやるかを書き込みます。「数学 問題集p.20〜25」のように、具体的に書くのがコツです。</li>
<li><b>今週の目標を決める。</b>その週に終わらせたいことを3〜5個書き、できたらチェックします。</li>
<li><b>週末に見直す。</b>できなかった分は翌週の計画に回し、新しい週のシートを印刷します。</li>
</ol>
<p>時間帯は、左の設定欄で自由に変えられます。学校や仕事の予定に合わせて「6:30〜7:00」「通学の電車」「部活のあと」など、実際に勉強できる時間を書いてください。</p>
</section>
<section class="seo">
<h2>3回復習で忘れにくくする</h2>
<p>一度覚えたことも、時間がたつと少しずつ忘れていきます。忘れにくくするには、間をあけて何度か復習するのが効果的です。下の「テスト範囲・復習チェック」は、1つの範囲を3回くり返すための表です。</p>
<table>
<tr><th>回</th><th>タイミングのめやす</th><th>やること</th></tr>
<tr><td>1回目</td><td>学習した翌日</td><td>ノートや教科書を見直し、問題を解き直す</td></tr>
<tr><td>2回目</td><td>1週間後</td><td>間違えた問題だけをもう一度解く</td></tr>
<tr><td>3回目</td><td>試験の数日前</td><td>全体を見直し、まだ不安なところを確認する</td></tr>
</table>
<p>□をタップするとチェックがつきます。印刷して手書きで使う場合も、復習が終わったら✓をつけていきましょう。</p>
</section>
<section class="seo">
<h2>場面別の使い方</h2>
<h3>中学生・高校生の定期テスト</h3>
<p>テストの2週間前から使うのがおすすめです。1週目は教科書とワークを1周、2週目は間違えた問題の解き直しと暗記に当てます。部活がある日は「寝る前」の15分で単語や漢字など短くできることを入れると、毎日続けやすくなります。</p>
<h3>高校受験・大学受験</h3>
<p>受験勉強は長期戦です。1週間の計画の中に、苦手科目の時間と、過去問を解く時間を決めておきましょう。週に半日は予定を入れない日をつくっておくと、遅れを取り戻す時間になります。</p>
<h3>社会人の資格試験</h3>
<p>平日は朝や通勤時間など短い時間に、休日はまとまった時間に問題演習を入れるのが現実的です。試験日を入れておくと「あと◯日」が毎回目に入り、ペース配分を意識しやすくなります。</p>
</section>
<section class="seo">
<h2>計画どおりに進めるコツ</h2>
<ul>
<li><b>詰め込みすぎない。</b>計画の8割くらいの量にしておくと、予定外のことがあっても崩れにくくなります。</li>
<li><b>苦手科目は集中できる時間に。</b>頭がすっきりしている朝や、夕食前に入れると効率が上がります。</li>
<li><b>休憩も予定に入れる。</b>45〜50分勉強したら5〜10分休む、など区切りを決めておきましょう。</li>
<li><b>睡眠時間を削らない。</b>眠っている間に覚えたことが整理されます。試験前日も、いつもどおりの時間に寝るのがおすすめです。</li>
</ul>
<p>1年の目標を立てるなら<a href="/ja/mandala-chart/">マンダラチャート</a>、試験が終わったら<a href="/ja/furikaeri-sheet/">振り返りシート</a>で次に向けたふりかえりもどうぞ。</p>
</section>
''',
    faq=[("無料で使えますか？", "はい、無料です。会員登録も不要で、何週分でも作成・印刷できます。"),
         ("時間帯を変えられますか？", "はい。左の設定欄の「時間帯」に1行に1つずつ書くと、表の行が変わります（最大12行）。"),
         ("試験日を入れるとどうなりますか？", "シートの右上に「あと◯日」と表示されます。試験日を過ぎると表示は消えます。"),
         ("書いた内容は保存されますか？", "はい、このブラウザ（この端末）にだけ保存されます。サーバーには送信されません。"),
         ("手書き用に印刷できますか？", "はい。何も書かずに印刷すれば、手書き用の勉強計画表になります。週のはじまりの日付を変えると、日付入りで印刷できます。"),
         ("スマホでも使えますか？", "はい。スマホでも書き込めます。印刷はPDFで保存してから、コンビニのネットプリントなどでもできます。")],
)

KONDATE_JA = dict(
    lang="ja", path="/ja/kondate/", app_name="献立表テンプレート",
    title="献立表 テンプレート（無料・印刷）｜1週間の献立と買い物リスト",
    desc="1週間の献立表を無料で作成・印刷。朝・昼（お弁当）・夜の献立を曜日ごとに書き込み、買い物リストと作りおきメモもA4・1枚にまとまります。PDF保存も。登録不要。",
    h1="献立表テンプレート（1週間・買い物リストつき）",
    lead=("1週間分の献立を、朝ごはん・昼ごはん（お弁当）・夜ごはんの表に書き込めます。下には買い物リスト（チェックつき）と作りおき・下ごしらえのメモ欄。"
          "行の項目は自由に変えられるので、夕食だけ・お弁当だけの献立表にもできます。A4・1枚で印刷して冷蔵庫に貼ったり、PDFで保存したりできます。"
          '食費の管理には<a href="/ja/kakeibo/">家計簿テンプレート</a>もどうぞ。'),
    controls=[dict(id="start", label="週のはじまり", type="date"),
              dict(id="rows", label="行の項目（1行に1つ）", type="textarea", rows=4, hint="例：夜ごはん、お弁当、おやつ、主菜・副菜・汁物")],
    cfg={"kind": "grid", "key": "kondate_ja", "sheetTitle": "1週間の献立表", "corner": "", "lw": "11%", "gridFlex": 1.6,
         "rows": ["朝ごはん", "昼ごはん・お弁当", "夜ごはん"], "def": {"start": "WEEK"},
         "extra": [{"type": "lines", "t": "買い物リスト", "n": 16, "ck": True, "cols": 2}, {"type": "lines", "t": "作りおき・下ごしらえ・メモ", "n": 8, "ck": True}]},
    seo='''<section class="seo" id="how">
<h2>1週間の献立の立て方</h2>
<ol>
<li><b>予定を確認する。</b>帰りが遅い日、お弁当がいる日、外食の日などを先に確認します。忙しい日は、作りおきや短時間でできるメニューにしておくと安心です。</li>
<li><b>主菜を先に決める。</b>肉・魚・卵・豆腐などのメインを、曜日ごとに偏らないように割り振ります。「月：鶏肉、火：魚、水：豚肉、木：卵、金：魚…」のように決めると考えやすくなります。</li>
<li><b>副菜と汁物を合わせる。</b>主菜が決まったら、野菜のおかずと汁物を組み合わせます。同じ野菜を2〜3日で使い切るようにすると、むだが出にくくなります。</li>
<li><b>買い物リストを作る。</b>献立から必要な材料を書き出し、冷蔵庫にあるものは外します。売り場ごと（野菜・肉魚・乳製品・調味料）にまとめて書くと、買い物が早く終わります。</li>
<li><b>作りおき・下ごしらえを決める。</b>週末にまとめて作るもの、野菜を切っておくものなどを下のメモ欄に書いておきます。</li>
</ol>
</section>
<section class="seo">
<h2>献立づくりを楽にするコツ</h2>
<ul>
<li><b>「定番の日」をつくる。</b>「金曜はカレー」「日曜は鍋」など、曜日ごとの定番を決めておくと、考える回数が減ります。</li>
<li><b>使い回せる食材を選ぶ。</b>キャベツ・玉ねぎ・にんじん・きのこなどは、炒め物・スープ・サラダと何にでも使えます。</li>
<li><b>リメイクを前提にする。</b>多めに作った煮物やカレーを、翌日のお弁当やうどんにアレンジすると、1食分の手間が浮きます。</li>
<li><b>完璧を目指さない。</b>冷凍食品やお惣菜の日があってもかまいません。続けることのほうが大切です。</li>
<li><b>献立表を残しておく。</b>印刷した献立表をファイルしておくと、次に迷ったときの「献立のネタ帳」になります。</li>
</ul>
</section>
<section class="seo">
<h2>使い方いろいろ</h2>
<h3>夕食だけの献立表</h3>
<p>左の設定欄の「行の項目」を「主菜」「副菜」「汁物」に変えると、夕食だけを詳しく書ける献立表になります。</p>
<h3>お弁当の献立表</h3>
<p>行の項目を「お弁当（夫）」「お弁当（子ども）」のように変えれば、家族のお弁当の献立表としても使えます。前の日の夕食のおかずをお弁当に回す計画も立てやすくなります。</p>
<h3>離乳食・幼児食の記録</h3>
<p>「朝」「昼」「夜」「新しく試した食材」のように行を変えると、離乳食のメニューや、初めて食べた食材の記録表としても使えます。</p>
<h3>食費の見直しに</h3>
<p>献立を決めてから買い物に行くと、ついで買いが減り、食費が安定しやすくなります。1か月の食費は<a href="/ja/kakeibo/">家計簿テンプレート</a>で予算と実績を比べてみてください。</p>
</section>
''',
    faq=[("無料で使えますか？", "はい、無料です。会員登録も不要で、何週分でも作成・印刷できます。"),
         ("行の項目を変えられますか？", "はい。左の設定欄の「行の項目」に1行に1つずつ書くと、表の行が変わります。夕食だけ、お弁当だけなどにもできます。"),
         ("買い物リストはチェックできますか？", "はい。□をタップするとチェックがつき、文字に線が引かれます。スマホを持って買い物に行くときにも便利です。"),
         ("書いた内容は保存されますか？", "はい、このブラウザ（この端末）にだけ保存されます。サーバーには送信されません。"),
         ("手書き用に印刷できますか？", "はい。何も書かずに印刷すれば、日付入りの手書き用献立表になります。"),
         ("日曜始まりにできますか？", "「週のはじまり」に日曜日の日付を選ぶと、日曜から土曜までの表になります。")],
)

TRACKER_JA = dict(
    lang="ja", path="/ja/shuukan-tracker/", app_name="習慣トラッカー",
    title="習慣トラッカー テンプレート（無料・印刷）｜1か月の習慣化チェックシート",
    desc="習慣トラッカー（習慣化チェックシート）を無料で作成・印刷。1か月の日付と曜日が入った表に習慣を書き、できた日をタップでチェック。達成日数を自動で数えます。A4・1枚でPDF保存も。登録不要。",
    h1="習慣トラッカー（1か月の習慣化チェックシート）",
    lead=("続けたい習慣を書き、できた日をタップすると●がつきます。1か月の日付と曜日は自動で入り、習慣ごとの達成日数も数えられます。"
          "習慣は最大12個まで。下には今月の目標とふりかえりの欄があります。A4・1枚で印刷して手帳や冷蔵庫に貼ったり、PDFで保存したりできます。"
          '書いた内容はこのブラウザに保存されます。1年の目標づくりには<a href="/ja/mandala-chart/">マンダラチャート</a>もどうぞ。'),
    controls=[dict(id="month", label="月", type="select", options=month_opts("ja")),
              dict(id="habits", label="習慣の数", type="select", options=[("5", "5個"), ("8", "8個"), ("10", "10個"), ("12", "12個")])],
    t={"goal": "今月の目標", "review": "今月のふりかえり"},
    cfg={"kind": "tracker", "key": "tracker_ja", "sheetTitle": "習慣トラッカー", "habits": 8, "def": {"month": "MONTH", "habits": "8"},
         "defHabits": ["早起き（6時）", "運動・散歩", "読書10分", "英語の勉強", "水を1.5L飲む", "日記を書く", "スマホは1日2時間まで", "ストレッチ", "23時までに寝る", "家計簿をつける", "", ""]},
    seo='''<section class="seo" id="how">
<h2>習慣トラッカーの使い方</h2>
<ol>
<li><b>月を選ぶ。</b>選んだ月の日付と曜日が自動で入ります。土曜・日曜は色が変わるので、週末に崩れやすい習慣もひと目でわかります。</li>
<li><b>習慣を書く。</b>左の列に、続けたい習慣を書きます。例が入っているので、クリックして自分の習慣に書き換えてください。習慣の数は5〜12個から選べます。</li>
<li><b>できた日をタップする。</b>その日に習慣ができたら、マスをタップすると●がつきます。もう一度タップすると消えます。右端に達成日数（例：12/31）が表示されます。</li>
<li><b>月末にふりかえる。</b>下の「今月のふりかえり」に、続いた習慣・続かなかった習慣と、その理由を書きます。来月の習慣を決めるヒントになります。</li>
</ol>
<p>紙で使いたい場合は、習慣を書いてから印刷し、できた日に色を塗ったりシールを貼ったりするのもおすすめです。</p>
</section>
<section class="seo">
<h2>習慣が続くコツ</h2>
<ul>
<li><b>小さく始める。</b>「毎日1時間運動」ではなく「毎日5分歩く」から始めます。かんたんすぎるくらいがちょうどいい大きさです。</li>
<li><b>具体的に書く。</b>「早起き」より「6時に起きる」、「読書」より「寝る前に10ページ読む」のように、できたかどうかがはっきりわかる書き方にします。</li>
<li><b>今ある習慣にくっつける。</b>「歯みがきのあとにストレッチ」「朝のコーヒーを飲みながら日記」など、すでにやっていることのあとに続けると忘れにくくなります。</li>
<li><b>習慣を増やしすぎない。</b>新しい習慣は2〜3個までにしておき、身についたら次を足していくのがおすすめです。</li>
<li><b>2日続けて休まない。</b>1日できない日があっても大丈夫。翌日にまた再開すれば、習慣は途切れません。</li>
</ul>
</section>
<section class="seo">
<h2>習慣の例</h2>
<table>
<tr><th>ジャンル</th><th>習慣の例</th></tr>
<tr><td>健康</td><td>6時に起きる、23時までに寝る、1日8,000歩、水を1.5L飲む、ストレッチ5分、お菓子は1日1回まで</td></tr>
<tr><td>学び</td><td>英単語10個、資格の問題を5問、読書10ページ、ニュースを1本読む</td></tr>
<tr><td>お金</td><td>家計簿をつける、コンビニに寄らない、お弁当を持っていく、500円玉貯金</td></tr>
<tr><td>暮らし</td><td>寝る前に5分片づけ、洗い物をためない、朝に窓を開ける、植物に水やり</td></tr>
<tr><td>こころ</td><td>日記を3行書く、スマホは1日2時間まで、感謝したことを1つ書く、10分散歩</td></tr>
</table>
<p>お金の習慣は<a href="/ja/kakeibo/">家計簿テンプレート</a>や<a href="/ja/fuutou-chokin/">封筒貯金シート</a>と組み合わせると、成果が見えやすくなります。</p>
</section>
<section class="seo">
<h2>1か月が終わったら</h2>
<p>達成日数が多かった習慣は、来月も続けて「当たり前」にしていきましょう。少なかった習慣は、時間帯を変える、量を減らす、ほかの習慣にくっつけるなど、やり方を変えてみます。</p>
<p>月ごとのシートを印刷してファイルしておくと、1年後には自分の習慣の記録になります。年末には<a href="/ja/furikaeri-sheet/">振り返りシート</a>で1年をふりかえり、来年の目標を<a href="/ja/">目標ビンゴ</a>にまとめるのもおすすめです。</p>
</section>
''',
    faq=[("無料で使えますか？", "はい、無料です。会員登録も不要で、何か月分でも作成・印刷できます。"),
         ("習慣はいくつまで書けますか？", "5個・8個・10個・12個から選べます。"),
         ("チェックした内容は保存されますか？", "はい、このブラウザ（この端末）にだけ保存されます。月ごとに別々に記録されるので、月を切り替えても前の月のチェックは残ります。"),
         ("手書き用に印刷できますか？", "はい。習慣だけ書いて（または空欄のまま）印刷すれば、手書きでチェックする習慣化シートになります。"),
         ("2026年12月から使えますか？", "はい。2026年12月から2027年12月まで選べます。"),
         ("スマホでも使えますか？", "はい。スマホでは表を横にスクロールしてチェックできます。毎日スマホでタップして記録するのもおすすめです。")],
)

PAGES = [TODO_FR, BENKYOU_JA, KONDATE_JA, TRACKER_JA]
