"""Planner pages, batch 1: weekly planner (EN), semainier (FR),
1日のスケジュール表 (JA), planning de révision (FR)."""

WEEK_ALTS = [("en", "/weekly-planner/"), ("fr", "/fr/semainier/"), ("x-default", "/weekly-planner/")]

WEEKLY_EN = dict(
    lang="en", path="/weekly-planner/", alts=WEEK_ALTS, app_name="Printable Weekly Planner",
    title="Weekly Planner Printable – Free Template to Fill In Online (Letter & A4)",
    desc="Free printable weekly planner: pick the week, type your plans into the 7 days, top 3 priorities and to-do list, then print it on one page (Letter or A4) or save a PDF.",
    h1="Free Printable Weekly Planner",
    lead=("A one-page weekly planner template: choose the week, then click any line to write your plans for each day, your top 3 priorities and a to-do list. "
          "The dates fill in by themselves, Monday or Sunday start. Print it on US Letter or A4, or save it as a PDF from the print window. "
          'Your plan is saved in this browser. Planning the whole year? Use the <a href="/2027-calendar-printable/">2027 calendar</a> and the <a href="/habit-tracker/">habit tracker</a>.'),
    controls=[dict(id="start", label="Week starting", type="date"),
              dict(id="wk", label="Week starts on", type="select", options=[("mon", "Monday"), ("sun", "Sunday")])],
    cfg=dict(kind="week", key="weekly_en", sheetTitle="Weekly Planner", dayLines=6, dayCk=False, def_=None,
             **{"def": {"wk": "mon", "start": "WEEK"}}),
    seo='''<section class="seo" id="how">
<h2>How to use this weekly planner</h2>
<p>Set aside 15 minutes once a week, on Sunday evening or Monday morning, and fill in the sheet in this order:</p>
<ol>
<li><b>Write your top 3 for the week.</b> These are the three things that would make the week a success even if nothing else got done: send the report, book the dentist, finish chapter four. Keep them short and concrete.</li>
<li><b>Put fixed things in the days.</b> Meetings, classes, appointments, birthdays, the school run, a bill that is due. These are the parts of the week you cannot move.</li>
<li><b>Give each top-3 item a day.</b> Look for the day with the most free space and write the task there, with a time if it helps. A priority without a day tends to slide to next week.</li>
<li><b>List the rest under "To do".</b> Small tasks that can happen any day go in the to-do box. Tick them as you go.</li>
<li><b>Use "Notes" for what doesn't fit.</b> Ideas, a shopping list, phone numbers, things to remember for next week.</li>
</ol>
<p>During the week, keep the sheet where you see it: on the fridge, next to your laptop, in the front of a binder. At the end of the week, look at what is not ticked and decide: move it to next week, give it to someone else, or drop it.</p>
</section>
<section class="seo">
<h2>What is on the sheet</h2>
<table>
<tr><th>Part</th><th>What to write</th></tr>
<tr><td>Week dates</td><td>Filled in from the week you choose. Change "Week starts on" for a Sunday-to-Saturday week.</td></tr>
<tr><td>Top 3 this week</td><td>Your three priorities, with tick boxes.</td></tr>
<tr><td>Notes</td><td>Three free lines for reminders or ideas.</td></tr>
<tr><td>Seven day boxes</td><td>Six lines per day, with the weekday and the date. Saturday and Sunday are marked in a different color.</td></tr>
<tr><td>To do</td><td>Six lines with tick boxes for tasks without a fixed day.</td></tr>
</table>
<p>Everything fits on one portrait page. On screen you can type as much as you like in a line; on paper, short entries read best, so keep each line to a few words.</p>
</section>
<section class="seo">
<h2>Ideas for different weeks</h2>
<h3>Work week</h3>
<p>Write meetings with their time at the start of the line ("10:00 team call"), and block an hour or two for your top-3 work in the mornings, when most people have the most focus. Use the to-do box for emails and calls that take less than 15 minutes.</p>
<h3>Students</h3>
<p>Put classes and due dates in the days first, then plan study sessions backwards from each test. A line such as "Bio: chapter 3 flashcards" is easier to start than "study biology". The weekend boxes are a good place for longer revision.</p>
<h3>Family and home</h3>
<p>Use one line per person for after-school activities, and write meals for the evening in the last line of each day. The notes box works as a shopping list. If several people use the same sheet, print it and put it on the fridge with a pen next to it.</p>
<h3>Goals and habits</h3>
<p>If you set goals for 2027, the weekly planner is where they turn into action. Pick one goal from your <a href="/">goal bingo card</a> and give it a slot this week. For things you want to do every day (a walk, reading, water), the <a href="/habit-tracker/">habit tracker</a> works better than writing the same line seven times.</p>
</section>
<section class="seo">
<h2>Weekly planner tips that actually help</h2>
<ul>
<li><b>Plan less than you think you can do.</b> A day filled to the last line leaves no room for the unexpected. Leave at least one or two lines empty each day.</li>
<li><b>One task, one line.</b> "Clean the house" is a project; "Vacuum the living room" is a task you can tick.</li>
<li><b>Look back before you plan.</b> Before starting the new sheet, spend two minutes on the old one: what got done, what kept getting moved, what took longer than expected.</li>
<li><b>Keep last weeks' sheets.</b> Stacked in a folder, they become a simple record of your year, handy for a review in December.</li>
</ul>
<p>Prefer to plan in French? The same planner is available as a <a href="/fr/semainier/">semainier à imprimer</a>.</p>
</section>
''',
    faq=[("Is this weekly planner free?", "Yes. You can fill it in, print it and save it as a PDF as often as you like. No sign-up and no watermark."),
         ("Can I print a blank weekly planner?", "Yes. Leave the lines empty and press Print. The dates are still filled in for the week you chose, so you can print several weeks ahead."),
         ("Does it work on US Letter and A4?", "Both. Choose the paper size in the options before you print. The planner fits on one portrait page."),
         ("Can I start the week on Sunday?", "Yes. Set \"Week starts on\" to Sunday and the dates change to Sunday through Saturday."),
         ("Is my plan saved?", "Yes, in this browser on this device. Nothing is sent to a server. Print or save a PDF to keep a copy or to move it to another device."),
         ("How do I save it as a PDF?", "Press \"Print / save as PDF\", then choose \"Save as PDF\" (or \"Microsoft Print to PDF\") as the printer in the print window.")],
)

SEMAINIER_FR = dict(
    lang="fr", path="/fr/semainier/", alts=WEEK_ALTS, app_name="Semainier à imprimer",
    title="Semainier à imprimer gratuit – planning hebdomadaire à remplir (A4)",
    desc="Semainier gratuit à remplir en ligne puis à imprimer : choisis la semaine, note tes rendez-vous et tâches sur les 7 jours, tes 3 priorités et ta liste à faire. A4, une page, PDF.",
    h1="Semainier à imprimer (planning hebdomadaire gratuit)",
    lead=("Un semainier sur une page A4 : choisis la semaine, puis clique sur une ligne pour noter tes rendez-vous, tes tâches de chaque jour, tes 3 priorités et ta liste à faire. "
          "Les dates se remplissent toutes seules, du lundi au dimanche. Imprime-le ou enregistre-le en PDF depuis la fenêtre d'impression. "
          'Tout reste enregistré dans ce navigateur. Pour l\'année entière, crée aussi ta <a href="/fr/">carte bingo 2027</a> ou fais le point avec la <a href="/fr/roue-de-la-vie/">roue de la vie</a>.'),
    controls=[dict(id="start", label="Semaine du", type="date"),
              dict(id="wk", label="La semaine commence le", type="select", options=[("mon", "Lundi"), ("sun", "Dimanche")])],
    cfg={"kind": "week", "key": "semainier_fr", "sheetTitle": "Semainier", "dayLines": 6, "dayCk": False, "def": {"wk": "mon", "start": "WEEK"}},
    seo='''<section class="seo" id="how">
<h2>Comment remplir ton semainier</h2>
<p>Prends un quart d'heure, le dimanche soir ou le lundi matin, et remplis la feuille dans cet ordre :</p>
<ol>
<li><b>Tes 3 priorités de la semaine.</b> Ce sont les trois choses qui feraient de ta semaine une réussite, même si le reste n'avance pas : rendre le dossier, appeler la banque, finir le chapitre 4. Écris-les de façon concrète.</li>
<li><b>Ce qui est fixe.</b> Rendez-vous, réunions, cours, activités des enfants, anniversaires, une facture à payer. C'est la partie de la semaine que tu ne peux pas déplacer.</li>
<li><b>Un jour pour chaque priorité.</b> Repère le jour où il reste le plus de place et note la tâche, avec une heure si ça t'aide. Une priorité sans jour a tendance à glisser à la semaine suivante.</li>
<li><b>Le reste dans « À faire ».</b> Les petites tâches qui peuvent se faire n'importe quel jour vont dans la liste à cocher.</li>
<li><b>Les « Notes » pour tout le reste.</b> Idées, liste de courses, numéros de téléphone, choses à ne pas oublier la semaine prochaine.</li>
</ol>
<p>Pendant la semaine, garde le semainier sous les yeux : sur le frigo, à côté de l'ordinateur, au début d'un classeur. Le dimanche suivant, regarde ce qui n'est pas coché et décide : reporter, déléguer ou abandonner.</p>
</section>
<section class="seo">
<h2>Ce qu'il y a sur la feuille</h2>
<table>
<tr><th>Partie</th><th>Ce que tu y notes</th></tr>
<tr><td>Dates de la semaine</td><td>Remplies automatiquement d'après la semaine choisie, du lundi au dimanche (ou du dimanche au samedi si tu préfères).</td></tr>
<tr><td>Les 3 priorités</td><td>Trois lignes avec une case à cocher.</td></tr>
<tr><td>Notes</td><td>Trois lignes libres.</td></tr>
<tr><td>7 cases jour</td><td>Six lignes par jour, avec le jour et la date. Le samedi et le dimanche sont d'une autre couleur.</td></tr>
<tr><td>À faire</td><td>Six lignes à cocher pour les tâches sans jour précis.</td></tr>
</table>
<p>Tout tient sur une page A4 en portrait. À l'écran, tu peux écrire autant que tu veux sur une ligne ; sur papier, des notes courtes se lisent mieux.</p>
</section>
<section class="seo">
<h2>Un semainier pour chaque situation</h2>
<h3>Au travail</h3>
<p>Note l'heure au début de la ligne (« 10h réunion équipe ») et réserve un créneau de concentration le matin pour tes priorités. La liste « À faire » sert pour les mails et les appels de moins de 15 minutes.</p>
<h3>Pour les études</h3>
<p>Commence par les cours et les dates de rendu, puis place tes séances de révision en partant de chaque contrôle. « SVT : fiches chapitre 3 » est plus facile à commencer que « réviser la SVT ». Pour une période d'examens, utilise plutôt le <a href="/fr/planning-de-revision/">planning de révision</a>, avec compte à rebours jusqu'au jour J.</p>
<h3>Pour la famille</h3>
<p>Une ligne par personne pour les activités, et le dîner du soir sur la dernière ligne de chaque jour. La case « Notes » devient la liste de courses. Imprimé et accroché au frigo avec un stylo, il sert à toute la maison.</p>
<h3>Pour tes objectifs</h3>
<p>Si tu t'es fixé des objectifs pour 2027, c'est dans le semainier qu'ils deviennent des actions. Choisis un objectif de ta <a href="/fr/">carte bingo</a> et donne-lui un créneau cette semaine. Pour épargner un peu chaque semaine, coche aussi ta case du <a href="/fr/defi-52-semaines/">défi 52 semaines</a>.</p>
</section>
<section class="seo">
<h2>Quelques conseils</h2>
<ul>
<li><b>Prévois moins que ce que tu crois pouvoir faire.</b> Laisse une ou deux lignes vides par jour pour les imprévus.</li>
<li><b>Une tâche par ligne.</b> « Ranger la maison » est un projet ; « Trier le placard de l'entrée » est une tâche que tu peux cocher.</li>
<li><b>Fais le bilan avant de planifier.</b> Deux minutes sur la semaine passée : ce qui est fait, ce qui a été reporté plusieurs fois, ce qui a pris plus de temps que prévu.</li>
<li><b>Garde tes semainiers.</b> Rangés dans une pochette, ils deviennent un petit journal de ton année, utile pour faire le bilan en décembre.</li>
</ul>
<p>Tu préfères planifier en anglais ? Le même outil existe en version <a href="/weekly-planner/">weekly planner</a>.</p>
</section>
''',
    faq=[("Le semainier est-il gratuit ?", "Oui. Tu peux le remplir, l'imprimer et l'enregistrer en PDF autant de fois que tu veux, sans inscription et sans filigrane."),
         ("Puis-je imprimer un semainier vierge ?", "Oui. Laisse les lignes vides et clique sur Imprimer. Les dates restent remplies pour la semaine choisie : tu peux imprimer plusieurs semaines à l'avance."),
         ("Quel format de papier ?", "A4 portrait par défaut, sur une seule page. Le format US Letter est aussi disponible dans les options."),
         ("Mon planning est-il enregistré ?", "Oui, dans ce navigateur sur cet appareil. Rien n'est envoyé sur un serveur. Imprime-le ou enregistre un PDF pour en garder une copie."),
         ("Comment l'enregistrer en PDF ?", "Clique sur « Imprimer / PDF », puis choisis « Enregistrer au format PDF » comme imprimante dans la fenêtre d'impression."),
         ("Quelle différence entre un semainier et un agenda ?", "Un agenda montre souvent un jour par page. Le semainier montre toute la semaine d'un coup d'œil, ce qui aide à répartir les tâches et à voir les journées trop chargées.")],
)

P = "（例）"
SCHEDULE_JA = dict(
    lang="ja", path="/ja/1nichi-schedule/", app_name="1日のスケジュール表",
    title="1日のスケジュール表 テンプレート（無料・印刷）｜時間割タイプと円グラフ",
    desc="1日のスケジュール表を無料で作成・印刷。縦型の時間割タイプと24時間の円グラフを選べます。社会人・在宅勤務・休日・受験生・夏休みの例つき。そのまま書き込んでA4で印刷、PDF保存も。登録不要。",
    h1="1日のスケジュール表（無料テンプレート）",
    lead=("時間の欄をクリックすると、そのまま予定を書き込めます。縦型の時間割タイプと、24時間の円グラフタイプの2種類。"
          "社会人・在宅勤務・休日・受験生・小学生の夏休みの例を入れてから書き換えることもできます。A4・1枚で印刷、PDFでの保存も可能です。"
          '内容はこのブラウザに保存されます。1週間の予定は<a href="/weekly-planner/">ウィークリープランナー</a>（英語）、1年の目標は<a href="/ja/">目標ビンゴ</a>や<a href="/ja/mandala-chart/">マンダラチャート</a>もどうぞ。'),
    controls=[dict(id="date", label="日付", type="date"),
              dict(id="style", label="タイプ", type="select", options=[("list", "縦型（時間割）"), ("circle", "円グラフ（24時間）")]),
              dict(id="from", label="開始時刻", type="select", show="style=list", options=[(str(h), f"{h}時") for h in range(0, 11)]),
              dict(id="to", label="終了時刻", type="select", show="style=list", options=[(str(h), f"{h}時") for h in range(16, 25)]),
              dict(id="step", label="間隔", type="select", show="style=list", options=[("30", "30分ごと"), ("60", "1時間ごと")]),
              dict(id="preset", label="例を選ぶ", type="select", options=[("work", "社会人（出社する日）"), ("home", "在宅勤務の日"), ("off", "休日"),
                                                                       ("exam", "受験生（休日）"), ("summer", "小学生の夏休み"), ("jhs", "中学生（平日）")])],
    extra_btn='<div class="row" style="margin-top:8px"><button class="btn" type="button" id="example">この例を入れる</button></div>',
    cfg={"kind": "day", "key": "schedule_ja", "sheetTitle": "1日のスケジュール", "def": {"date": "TODAY", "style": "list", "from": "6", "to": "24", "step": "30", "preset": "work"},
         "presets": {
             "work": {"from": 6, "to": 24, "t": {"6:00": "起床・身じたく", "7:00": "朝食・ニュース", "8:00": "通勤", "9:00": "仕事（午前）", "10:00": "仕事（午前）", "11:00": "仕事（午前）",
                      "12:00": "昼休み", "13:00": "仕事（午後）", "14:00": "仕事（午後）", "15:00": "仕事（午後）", "16:00": "仕事（午後）", "17:00": "仕事（午後）", "18:00": "帰宅",
                      "19:00": "夕食", "20:00": "自由時間", "21:00": "お風呂", "22:00": "読書・明日の準備", "23:00": "睡眠", "0:00": "睡眠", "1:00": "睡眠", "2:00": "睡眠",
                      "3:00": "睡眠", "4:00": "睡眠", "5:00": "睡眠"}},
             "home": {"from": 6, "to": 24, "t": {"6:00": "起床・散歩", "7:00": "朝食", "8:00": "メール確認", "9:00": "集中作業", "10:00": "集中作業", "11:00": "オンライン会議",
                      "12:00": "昼食", "13:00": "仕事", "14:00": "仕事", "15:00": "休憩・ストレッチ", "16:00": "仕事", "17:00": "日報・明日の準備", "18:00": "買い物・夕食づくり",
                      "19:00": "夕食", "20:00": "自由時間", "21:00": "お風呂", "22:00": "読書", "23:00": "睡眠", "0:00": "睡眠", "1:00": "睡眠", "2:00": "睡眠", "3:00": "睡眠",
                      "4:00": "睡眠", "5:00": "睡眠"}},
             "off": {"from": 7, "to": 24, "t": {"7:00": "睡眠", "8:00": "起床・朝食", "9:00": "掃除・洗濯", "10:00": "買い物", "11:00": "買い物", "12:00": "昼食",
                     "13:00": "外出・趣味", "14:00": "外出・趣味", "15:00": "外出・趣味", "16:00": "カフェで読書", "17:00": "夕食の準備", "18:00": "夕食", "19:00": "家族と過ごす",
                     "20:00": "家族と過ごす", "21:00": "お風呂", "22:00": "来週の準備", "23:00": "睡眠", "0:00": "睡眠", "1:00": "睡眠", "2:00": "睡眠", "3:00": "睡眠",
                     "4:00": "睡眠", "5:00": "睡眠", "6:00": "睡眠"}},
             "exam": {"from": 6, "to": 24, "t": {"6:00": "起床・朝食", "7:00": "英単語", "8:00": "数学", "9:00": "数学", "10:00": "英語長文", "11:00": "英語長文", "12:00": "昼食・休憩",
                      "13:00": "理科", "14:00": "理科", "15:00": "休憩", "16:00": "社会", "17:00": "社会", "18:00": "夕食", "19:00": "過去問", "20:00": "過去問",
                      "21:00": "お風呂", "22:00": "暗記の見直し", "23:00": "睡眠", "0:00": "睡眠", "1:00": "睡眠", "2:00": "睡眠", "3:00": "睡眠", "4:00": "睡眠", "5:00": "睡眠"}},
             "summer": {"from": 6, "to": 22, "t": {"6:00": "起床・ラジオ体操", "7:00": "朝ごはん", "8:00": "宿題（ドリル）", "9:00": "宿題（ドリル）", "10:00": "外で遊ぶ", "11:00": "外で遊ぶ",
                        "12:00": "昼ごはん", "13:00": "読書・自由研究", "14:00": "プール", "15:00": "おやつ", "16:00": "自由時間", "17:00": "お手伝い", "18:00": "夕ごはん",
                        "19:00": "お風呂", "20:00": "テレビ・ゲーム", "21:00": "ねる", "22:00": "ねる", "23:00": "ねる", "0:00": "ねる", "1:00": "ねる", "2:00": "ねる", "3:00": "ねる",
                        "4:00": "ねる", "5:00": "ねる"}},
             "jhs": {"from": 6, "to": 24, "t": {"6:00": "起床・朝食", "7:00": "登校", "8:00": "学校", "9:00": "学校", "10:00": "学校", "11:00": "学校", "12:00": "学校", "13:00": "学校",
                     "14:00": "学校", "15:00": "部活", "16:00": "部活", "17:00": "帰宅", "18:00": "夕食", "19:00": "宿題", "20:00": "予習・復習", "21:00": "お風呂",
                     "22:00": "自由時間", "23:00": "睡眠", "0:00": "睡眠", "1:00": "睡眠", "2:00": "睡眠", "3:00": "睡眠", "4:00": "睡眠", "5:00": "睡眠"}}}},
    seo='''<section class="seo" id="how">
<h2>1日のスケジュール表の作り方</h2>
<ol>
<li><b>動かせない予定から書く。</b>起床・出勤や登校・食事・お風呂・睡眠など、毎日ほぼ同じ時間に決まっていることを先に入れます。これが1日の「骨組み」です。</li>
<li><b>大事なことを、集中しやすい時間に入れる。</b>仕事の資料づくりや受験勉強など、頭を使うことは午前中や夕食前など、自分が集中しやすい時間帯に置きます。</li>
<li><b>すきま時間の使い方を決める。</b>通勤・移動や待ち時間は、単語の暗記やメールの返信など短くできることに使うと決めておくと、1日が無駄になりにくくなります。</li>
<li><b>休憩とゆとりを入れる。</b>予定を詰めすぎると、1つ遅れただけで全部が崩れます。1〜2時間ごとに短い休憩を、1日のどこかに30分ほどの空き時間を残しておきましょう。</li>
<li><b>夜にふりかえる。</b>右下の「今日のふりかえり」に、予定どおりにできたこと・できなかったことを一言書きます。翌日の表を作るときのヒントになります。</li>
</ol>
<p>右側の「今日の目標」には、その日いちばん大事なことを3つまで、「やること」には時間を決めなくてよい用事（電話・買い物・提出物など）を書いてチェックしていきます。</p>
</section>
<section class="seo">
<h2>縦型（時間割）と円グラフの違い</h2>
<table>
<tr><th></th><th>縦型（時間割）</th><th>円グラフ（24時間）</th></tr>
<tr><td>向いている人</td><td>社会人、在宅勤務、受験生など、30分単位で予定を立てたい人</td><td>小学生・中学生、夏休みや冬休みの計画、1日の大まかな流れを見たい人</td></tr>
<tr><td>時間の範囲</td><td>開始・終了時刻を選べます（例：6時〜24時）</td><td>0時〜24時の24時間</td></tr>
<tr><td>間隔</td><td>30分ごと、または1時間ごと</td><td>1時間ごと</td></tr>
<tr><td>書き方</td><td>時刻の横の欄に直接入力</td><td>右の時刻リストに入力すると、同じ内容が続く時間がまとまって円グラフに色分けされます</td></tr>
</table>
<p>円グラフは、学校の宿題で「夏休みの1日の過ごし方」を書くときにも使えます。同じ内容を続けて入れると1つの扇形になるので、「睡眠」「勉強」「遊び」などの割合がひと目でわかります。</p>
</section>
<section class="seo">
<h2>場面別のスケジュール例</h2>
<h3>社会人（出社する日）</h3>
<p>6時起床、8時に通勤、9時〜18時が仕事、19時に夕食、23時に就寝という一般的な例です。朝の1時間と夜の自由時間をどう使うかを決めておくと、資格の勉強や運動の時間がつくりやすくなります。</p>
<h3>在宅勤務の日</h3>
<p>通勤がないぶん、仕事とプライベートの境目があいまいになりがちです。始業前の散歩、15時のストレッチ、17時の日報など、区切りになる予定を先に入れておくのがおすすめです。</p>
<h3>受験生の休日</h3>
<p>科目ごとに1〜2時間のまとまりをつくり、間に休憩をはさみます。苦手科目は集中力のある午前中に、暗記ものは寝る前に入れると効率が上がります。試験日までの1週間の計画は、<a href="/ja/benkyou-keikaku/">勉強計画表</a>（時間帯×曜日の表）にすると全体が見渡せます。</p>
<h3>小学生の夏休み</h3>
<p>朝のうちに宿題をすませ、午後は遊びやプール、自由研究に。起きる時間と寝る時間だけは毎日そろえると、新学期に生活リズムを戻しやすくなります。お子さんと一緒に例を入れてから、家の予定に合わせて書き換えてください。</p>
</section>
<section class="seo">
<h2>続けるためのコツ</h2>
<ul>
<li><b>完璧を目指さない。</b>予定どおりにいかなくても大丈夫です。7割できれば上出来と考えましょう。</li>
<li><b>平日用と休日用を分ける。</b>1枚ずつ作って印刷しておけば、毎日書き直す必要はありません。</li>
<li><b>目に入る場所に貼る。</b>冷蔵庫や机の前など、1日に何度も見る場所に貼ると、予定を思い出しやすくなります。</li>
<li><b>1週間ごとに見直す。</b>毎回遅れる予定は、時間の見積もりが足りないサインです。少し長めに取り直しましょう。</li>
</ul>
</section>
''',
    faq=[("無料で使えますか？", "はい、無料です。会員登録も不要で、何度でも作成・印刷できます。"),
         ("書き込んだ内容は保存されますか？", "はい、このブラウザ（この端末）にだけ保存されます。サーバーには送信されません。別の端末で使う場合は、印刷するかPDFで保存してください。"),
         ("PDFで保存するには？", "「印刷する・PDFで保存」を押し、印刷画面でプリンターを「PDFに保存」に変更してください。"),
         ("何も書かずに印刷できますか？", "はい。空欄のまま印刷すれば、手書き用のスケジュール表になります。開始・終了時刻と間隔を選んでから印刷してください。"),
         ("円グラフに色をつけられますか？", "右の時刻リストに予定を入れると、自動で色分けされます。同じ内容を続けて入力すると、1つの扇形にまとまります。"),
         ("スマホでも使えますか？", "はい。スマホでは設定の下にシートが表示されます。印刷はスマホのプリント機能や、コンビニのネットプリント（PDF保存後）でもできます。")],
)

REVISION_FR = dict(
    lang="fr", path="/fr/planning-de-revision/", app_name="Planning de révision à imprimer",
    title="Planning de révision à imprimer gratuit – modèle à remplir (bac, brevet, partiels)",
    desc="Planning de révision gratuit à remplir puis imprimer : créneaux sur 7 jours, compte à rebours jusqu'à l'examen, objectifs de la semaine et suivi des révisions (méthode des J). A4, une page.",
    h1="Planning de révision à imprimer (gratuit)",
    lead=("Prépare ton bac, ton brevet ou tes partiels avec un planning de révision sur une page A4 : choisis la semaine, écris la matière ou le chapitre de chaque créneau, "
          "ajoute la date de l'examen pour afficher le compte à rebours (J-30, J-7…), puis coche tes révisions avec la méthode des J. "
          'Tu peux changer les créneaux comme tu veux. Tout est enregistré dans ce navigateur. Pour le reste de la semaine, utilise le <a href="/fr/semainier/">semainier</a>.'),
    controls=[dict(id="start", label="Semaine du", type="date"),
              dict(id="exam", label="Date de l'examen (facultatif)", type="date", hint="Affiche le compte à rebours en haut de la feuille."),
              dict(id="rows", label="Créneaux (un par ligne)", type="textarea", rows=6, hint="Exemples : 8h – 10h, Matin, Après les cours…")],
    cfg={"kind": "grid", "key": "revision_fr", "sheetTitle": "Planning de révision", "exam": True, "corner": "Créneau",
         "rows": ["8h – 10h", "10h – 12h", "14h – 16h", "16h – 18h", "20h – 21h"], "def": {"start": "WEEK", "exam": ""},
         "extra": [{"type": "lines", "t": "Objectifs de la semaine", "n": 5, "ck": True},
                   {"type": "table", "t": "Suivi des révisions", "small": "méthode des J", "heads": ["Chapitre", "J+1", "J+3", "J+7", "J+14"], "w": ["44%"], "ck": [1, 2, 3, 4], "n": 6}]},
    seo='''<section class="seo" id="how">
<h2>Comment faire un planning de révision</h2>
<ol>
<li><b>Fais la liste de tout ce qu'il y a à revoir.</b> Pour chaque matière, note les chapitres ou les thèmes au programme. C'est souvent plus long qu'on ne le pense : mieux vaut le savoir dès le début.</li>
<li><b>Pars de la date de l'examen.</b> Indique-la dans les options : le compte à rebours s'affiche en haut de la feuille. Compte combien de semaines il te reste et répartis les chapitres sur ces semaines (c'est le rétroplanning). Garde la dernière semaine pour les révisions générales et les annales.</li>
<li><b>Choisis tes créneaux.</b> Par défaut, la feuille propose cinq créneaux de deux heures maximum. Adapte-les à ton emploi du temps : « Avant les cours », « Après le lycée », « Samedi matin »… Un créneau réaliste vaut mieux qu'un créneau idéal que tu ne tiens pas.</li>
<li><b>Remplis la grille.</b> Dans chaque case, écris une tâche précise : « Maths – suites, exercices 1 à 6 » plutôt que « maths ». Alterne les matières dans la même journée pour éviter la saturation.</li>
<li><b>Note tes objectifs de la semaine.</b> Trois à cinq objectifs concrets, à cocher le dimanche.</li>
</ol>
</section>
<section class="seo">
<h2>La méthode des J : revoir au bon moment</h2>
<p>On oublie une grande partie d'un cours dans les jours qui suivent si on ne le revoit pas. La méthode des J (ou répétition espacée) consiste à revoir un chapitre plusieurs fois, à des intervalles de plus en plus longs : le lendemain (J+1), trois jours après (J+3), une semaine après (J+7), puis deux semaines après (J+14).</p>
<p>Le tableau « Suivi des révisions » en bas de la feuille sert à ça : écris le chapitre que tu as appris (J0), puis coche chaque case quand tu fais la révision suivante. Une révision à J+3 ou J+7 est courte : relire ta fiche, refaire deux exercices, te réciter les définitions. Ce sont ces petites révisions qui font tenir les connaissances jusqu'au jour de l'examen.</p>
</section>
<section class="seo">
<h2>Exemple pour une semaine de révision du bac</h2>
<table>
<tr><th>Créneau</th><th>Lundi</th><th>Mardi</th><th>Mercredi</th><th>Samedi</th></tr>
<tr><td>8h – 10h</td><td>Spé maths : fonctions</td><td>Philo : la conscience</td><td>Spé SES : marché du travail</td><td>Annale de maths (4 h)</td></tr>
<tr><td>10h – 12h</td><td>Anglais : vocabulaire</td><td>Spé maths : probabilités</td><td>Philo : plans de dissertation</td><td>Suite de l'annale</td></tr>
<tr><td>14h – 16h</td><td>Spé SES : fiches</td><td>Histoire-géo</td><td>Spé maths : exercices type</td><td>Correction de l'annale</td></tr>
<tr><td>16h – 18h</td><td>Révisions J+1</td><td>Révisions J+1 et J+3</td><td>Révisions J+1, J+3 et J+7</td><td>Pause</td></tr>
</table>
<p>Le même principe marche pour le brevet (avec des créneaux plus courts, d'une heure) et pour les partiels à la fac (avec des matières par blocs de deux ou trois jours).</p>
</section>
<section class="seo">
<h2>Conseils pour tenir ton planning</h2>
<ul>
<li><b>Fais des pauses.</b> 5 à 10 minutes toutes les 45 minutes environ, et une vraie pause le midi. Le cerveau retient mieux après une coupure.</li>
<li><b>Commence par le plus difficile.</b> Place les matières qui te demandent le plus d'effort sur les créneaux où tu es le plus en forme, souvent le matin.</li>
<li><b>Garde une demi-journée libre.</b> Une soirée ou un après-midi sans révision par semaine permet de rattraper le retard et de souffler.</li>
<li><b>Dors suffisamment.</b> Le sommeil aide à fixer ce que tu as appris dans la journée. Une nuit blanche la veille d'une épreuve fait souvent perdre plus qu'elle ne fait gagner.</li>
<li><b>Fais le point chaque dimanche.</b> Coche les objectifs atteints, reporte ce qui manque et imprime la feuille de la semaine suivante.</li>
</ul>
<p>Et après les examens ? Note tes projets pour l'année sur ta <a href="/fr/">carte bingo 2027</a>.</p>
</section>
''',
    faq=[("Le planning de révision est-il gratuit ?", "Oui. Tu peux le remplir, l'imprimer et l'enregistrer en PDF autant de fois que tu veux, sans inscription."),
         ("Puis-je changer les créneaux horaires ?", "Oui. Écris un créneau par ligne dans les options (jusqu'à 12). Tu peux mettre des heures (« 8h – 10h ») ou des moments (« Après les cours »)."),
         ("À quoi sert la date de l'examen ?", "Elle affiche un compte à rebours en haut de la feuille (J-30, J-7…), pour savoir combien de jours il te reste."),
         ("Qu'est-ce que la méthode des J ?", "C'est une méthode de révision espacée : on revoit un chapitre le lendemain (J+1), puis à J+3, J+7 et J+14. Le tableau en bas de la feuille sert à cocher ces révisions."),
         ("Mon planning est-il enregistré ?", "Oui, dans ce navigateur sur cet appareil. Rien n'est envoyé sur un serveur. Imprime-le ou enregistre un PDF pour en garder une copie."),
         ("Il convient pour le brevet et les partiels ?", "Oui. Pour le brevet, utilise des créneaux plus courts ; pour les partiels, regroupe les matières par blocs de quelques jours selon ton calendrier d'examens.")],
)

PAGES = [WEEKLY_EN, SEMAINIER_FR, SCHEDULE_JA, REVISION_FR]
for _p in PAGES:
    _p["cfg"].pop("def_", None)
