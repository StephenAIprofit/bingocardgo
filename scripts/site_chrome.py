"""Apply the shared top navigation and the mobile menu to every page.

Run this last, after any other build script:

    python3 scripts/site_chrome.py .

It is safe to run again: it replaces the nav and the menu each time.
"""
import json, os, re, sys

NAV = {
    "en": [("/", "Home"), ("/new-years-eve-bingo/", "NYE bingo"), ("/valentines-bingo/", "Valentine bingo"), ("/savings-challenge/", "Savings"), ("/wheel-of-life/", "Wheel of life"), ("/habit-tracker/", "Habit tracker"), ("/vision-board-maker/", "Vision board")],
    "fr": [("/fr/", "Bingo 2027"), ("/fr/bingo-nouvel-an/", "Bingo Nouvel An"), ("/fr/defi-52-semaines/", "Défi épargne"), ("/fr/roue-de-la-vie/", "Roue de la vie"), ("/fr/vision-board/", "Vision board")],
    "ja": [("/ja/", "ホーム"), ("/ja/mandala-chart/", "マンダラチャート"), ("/ja/bonenkai-bingo/", "忘年会ビンゴ"), ("/ja/fuutou-chokin/", "封筒貯金"), ("/ja/vision-board/", "ビジョンボード")],
}
# Extra tools, shown in a "More" dropdown at the end of the nav
MORE = {
    "en": ("More", [("/planners/", "All planners"), ("/monthly-budget-template/", "Monthly budget"), ("/reading-log/", "Reading log"), ("/st-patricks-day-bingo/", "St. Patrick's bingo"), ("/easter-bingo/", "Easter bingo"), ("/couples-bingo/", "Couples bingo"), ("/new-years-resolution-ideas/", "Resolution ideas"), ("/bucket-list-ideas/", "Bucket list"), ("/blank-bingo-card-template/", "Blank bingo card"), ("/reading-bingo-2027/", "Reading bingo"), ("/2027-calendar-printable/", "2027 calendar"), ("/word-of-the-year-generator/", "Word of the year"), ("/wellness-wheel/", "Wellness wheel"), ("/weekly-planner/", "Weekly planner")]),
    "ja": ("その他", [("/ja/planner/", "計画表の一覧"), ("/ja/1nichi-schedule/", "1日のスケジュール表"), ("/ja/kakeibo/", "家計簿"), ("/ja/furikaeri-sheet/", "振り返りシート"), ("/ja/benkyou-keikaku/", "勉強計画表"), ("/ja/kondate/", "献立表"), ("/ja/shuukan-tracker/", "習慣トラッカー"), ("/ja/kotoshi-no-houfu/", "今年の抱負 例文"), ("/ja/yaritaikoto-list/", "やりたいことリスト100"), ("/ja/2027-calendar/", "2027年カレンダー"), ("/ja/otoshidama/", "お年玉の相場")]),
    "fr": ("Plus", [("/fr/planificateurs/", "Tous les plannings"), ("/fr/semainier/", "Semainier"), ("/fr/planning-de-revision/", "Planning de révision"), ("/fr/to-do-list/", "To do list")]),
}
CARET = '<svg class="cr" viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 4.5 6 8l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
BP = {"en": 1000, "fr": 900, "ja": 1000}
FOOT = {
    "en": ("/about/", "About", "/privacy/", "Privacy", "<b>Pledge. Plan. Play.</b> Your 2027 goals on a bingo card, free to make, print and cross off all year.", "/terms/", "Terms", "/refund-policy/", "Refunds"),
    "fr": ("/fr/about/", "À propos", "/fr/privacy/", "Confidentialité", "<b>S'engager. Planifier. Jouer.</b> Tes objectifs 2027 sur une carte bingo, gratuite à créer, imprimer et cocher toute l'année.", "/fr/terms/", "Conditions", "/fr/refund-policy/", "Remboursement"),
    "ja": ("/ja/about/", "このサイトについて", "/ja/privacy/", "プライバシーポリシー", "<b>決める。計画する。楽しむ。</b>2027年の目標をビンゴカードに。無料で作って印刷、1年かけてマスを埋めよう。", "/ja/terms/", "利用規約", "/ja/refund-policy/", "返金ポリシー"),
}
FOOT_CSS = ('footer.sf{border-top:1px solid #d6dde6;background:#fff;margin-top:36px;padding:26px 0 34px;text-align:center;color:#5b6672;font-size:13px;line-height:1.5}'
            '.sf .fw{max-width:1080px;margin:0 auto;padding:0 18px}'
            '.sf .fl{display:flex;flex-wrap:wrap;justify-content:center;gap:8px 22px;margin:0 0 16px}'
            '.sf a{text-decoration:none}.sf a:hover{text-decoration:underline}'
            '.sf .fl a{color:#1f3a5f;font-weight:700;font-size:14px}'
            '.sf .fm{display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:6px 10px;margin:0 0 8px;padding:0 12px}'
            '.sf .fm a{color:#5b6672;font-weight:600}.sf .fm i{width:3px;height:3px;border-radius:50%;background:#9aa4ae}'
            '.sf .fc{margin:0;color:#8a94a0;font-size:12px}.sf .fc b{color:#1f3a5f}'
            '.slg+h1{margin-top:2px;font-size:30px;text-wrap:balance;word-break:auto-phrase}.slg{margin:22px 0 0;font-weight:800;font-size:20px;letter-spacing:.03em;color:#9a5f08}.logo b{color:#9a5f08}'
            '@media (max-width:820px){.slg+h1{font-size:24px}.slg{font-size:17px}}'
            '.app~nav.rel{margin:22px 0 6px}'
            '@media (max-width:600px){.sf .fl{display:grid;grid-template-columns:1fr 1fr;gap:12px 14px;max-width:340px;margin:0 auto 18px}}')
# Printable pack banner, shown right under the tool on these pages only
PACKS = {
    "/": ("goal-bingo", "2027 Goal Bingo Printable Pack", "$4.90", "https://www.creem.io/payment/prod_1aF1XRSPQUw3oqLAdx09gO",
          ["12 blank cards in 6 colors, plus 4×4 and 3×3 cards", "10 ready-made goal cards: health, money, travel and more", "Monthly progress tracker and year-end review"], "28 pages"),
    "/habit-tracker/": ("habit-tracker", "2027 Habit Tracker Printable Pack", "$3.90", "https://www.creem.io/payment/prod_1WQ1UVnmlRdYuQ1DSHLOTh",
          ["12 monthly trackers dated for 2027, up to 15 habits each", "3 year-at-a-glance pages and 2 thirty-day challenges", "Habit planner and monthly review page"], "21 pages"),
    "/savings-challenge/": ("savings-challenge", "2027 Savings Challenge Printable Pack", "$3.90", "https://www.creem.io/payment/prod_7Ng4Q3PwOKPBxoY2qoZxd0",
          ["52 week challenge in 5 versions, dated for 2027", "100 envelope charts plus 100 cut-out envelope labels", "$1,000 / $5,000 / $10,000 goal charts, sinking funds and a savings log"], "19 pages"),
    "/ja/mandala-chart/": ("mandala-chart", "マンダラチャート 印刷テンプレート集", "¥1,000", "https://coconala.com/contents_market/pictures/cmxh4dq120bw48h0i7313knup",
          ["空白シート4色＋モノクロ、3×3の整理シート", "81マスすべて埋まった記入例5種（仕事・受験・スポーツ・副業・健康）", "行動計画シートと、月次・年間ふりかえりシート"], "",
          {"kick": "印刷用テンプレート集", "meta": "A4・全16ページ・購入後すぐにダウンロード", "btn": "ココナラで見る",
           "secure": "ココナラのコンテンツマーケットで販売中", "alt": "マンダラチャート 印刷テンプレート集のページ", "aria": "印刷用テンプレート集"}),
    "/wheel-of-life/": ("wheel-of-life", "Wheel of Life Printable Workbook", "$3.90", "https://www.creem.io/payment/prod_21zKnvmzxIfhg3tmglfui4",
          ["8, 10 and 12-area wheels, plus a today / goal wheel", "Questions for each area and a 90-day action plan", "Quarterly check-ins and a year-end review"], "14 pages"),
    "/fr/roue-de-la-vie/": ("roue-de-la-vie", "Cahier Roue de la vie", "3,90 €", "https://www.creem.io/payment/prod_6YpMiNyhpYC6R1tbqEDLL4",
          ["Roues à 8, 10 et 12 domaines, et roue aujourd'hui / objectif", "Questions par domaine et plan d'action sur 90 jours", "Suivi trimestriel et bilan de fin d'année"], "",
          {"kick": "Cahier à imprimer", "meta": "14 pages · A4 + US Letter · téléchargement immédiat", "btn": "Obtenir le cahier",
           "secure": "Paiement sécurisé sur Creem", "alt": "Pages du cahier Roue de la vie", "aria": "Cahier à imprimer"}),
    "/ja/fuutou-chokin/": ("fuutou-chokin", "封筒貯金 印刷セット", "¥1,000", "https://coconala.com/contents_market/pictures/cmxh6267f0fmy6v0istsf6rk9",
          ["そのまま折れる封筒10種（一万円札が折らずに入るサイズ）", "年間計画表と、月の袋分け記録表", "100封筒チャレンジ記録表と、番号ラベル1〜100"], "",
          {"kick": "印刷用テンプレート集", "meta": "A4・全20ページ・購入後すぐにダウンロード", "btn": "ココナラで見る",
           "secure": "ココナラのコンテンツマーケットで販売中", "alt": "封筒貯金 印刷セットのページ", "aria": "印刷用テンプレート集"}),
    "/fr/defi-52-semaines/": ("defi-52-semaines", "Défi 52 semaines 2027 à imprimer", "3,90 €", "https://www.creem.io/payment/prod_3JmhPR1mUa6HLL8Dn92Xck",
          ["Défi 52 semaines en 5 versions, daté pour 2027", "Défi 100 enveloppes et 100 étiquettes à découper", "Objectifs 1 000 / 5 000 / 10 000 €, cagnottes et récap de l'année"], "",
          {"kick": "Cahier à imprimer", "meta": "19 pages · A4 + US Letter · téléchargement immédiat", "btn": "Obtenir le cahier",
           "secure": "Paiement sécurisé sur Creem", "alt": "Pages du cahier Défi 52 semaines", "aria": "Cahier à imprimer"}),
}
# Pages that show an existing pack
PACKS["/2027-calendar-printable/"] = ("2027-planner", "2027 Calendar & Planner Printable", "$4.90", "https://www.creem.io/payment/prod_5J2e9dQTnIBut3RweSqNK1",
          ["12 monthly pages and 53 weekly pages, dated for 2027", "Year at a glance with US holidays, goals and birthday pages", "Monthly reviews and notes pages; Sunday or Monday start"], "87 pages")
PACKS["/word-of-the-year-generator/"] = PACKS["/"]
PACKS["/ja/2027-calendar/"] = ("2027-techo", "2027年 カレンダー＆手帳リフィル", "¥1,000", "https://coconala.com/contents_market/pictures/cmxn59uze00dy990h2bk81n2y",
          ["月間カレンダー12枚＋週間ページ53枚（月曜始まり）", "祝日・振替休日入りの年間カレンダー、目標・誕生日リスト", "月ごとの振り返りシート、メモ・ドット方眼"], "",
          {"kick": "印刷用カレンダー＆手帳リフィル", "meta": "A4（A5縮小印刷OK）・全88ページ・購入後すぐにダウンロード", "btn": "ココナラで見る",
           "secure": "ココナラのコンテンツマーケットで販売中", "alt": "2027年 カレンダー＆手帳リフィルのページ", "aria": "印刷用カレンダー＆手帳リフィル"})
# Packs for the planner pages (Dec 2026)
FR_T = lambda n, alt: {"kick": "Cahier à imprimer", "meta": f"{n} pages · A4 + US Letter · téléchargement immédiat", "btn": "Obtenir le cahier",
                       "secure": "Paiement sécurisé sur Creem", "alt": alt, "aria": "Cahier à imprimer"}
JA_T = lambda n, alt: {"kick": "印刷用テンプレート集", "meta": f"A4・全{n}ページ・購入後すぐにダウンロード", "btn": "ココナラで見る",
                       "secure": "ココナラのコンテンツマーケットで販売中", "alt": alt, "aria": "印刷用テンプレート集"}
PACKS["/weekly-planner/"] = ("weekly-planner-pack", "Weekly Planner Printable – 8 Undated Layouts", "$3.90", "https://www.creem.io/payment/prod_9KLlZarxYcaxVRzuA0VSc",
          ["Classic, vertical, horizontal and time-block weeks", "Student, family, work and habit layouts", "Monday and Sunday start, plus monthly calendar, weekly review and meal plan"], "23 pages")
PACKS["/monthly-budget-template/"] = ("budget-planner-2027", "2027 Budget Planner Printable", "$3.90", "https://www.creem.io/payment/prod_2FUeZWqyyC8xoLLkcKtNbG",
          ["12 monthly budgets and 12 expense trackers, dated for 2027", "Yearly overview, bill tracker and financial goals", "Sinking funds, debt snowball, savings goals and no-spend challenge"], "35 pages")
PACKS["/st-patricks-day-bingo/"] = ("spring-bingo-classroom-pack", "St. Patrick's Day & Easter Bingo – Classroom Pack", "$3.90", "https://www.creem.io/payment/prod_46Ja5srCFo1zJMvfglygHs",
          ["30 different 5×5 cards for each holiday", "16 easier 4×4 cards for each holiday, for ages 4–6", "Cut-out caller cards, caller checklists and blank cards"], "56 pages")
PACKS["/easter-bingo/"] = PACKS["/st-patricks-day-bingo/"]
PACKS["/reading-log/"] = ("reading-journal-2027", "2027 Reading Journal Printable", "$3.90", "https://www.creem.io/payment/prod_17IiNZUIfm1BdAjCHvKihA",
          ["Reading goals, 52-book tracker and a book log for 60 books", "24 book review pages, to-read lists, quotes and series tracker", "Reading bingo and 12 monthly reading logs for kids"], "51 pages")
PACKS["/reading-bingo-2027/"] = PACKS["/reading-log/"]
PACKS["/fr/semainier/"] = ("semainier-a-imprimer", "Semainier à imprimer – 8 modèles non datés", "3,90 €", "https://www.creem.io/payment/prod_76qjyrhw9ZT5Y2G2ELqdJK",
          ["Classique, colonnes, créneaux horaires et étudiant", "Famille, travail, habitudes et menus de la semaine", "12 mois 2027 avec jours fériés et vacances scolaires A, B, C"], "",
          FR_T(26, "Pages du semainier à imprimer"))
PACKS["/fr/to-do-list/"] = PACKS["/fr/semainier/"]
PACKS["/fr/planning-de-revision/"] = ("planning-de-revision", "Planning de révision à imprimer", "3,90 €", "https://www.creem.io/payment/prod_1X3stgzg7va26xgFbfEgms",
          ["Calendrier des épreuves et rétroplanning de mars à juillet 2027", "Inventaire des chapitres pour 8 matières et 12 plannings de semaine", "Suivi de la méthode des J, fiches de révision et suivi des annales"], "",
          FR_T(42, "Pages du cahier Planning de révision"))
PACKS["/ja/kakeibo/"] = ("kakeibo-2027", "家計簿2027 印刷用テンプレート", "¥1,000", "https://coconala.com/contents_market/pictures/cmy8ce8th04a7ak0i5yoed3y4",
          ["月の家計簿（予算と実績）12か月分", "毎日の支出記録 12か月分（日付・曜日入り）", "特別費の年間計画・固定費の見直し・目的別貯金の記録"], "",
          JA_T(32, "家計簿2027のページ"))
PACKS["/ja/1nichi-schedule/"] = ("1nichi-schedule-set", "1日のスケジュール表セット", "¥1,000", "https://coconala.com/contents_market/pictures/cmy8cirg003cvat0ijetsj5h6",
          ["縦型（30分・1時間）と24時間の円グラフ", "記入例6種（社会人・在宅勤務・休日・受験生・夏休み・中学生）", "1週間のタイムスケジュール・子ども用シート"], "",
          JA_T(21, "1日のスケジュール表セットのページ"))
PACKS["/ja/benkyou-keikaku/"] = PACKS["/ja/1nichi-schedule/"]
# Home pages that show several existing packs as small cards
PACK_PAIRS = {
    "/": ("Printable packs", "PDF, US Letter + A4, instant download.",
          ["/", "/2027-calendar-printable/", "/habit-tracker/", "/savings-challenge/", "/wheel-of-life/",
           "/weekly-planner/", "/monthly-budget-template/", "/reading-log/", "/st-patricks-day-bingo/"]),
    "/ja/": ("印刷用テンプレート集", "A4のPDF・購入後すぐにダウンロード",
             ["/ja/mandala-chart/", "/ja/2027-calendar/", "/ja/fuutou-chokin/", "/ja/kakeibo/", "/ja/1nichi-schedule/"]),
    "/fr/": ("Cahiers à imprimer", "PDF A4 + US Letter, téléchargement immédiat.",
             ["fr-bingo", "fr-agenda", "fr-habitudes", "/fr/defi-52-semaines/", "/fr/roue-de-la-vie/", "/fr/semainier/", "/fr/planning-de-revision/"]),
}
# compact card for each product: (slug, name, price, url, one line, page or "")
CARDS = {
    "fr-bingo": ("bingo-objectifs-2027", "Bingo objectifs 2027", "3,90 €", "https://www.creem.io/payment/prod_4ICi7JV9Bwlei1Hkz1LQ9z",
                 "28 pages · 12 cartes vierges, 10 cartes prêtes", ""),
    "fr-agenda": ("calendrier-agenda-2027", "Calendrier & agenda 2027", "4,90 €", "https://www.creem.io/payment/prod_5gXFUa92wDeP9ngWGI7icU",
                  "87 pages · 12 mois, 53 semaines, jours fériés", ""),
    "fr-habitudes": ("suivi-habitudes-2027", "Suivi d'habitudes 2027", "3,90 €", "https://www.creem.io/payment/prod_Pnj8Z0NzSLXz9oEhVXZFd",
                     "21 pages · 12 mois datés, défis 30 jours", ""),
    "/fr/defi-52-semaines/": ("defi-52-semaines", "Défi 52 semaines 2027", "3,90 €", "https://www.creem.io/payment/prod_3JmhPR1mUa6HLL8Dn92Xck",
                              "19 pages · 52 semaines, 100 enveloppes", "/fr/defi-52-semaines/"),
    "/fr/roue-de-la-vie/": ("roue-de-la-vie", "Cahier Roue de la vie", "3,90 €", "https://www.creem.io/payment/prod_6YpMiNyhpYC6R1tbqEDLL4",
                            "14 pages · roues, plan d'action sur 90 jours", "/fr/roue-de-la-vie/"),
}
CARDS["/fr/semainier/"] = ("semainier-a-imprimer", "Semainier à imprimer", "3,90 €", "https://www.creem.io/payment/prod_76qjyrhw9ZT5Y2G2ELqdJK",
                           "26 pages · 8 modèles, 12 mois, vacances scolaires", "/fr/semainier/")
CARDS["/fr/planning-de-revision/"] = ("planning-de-revision", "Planning de révision", "3,90 €", "https://www.creem.io/payment/prod_1X3stgzg7va26xgFbfEgms",
                                     "42 pages · rétroplanning, méthode des J", "/fr/planning-de-revision/")
# one line per card for packs that already have their own page (name, price and link come from PACKS)
CARD_LINES = {
    "/": "28 pages · 12 blank cards, 10 ready-made goal cards",
    "/2027-calendar-printable/": "87 pages · 12 months, 53 weeks, US holidays",
    "/habit-tracker/": "21 pages · 12 dated months, 30-day challenges",
    "/savings-challenge/": "19 pages · 52 weeks, 100 envelopes, goal charts",
    "/wheel-of-life/": "14 pages · wheels, 90-day action plan",
    "/ja/mandala-chart/": "全16ページ・空白シートと記入例5種",
    "/ja/2027-calendar/": "全88ページ・月間12枚＋週間53枚",
    "/ja/fuutou-chokin/": "全20ページ・封筒10種と記録表",
    "/weekly-planner/": "23 pages · 8 undated weekly layouts",
    "/monthly-budget-template/": "35 pages · 12 budgets, 12 expense trackers",
    "/reading-log/": "51 pages · book log, 24 reviews, kids' logs",
    "/st-patricks-day-bingo/": "56 pages · St. Patrick's & Easter classroom bingo",
    "/ja/kakeibo/": "全32ページ・月の家計簿と毎日の支出記録",
    "/ja/1nichi-schedule/": "全21ページ・縦型と円グラフ、記入例6種",
}
for _k, _line in CARD_LINES.items():
    _p = PACKS[_k]
    CARDS[_k] = (_p[0], _p[1], _p[2], _p[3], _line, _k if _k != "/" else "")
CARD_TEXT = {
    "en": ("Get the pack", "Secure checkout on Creem", "Pages from the {}"),
    "fr": ("Obtenir", "Paiement sécurisé sur Creem", "Pages du cahier {}"),
    "ja": ("ココナラで見る", "ココナラのコンテンツマーケットで販売中", "{}のページ"),
}
PACK_CSS = ('.pk{display:grid;grid-template-columns:minmax(0,340px) minmax(0,1fr) auto;gap:26px;align-items:center;margin:26px 0;padding:20px 26px 20px 20px;'
            'background:#fdf8ec;border:1.5px solid #e8d7a6;border-radius:16px;box-shadow:0 6px 20px rgba(31,58,95,.07)}'
            '.pk img{width:100%;height:auto;display:block;border-radius:10px}'
            '.pk .pk-k{margin:0 0 4px;font-family:"Fredoka",sans-serif;font-weight:600;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:#b8902f}'
            '.pk h2,.pk li{word-break:auto-phrase}.pk h2{margin:0 0 8px;font-family:"Fredoka",sans-serif;font-weight:600;font-size:23px;line-height:1.25;color:#1f3a5f}'
            '.pk ul{margin:0 0 10px;padding:0;list-style:none;font-size:14.5px;color:#1d232b}'
            '.pk li{position:relative;padding-left:22px;margin:4px 0;line-height:1.45}'
            '.pk li::before{content:"";position:absolute;left:2px;top:.42em;width:11px;height:6px;border-left:2.5px solid #3f6b55;border-bottom:2.5px solid #3f6b55;transform:rotate(-45deg)}'
            '.pk .pk-m{margin:0;font-size:13px;color:#5b6672}'
            '.pk .pk-b{text-align:center;min-width:190px}'
            '.pk .pk-p{margin:0 0 8px;font-family:"Fredoka",sans-serif;font-weight:600;font-size:34px;line-height:1;color:#141c30}'
            '.pk .pk-btn{display:block;background:#c9a24b;color:#232B40;text-decoration:none;font-family:"Fredoka",sans-serif;font-weight:600;font-size:18px;'
            'padding:14px 24px;border-radius:11px;box-shadow:0 4px 0 #a9852f;transition:transform .1s,box-shadow .1s}'
            '.pk .pk-btn:hover{transform:translateY(-1px);box-shadow:0 5px 0 #a9852f}.pk .pk-btn:active{transform:translateY(3px);box-shadow:0 1px 0 #a9852f}'
            '.pk .pk-s{margin:8px 0 0;font-size:12px;color:#8a94a0}'
            '.pk-mini{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-top:12px;padding:10px 13px;border:1.5px solid #e8d7a6;'
            'background:#fdf8ec;border-radius:10px;text-decoration:none;color:#1f3a5f;font-weight:700;font-size:14px}'
            '.pk-mini b{font-family:"Fredoka",sans-serif;font-weight:600;color:#7a5c14;white-space:nowrap}.pk-mini:hover{border-color:#c9a24b}'
            '@media (max-width:820px){.pk{grid-template-columns:1fr;gap:16px;padding:16px;text-align:left}.pk img{max-width:460px;margin:0 auto}'
            '.pk .pk-b{min-width:0}.pk .pk-p{font-size:30px}.pk h2{font-size:21px}}'
            '.pk2{margin:26px 0;padding:18px;background:#fdf8ec;border:1.5px solid #e8d7a6;border-radius:16px}'
            '.pk2>h2{margin:0 0 2px;font-family:"Fredoka",sans-serif;font-weight:600;font-size:21px;color:#1f3a5f}.pk2>p{margin:0 0 12px;font-size:13.5px;color:#5b6672}'
            '.pk2 .pk2-g{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:12px}'
            '.pk2 .pk2-c{display:flex;flex-direction:column;background:#fff;border:1px solid #eadfbf;border-radius:11px;padding:9px}'
            '.pk2 .pk2-c img{width:100%;height:auto;display:block;border-radius:7px;margin:0 0 8px}'
            '.pk2 h3{margin:0 0 3px;font-family:"Fredoka",sans-serif;font-weight:600;font-size:15px;line-height:1.25;color:#1f3a5f}'
            '.pk2 .pk2-l{margin:0 0 8px;font-size:12px;line-height:1.4;color:#5b6672;flex:1}'
            '.pk2 .pk2-f{display:flex;align-items:center;justify-content:space-between;gap:6px;flex-wrap:wrap}'
            '.pk2 .pk2-p{font-family:"Fredoka",sans-serif;font-weight:600;font-size:18px;color:#141c30}'
            '.pk2 .pk-btn{display:inline-block;background:#c9a24b;color:#232B40;text-decoration:none;font-family:"Fredoka",sans-serif;font-weight:600;font-size:14px;padding:6px 12px;border-radius:8px;box-shadow:0 2px 0 #a9852f}'
            '.pk2 .pk-s{margin:10px 0 0;font-size:12px;color:#8a94a0;text-align:center}'
            '.pk2 .pk2-g3{grid-template-columns:repeat(3,minmax(0,1fr))}.pk2 .pk2-g4{grid-template-columns:repeat(4,minmax(0,1fr))}.pk2 h3{word-break:auto-phrase}'
            '@media (max-width:980px){.pk2 .pk2-g{grid-template-columns:repeat(3,minmax(0,1fr))}.pk2 .pk2-g4{grid-template-columns:repeat(2,minmax(0,1fr))}}'
            '@media (max-width:600px){.pk2 .pk2-g{grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}.pk2{padding:14px}}')


def pack_pair(path):
    return pack_cards(path, *PACK_PAIRS[path], ' id="pack"')


def pack_cards(path, title, sub, keys, sec_id):
    btn, secure, alt = CARD_TEXT[lang_of(path)]
    cards = ""
    for k in keys:
        slug, name, price, url, line, page = CARDS[k]
        img = f'<img src="/img/packs/{slug}.jpg" alt="{alt.format(name)}" width="720" height="480" loading="lazy">'
        link = f'<a href="{page}">' if page else f'<a href="{url}" target="_blank" rel="noopener">'
        cards += (f'<div class="pk2-c">{link}{img}</a>'
                  f'<h3>{name}</h3><p class="pk2-l">{line}</p>'
                  f'<div class="pk2-f"><span class="pk2-p">{price}</span><a class="pk-btn" href="{url}" target="_blank" rel="noopener" data-pack="{slug}">{btn}</a></div></div>')
    n = {3: " pk2-g3", 4: " pk2-g4", 6: " pk2-g3", 8: " pk2-g4"}.get(len(keys), "")
    return (f'<section class="pk2"{sec_id} aria-label="{title}"><h2>{title}</h2><p>{sub}</p><div class="pk2-g{n}">{cards}</div>'
            f'<p class="pk-s">{secure}</p></section>\n')


# Home pages where one pack is shown large above the others:
# path -> (key in CARDS, bullets, meta line, label, button)
FEATURED = {
    "/": ("/", PACKS["/"][4], "28 pages · PDF, US Letter + A4 · instant download", "Printable pack", "Get the pack", "More printable packs"),
    "/fr/": ("fr-bingo",
             ["12 cartes vierges en 6 coloris, plus des cartes 4×4 et 3×3",
              "10 cartes d'objectifs prêtes (240 idées)",
              "Un suivi mensuel et un bilan de l'année"],
             "28 pages · PDF A4 + US Letter · téléchargement immédiat", "Cahier à imprimer", "Obtenir le cahier", "Les autres cahiers"),
}


def pack_featured(path):
    key, bullets, meta, kick, btn, rest_title = FEATURED[path]
    slug, name, price, url = CARDS[key][:4]
    small, secure, alt = CARD_TEXT[lang_of(path)]
    lis = "".join(f"<li>{b}</li>" for b in bullets)
    big = (f'<section class="pk" id="pack" aria-label="{name}">'
           f'<img src="/img/packs/{slug}.jpg" alt="{alt.format(name)}" width="720" height="480" loading="lazy">'
           f'<div><p class="pk-k">{kick}</p><h2>{name}</h2><ul>{lis}</ul><p class="pk-m">{meta}</p></div>'
           f'<div class="pk-b"><p class="pk-p">{price}</p><a class="pk-btn" href="{url}" target="_blank" rel="noopener" data-pack="{slug}">{btn}</a>'
           f'<p class="pk-s">{secure}</p></div></section>\n')
    _, sub, keys = PACK_PAIRS[path]
    return big + pack_cards(path, rest_title, sub, [k for k in keys if k != key], "")


def pack_banner(path):
    p = PACKS.get(path)
    if path in FEATURED:
        return pack_featured(path)
    if path in PACK_PAIRS:
        return pack_pair(path)
    if not p:
        return ""
    slug, name, price, url, bullets, pages = p[:6]
    t = {"kick": "Printable pack", "meta": f"{pages} · US Letter + A4 · instant download", "btn": "Get the pack",
         "secure": "Secure checkout on Creem", "alt": f"Pages from the {name}", "aria": "Printable pack"}
    if len(p) > 6:
        t.update(p[6])
    lis = "".join(f"<li>{b}</li>" for b in bullets)
    return (f'<section class="pk" id="pack" aria-label="{t["aria"]}">'
            f'<img src="/img/packs/{slug}.jpg" alt="{t["alt"]}" width="720" height="480" loading="lazy">'
            f'<div><p class="pk-k">{t["kick"]}</p><h2>{name}</h2><ul>{lis}</ul><p class="pk-m">{t["meta"]}</p></div>'
            f'<div class="pk-b"><p class="pk-p">{price}</p><a class="pk-btn" href="{url}" target="_blank" rel="noopener" data-pack="{slug}">{t["btn"]}</a>'
            f'<p class="pk-s">{t["secure"]}</p></div></section>\n')


# ---------------------------------------------------------------- pack offer after saving the card
# Shown once per visit, under the save buttons, after "download PNG" or "print". It never covers the page.
# path -> (key in CARDS, title, text, button, close label)
AFTER_SAVE = {
    "/fr/": ("fr-bingo", "Ta carte est prête. Envie de la suite&nbsp;?",
             "Le cahier <b>Bingo objectifs 2027</b>&nbsp;: 12 cartes vierges, 10 cartes d'objectifs prêtes, un suivi mensuel et un bilan de l'année. 28 pages en PDF.",
             "Obtenir le cahier", "Fermer"),
}
PA_CSS = ('<style id="pa-css">.pa{position:relative;margin-top:14px;padding:12px;background:#fdf8ec;border:1.5px solid #e8d7a6;border-radius:12px;scroll-margin:90px}.pa[hidden]{display:none}'
          '.pa img{width:100%;height:auto;display:block;border-radius:8px;margin:0 0 10px}'
          '.pa .pa-t{margin:0 0 4px;font-family:"Fredoka",sans-serif;font-weight:600;font-size:17px;line-height:1.3;color:#1f3a5f}'
          '.pa .pa-d{margin:0 0 10px;font-size:14px;line-height:1.5}.pa .pa-f{display:flex;align-items:center;justify-content:space-between;gap:10px}'
          '.pa .pa-p{font-family:"Fredoka",sans-serif;font-weight:600;font-size:22px;color:#141c30;white-space:nowrap}'
          '.pa .pa-b{flex:1;text-align:center;background:#c9a24b;color:#232B40;text-decoration:none;font-family:"Fredoka",sans-serif;font-weight:600;font-size:16px;padding:11px 12px;border-radius:10px;box-shadow:0 3px 0 #a9852f}'
          '.pa .pa-x{position:absolute;top:4px;right:4px;width:44px;height:44px;border:0;background:none;padding:0;cursor:pointer}'
          '.pa .pa-x span{display:flex;align-items:center;justify-content:center;width:30px;height:30px;margin:auto;border-radius:50%;background:#fff;border:1px solid #d6dde6;color:#1f3a5f;font-size:18px;line-height:1}'
          '.pk2 .pk2-g4{grid-template-columns:repeat(4,minmax(0,1fr))}'
          '@media (min-width:821px){#pack.pk{grid-template-columns:minmax(0,440px) minmax(0,1fr) auto}}'
          '@media (max-width:980px){.pk2 .pk2-g4{grid-template-columns:repeat(2,minmax(0,1fr))}}'
          '@media (max-width:700px) and (max-height:700px){.pa img{display:none}.pa .pa-t{padding-right:34px}}'
          '@media print{.pa{display:none!important}}</style>')
# the click carries its own pack value, so it is counted apart from the buttons in the pack section
PA_JS = ('<script id="pa-js">(function(){var p=document.getElementById("pa"),K="bcg_pa",seen=false;if(!p)return;'
         'function sent(n,k){window.dataLayer=window.dataLayer||[];window.dataLayer.push({event:n,pack:k});try{if(window.clarity)window.clarity("event",n+":"+k)}catch(e){}}'
         'function show(){try{if(sessionStorage.getItem(K))seen=true;sessionStorage.setItem(K,"1")}catch(e){}if(seen)return;seen=true;p.hidden=false;'
         'var r=p.getBoundingClientRect(),c=document.getElementById("ck"),h=innerHeight-(c&&!c.hidden?c.offsetHeight:0);'
         'if(r.bottom>h)scrollBy({top:Math.min(r.bottom-h+12,r.top-70),behavior:"smooth"});sent("pack_view",p.getAttribute("data-pa"))}'
         '["png","print"].forEach(function(id){var b=document.getElementById(id);if(b)b.addEventListener("click",function(){setTimeout(show,900)})});'
         'p.querySelector(".pa-x").addEventListener("click",function(){p.hidden=true});'
         'p.querySelector(".pa-b").addEventListener("click",function(){try{if(window.clarity)window.clarity("event","pack_click:"+p.getAttribute("data-pa"))}catch(e){}})})();</script>')


def after_save(html, path):
    html = re.sub(r'<style id="pa-css">.*?</style>\n?', "", html, flags=re.S)
    html = re.sub(r'<script id="pa-js">.*?</script>\n?', "", html, flags=re.S)
    html = re.sub(r'<aside class="pa".*?</aside>\n?', "", html, flags=re.S)
    if path not in AFTER_SAVE:
        return html
    key, title, text, btn, close = AFTER_SAVE[path]
    slug, name, price, url = CARDS[key][:4]
    tag = slug + "-apres-carte"
    alt = CARD_TEXT[lang_of(path)][2].format(name)
    box = (f'<aside class="pa" id="pa" data-pa="{tag}" aria-label="{name}" hidden><img src="/img/packs/{slug}.jpg" alt="{alt}" width="720" height="480" loading="lazy">'
           f'<p class="pa-t">{title}</p><p class="pa-d">{text}</p><div class="pa-f"><span class="pa-p">{price}</span>'
           f'<a class="pa-b" href="{url}" target="_blank" rel="noopener" data-pack="{tag}">{btn}</a></div>'
           f'<button class="pa-x" type="button" aria-label="{close}"><span aria-hidden="true">×</span></button></aside>\n')
    anchor = '<div class="hint" id="msg"></div>\n'
    assert html.count(anchor) == 1, path
    html = html.replace(anchor, anchor + box, 1)
    html = html.replace("</head>", PA_CSS + "\n</head>", 1)
    return html.replace("</body>", PA_JS + "\n</body>", 1)


HOME_ICON = ('<svg class="hi" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
             '<path d="M3 10.5 12 3l9 7.5"/><path d="M5.5 9V20h13V9"/><path d="M10 20v-5.5h4V20"/></svg>')
MENU_LABEL = {"en": "Menu", "fr": "Menu", "ja": "メニュー"}

CSS = ('<style id="mm-css">'
       'nav.rel{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:-8px 0 14px}nav.rel span{font-size:13px;font-weight:700;color:#5b6672;margin-right:2px}'
       'nav.rel a{border:1.5px solid #d6dde6;background:#fff;border-radius:999px;padding:4px 12px;font-size:13.5px;font-weight:600;color:#1f3a5f;text-decoration:none;line-height:1.5}nav.rel a:hover{border-color:#1f3a5f}'
       '@media(max-width:700px){nav.rel{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;margin-right:-16px;padding-right:16px}nav.rel::-webkit-scrollbar{display:none}nav.rel a,nav.rel span{flex:none}}'
       '@media print{nav.rel{display:none}}'
       '.pkf{margin:10px 0 18px;max-width:820px;padding:9px 14px;background:#fdf8ec;border-left:3px solid #c9a24b;border-radius:0 10px 10px 0;font-size:14px;line-height:1.55;color:#3a4350}'
       '.pkf .pkf-k{font-weight:800;color:#7a5c14;text-transform:uppercase;letter-spacing:.04em;font-size:12px}.pkf b{color:#1f3a5f}.pkf .pkf-p{color:#141c30}.pkf a{color:#1f3a5f;font-weight:700;white-space:nowrap}'
       '@media print{.pkf{display:none}}'
       'header{position:relative}'
       '.mbtn{display:none;align-items:center;justify-content:center;width:40px;height:40px;margin-left:10px;border:1.5px solid #d6dde6;border-radius:10px;background:#fff;color:#1f3a5f;cursor:pointer;padding:0}'
       '.mbtn svg{width:20px;height:20px}'
       '.top nav a.on{color:#1f3a5f}.top nav a{white-space:nowrap}.top nav a .hi{width:15px;height:15px;vertical-align:-2px;margin-right:5px}'
       '.more{position:relative;display:inline-block;margin-left:16px;vertical-align:baseline}'
       '.more .mt{border:0;background:none;padding:0;font:inherit;font-size:14px;font-weight:700;color:#5b6672;cursor:pointer;white-space:nowrap;display:inline-flex;align-items:center;gap:4px}'
       '.more .mt .cr{width:12px;height:12px;flex:none}.more.open .mt .cr{transform:rotate(180deg)}.more .mt.on{color:#1f3a5f}'
       '.more .mdd{display:none;position:absolute;right:0;top:calc(100% + 12px);background:#fff;border:1px solid #d6dde6;border-radius:10px;box-shadow:0 10px 24px rgba(31,58,95,.14);padding:6px;min-width:200px;z-index:70}'
       '.more.open .mdd{display:block}'
       '.top nav .more .mdd a{display:block;margin:0;padding:9px 12px;border-radius:7px;font-size:14px}.top nav .more .mdd a:hover{background:#f3f6fa;color:#1f3a5f}'
       '@media (max-width:BPpx){'
       '.top nav{display:none!important}'
       'header.open .top nav{align-items:stretch}header.open .top nav .more{margin:0;border-top:1px solid #eef1f5;padding:10px 2px 0}'
       'header.open .top nav .more .mt{font-size:12px;color:#8a94a0;cursor:default;pointer-events:none}header.open .top nav .more .mt .cr{display:none}'
       'header.open .top nav .more .mdd{display:block;position:static;border:0;box-shadow:none;padding:0;min-width:0}'
       'header.open .top nav .more .mdd a{padding:12px 2px;font-size:16px;border-radius:0}'
       ''
       '.mbtn{display:inline-flex}'
       'header.open .top nav{display:flex!important;flex-direction:column;position:absolute;left:0;right:0;top:100%;background:#fff;border-bottom:1px solid #d6dde6;box-shadow:0 8px 18px rgba(31,58,95,.12);padding:4px 18px 10px;z-index:60}'
       'header.open .top nav a{margin:0;padding:13px 2px;font-size:16px;border-top:1px solid #eef1f5}'
       'header.open .top nav a:first-child{border-top:0}'
       '}'
       '@media (max-width:BPpx){.langs{margin-left:8px;flex-shrink:0}.langs a{padding:3px 7px;white-space:nowrap}.logo{flex-shrink:1;min-width:0}}'
       '@media (max-width:420px){.logo{font-size:19px;gap:7px}.logo svg{width:28px;height:28px}.langs a{padding:3px 6px;font-size:12px}}'
       '</style>')
BTN = ('<button class="mbtn" type="button" aria-label="{label}" aria-expanded="false" '
       'onclick="var h=this.closest(\'header\'),o=h.classList.toggle(\'open\');this.setAttribute(\'aria-expanded\',o)">'
       '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>')
JS = ('<script id="mm-js">document.addEventListener("click",function(e){var a=e.target.closest("[data-pack]");if(a){window.dataLayer=window.dataLayer||[];window.dataLayer.push({event:"pack_click",pack:a.getAttribute("data-pack")})}});document.addEventListener("click",function(e){var h=document.querySelector("header.open");'
      'if(h&&!e.target.closest(".mbtn")&&!e.target.closest("header nav")){h.classList.remove("open");var b=h.querySelector(".mbtn");if(b)b.setAttribute("aria-expanded","false")}'
      'document.querySelectorAll(".more.open").forEach(function(m){if(!m.contains(e.target)){m.classList.remove("open");m.querySelector(".mt").setAttribute("aria-expanded","false")}})});</script>')


def page_path(root, f):
    rel = os.path.relpath(f, root).replace(os.sep, "/")
    d = rel[: -len("index.html")]
    return "/" + d


PLAN_JA = ("/ja/planner/", "/ja/1nichi-schedule/", "/ja/kakeibo/", "/ja/furikaeri-sheet/", "/ja/benkyou-keikaku/", "/ja/kondate/", "/ja/shuukan-tracker/")
# Wide screens: every tool link in a second header row (EN grouped by type, JA in one line)
WIDE = {
    "en": (1100, "All tools", [
        [("Bingo", [("/", "Goal bingo"), ("/new-years-eve-bingo/", "NYE bingo"), ("/valentines-bingo/", "Valentine's"), ("/st-patricks-day-bingo/", "St. Patrick's"), ("/easter-bingo/", "Easter"), ("/couples-bingo/", "Couples"),
                    ("/reading-bingo-2027/", "Reading"), ("/blank-bingo-card-template/", "Blank card")]),
         ("Ideas", [("/new-years-resolution-ideas/", "Resolution ideas"), ("/bucket-list-ideas/", "Bucket list")])],
        [("Goals", [("/vision-board-maker/", "Vision board"), ("/wheel-of-life/", "Wheel of life"), ("/word-of-the-year-generator/", "Word of the year")]),
         ("Planners", [("/planners/", "All"), ("/weekly-planner/", "Weekly"), ("/habit-tracker/", "Habits"), ("/monthly-budget-template/", "Budget"),
                       ("/savings-challenge/", "Savings"), ("/2027-calendar-printable/", "2027 calendar"), ("/reading-log/", "Reading log")])],
    ]),
    "fr": (901, "Tous les outils", [
        [("", NAV["fr"])],
        [("Plannings", MORE["fr"][1])],
    ]),
    "ja": (1001, "すべてのツール", [
        [("", NAV["ja"] + [x for x in MORE["ja"][1] if x[0] not in PLAN_JA])],
        [("計画表", [x for x in MORE["ja"][1] if x[0] in PLAN_JA])],
    ]),
}
WIDE_CSS = ('nav.wide{display:none}'
            '@media (min-width:{W}px){{header .top nav{{display:none!important}}header .mbtn{{display:none!important}}'
            'nav.wide{{display:flex;flex-direction:column;gap:2px;padding-bottom:9px;margin-top:-4px}}nav.wide .wl{{display:flex;flex-wrap:wrap;align-items:center;column-gap:22px;row-gap:2px}}'
            'nav.wide .wg{{display:inline-flex;align-items:center;flex-wrap:wrap;column-gap:14px}}'
            'nav.wide b{{font-size:11px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#a07a24;margin-right:-4px}}'
            'nav.wide a{{color:var(--muted,#5b6672);text-decoration:none;font-size:14px;font-weight:700;line-height:28px;white-space:nowrap}}nav.wide a:hover{{color:#1f3a5f}}'
            'nav.wide a.on{{color:#1f3a5f;box-shadow:inset 0 -2px 0 #c9a24b}}nav.wide a .hi{{width:15px;height:15px;vertical-align:-2px;margin-right:5px}}nav.wide .wg+.wg{{padding-left:22px;border-left:1px solid #e3e8ee}}}}')


def wide_nav(lang, path):
    if lang not in WIDE:
        return "", ""
    w, label, lines = WIDE[lang]
    out = ""
    for line in lines:
        out += '<div class="wl">' + "".join(
            '<span class="wg">' + (f"<b>{g}</b>" if g else "") + "".join(
                (f'<a class="on" href="{h}">' if h == path else f'<a href="{h}">') + (HOME_ICON if h in ("/", "/fr/", "/ja/") else "") + f"{t}</a>"
                for h, t in links) + "</span>"
            for g, links in line) + "</div>"
    return f'<nav class="wrap wide" aria-label="{label}">{out}</nav>', WIDE_CSS.replace("{W}", str(w)).replace("{{", "{").replace("}}", "}")


def lang_of(path):
    if path.startswith("/fr/"):
        return "fr"
    if path.startswith("/ja/"):
        return "ja"
    return "en"


def apply(html, path):
    lang = lang_of(path)
    home = HOME_ICON
    nav = "".join(
        (f'<a class="on" href="{h}">' if h == path else f'<a href="{h}">') + (home if i == 0 else "") + f'{t}</a>'
        for i, (h, t) in enumerate(NAV[lang]))
    if lang in MORE:
        label, items = MORE[lang]
        cur = any(h == path for h, _ in items)
        nav += (f'<div class="more"><button class="mt{" on" if cur else ""}" type="button" aria-expanded="false" aria-haspopup="true" '
                'onclick="var m=this.parentNode,o=m.classList.toggle(\'open\');this.setAttribute(\'aria-expanded\',o)">'
                f'{label}{CARET}</button><div class="mdd">'
                + "".join((f'<a class="on" href="{h}">' if h == path else f'<a href="{h}">') + f"{t}</a>" for h, t in items)
                + "</div></div>")
    html, n = re.subn(r"<nav>.*?</nav>", "<nav>" + nav + "</nav>", html, count=1, flags=re.S)
    if not n:
        return html, False
    html = re.sub(r'<style id="mm-css">.*?</style>\n?', "", html, flags=re.S)
    html = re.sub(r'<button class="mbtn".*?</button>', "", html, flags=re.S)
    html = re.sub(r'<script id="mm-js">.*?</script>\n?', "", html, flags=re.S)
    html = html.replace("</head>", CSS.replace("BP", str(BP[lang])) + "\n</head>", 1)
    html = re.sub(r'<nav class="wrap wide".*?</nav>', "", html, flags=re.S)
    wn, wcss = wide_nav(lang, path)
    if wn:
        html = html.replace("</header>", wn + "</header>", 1)
        html = html.replace('<style id="mm-css">', '<style id="mm-css">' + wcss, 1)
    btn = BTN.format(label=MENU_LABEL[lang])
    # the button goes at the right end of the header bar
    m = re.search(r'(<div class="langs">.*?</div>)', html, flags=re.S)
    if m and m.start() < html.find("</header>"):
        html = html[: m.end()] + btn + html[m.end():]
    else:
        html = html.replace("</nav>", "</nav>" + btn, 1)
    au, al, pu, pl, tag, tu, tl, ru, rl = FOOT[lang]
    links = "".join(f'<a href="{h}">{t}</a>' for h, t in NAV[lang] + (MORE[lang][1] if lang in MORE else []))
    footer = (f'<footer class="sf"><div class="fw"><nav class="fl" aria-label="{ {"en":"Tools","fr":"Outils","ja":"ツール"}[lang] }">{links}</nav>'
              f'<div class="fm"><a href="{au}">{al}</a><i></i><a href="{pu}">{pl}</a><i></i><a href="{tu}">{tl}</a><i></i><a href="{ru}">{rl}</a><i></i><a href="mailto:support@bingocardgo.com">support@bingocardgo.com</a></div>'
              f'<p class="fc">© 2027 bingocardgo.com · {tag}</p></div></footer>')
    html = re.sub(r"<footer[^>]*>.*?</footer>", footer, html, count=1, flags=re.S)
    html = html.replace('<style id="mm-css">', '<style id="mm-css">' + FOOT_CSS + PACK_CSS + VIDEO_CSS + LIGHT_CSS, 1)
    html = re.sub(r'<section class="pk2?".*?</section>\n?', "", html, flags=re.S)
    b = pack_banner(path)
    if b:
        i = html.find('<section class="seo"')
        assert i > 0, path
        html = html[:i] + b + html[i:]
    html = video_block(html, path)
    html = slogan(html, path)
    html = html.replace("</body>", JS + "\n</body>", 1)
    html = after_save(html, path)
    html = pack_facts(html, path)
    html = home_reorder(html, path)
    html = faq_accordion(html)
    html = seo_tones(html)
    html = og_default(html, lang)
    html = consent(html, lang)
    return html, True


# ---------------------------------------------------------------- home video (YouTube, loads only on click)
VID = "nfnmkhb2dtg"
VIDEO = {
    "/": ("en", "Watch it in 49 seconds", "Three goals typed in, a full card out, then three in a row.", "Play the video", ""),
    "/fr/": ("fr", "La vidéo en 49 secondes", "Trois objectifs, une carte complète, puis trois cases alignées. Voix en anglais, sous-titres en français.", "Lire la vidéo", "fr"),
    "/ja/": ("ja", "49秒の使い方動画", "目標を3つ入れてカードを作り、1列そろえるまで。英語の音声に日本語字幕がつきます。", "動画を再生", "ja"),
}
# Lighter, warmer look on every page (loaded last, so it wins over each page's own CSS).
LIGHT_CSS = (
    'body{background:#fffaf3}header{border-bottom-color:#f1e6d6}'
    'h1,section.seo h2,.pk h2,.pk2 h2,.vd h2,#card .ttl{font-family:"Fredoka","Nunito",system-ui,sans-serif;font-weight:600}'
    'h1{color:#2b3a55}.lead{color:#5d5a55}'
    '.panel,.cardbox,.vd{border-color:#f0e4d4!important;border-radius:20px!important;box-shadow:0 4px 18px rgba(120,90,40,.07)}'
    'section.seo{border:0!important;border-radius:22px;box-shadow:0 4px 18px rgba(120,90,40,.06)}'
    'main section.seo:nth-of-type(4n+1){background:#eefaf5!important}main section.seo:nth-of-type(4n+2){background:#fff3ea!important}'
    'main section.seo:nth-of-type(4n+3){background:#f4f0fc!important}main section.seo:nth-of-type(4n){background:#eef6fd!important}'
    'section.seo h2{color:#2b3a55}'
    'section.seo h2::before{width:.55em!important;height:.55em!important;border-radius:50%!important;background:#f08a5d!important;vertical-align:.05em!important}'
    'section.seo>h2:not(:first-child),section.seo.tf h3{border-top-color:#eadfce!important}'
    '.btn{border-radius:999px}.btn:not(.primary){border-color:#eadfce}'
    'nav.rel a{border-radius:999px;background:#fff;border-color:#eadfce}'
    '.wg b{padding:2px 9px;border-radius:999px;background:#fff1e8;color:#b4400c}'
    '.wl .wg:nth-child(2) b{background:#efeafd;color:#6d3fd6}.wl+.wl .wg:nth-child(1) b{background:#e6f7f3;color:#0f766e}'
    '.wl+.wl .wg:nth-child(2) b{background:#eaf3fd;color:#1d5fa8}'
    '.slg span:nth-child(3n+1){color:#c2410c}.slg span:nth-child(3n+2){color:#0f766e}.slg span:nth-child(3n){color:#7c3aed}'
    'footer.sf{background:#fffdf9;border-top-color:#f1e6d6}'
    '#faq details{border-top:1px solid #eadfce}#faq details:last-child{border-bottom:1px solid #eadfce}'
    '#faq summary{list-style:none;cursor:pointer;display:flex;align-items:center;justify-content:space-between;gap:12px;padding:12px 2px}'
    '#faq summary::-webkit-details-marker{display:none}'
    '#faq summary h3{margin:0!important;padding:0!important;border:0!important;font-size:16px}'
    '#faq summary::after{content:"+";flex:none;width:26px;height:26px;border-radius:50%;background:#fff;color:#c2410c;font-weight:800;display:grid;place-items:center;box-shadow:0 1px 4px rgba(120,90,40,.15)}'
    '#faq details[open] summary::after{content:"\\2212"}#faq details>:not(summary){margin:0 0 14px}'
    '.hs-bar{background:var(--c1)!important}body:has(.hs-bar:not([hidden])) footer.sf{padding-bottom:90px}'

)

VIDEO_CSS = ('.vd{max-width:760px;margin:26px auto;padding:18px;background:#fff;border:1.5px solid #d6dde6;border-radius:16px}'
             '.vd h2{margin:0 0 4px;font-size:22px;color:#1f3a5f}.vd p{margin:0 0 14px;color:#5b6672;font-size:15px}'
             '.vd-f{position:relative;display:block;width:100%;aspect-ratio:16/9;border:0;padding:0;border-radius:12px;overflow:hidden;background:#1f3a5f;cursor:pointer}'
             '.vd-f img{display:block;width:100%;height:100%;object-fit:cover}'
             '.vd-f i{position:absolute;left:50%;top:50%;width:84px;height:84px;margin:-42px 0 0 -42px;border-radius:50%;background:#e8b04a;box-shadow:0 6px 20px rgba(0,0,0,.3)}'
             '.vd-f i:after{content:"";position:absolute;left:33px;top:24px;border-style:solid;border-width:18px 0 18px 28px;border-color:transparent transparent transparent #1f3a5f}'
             '.vd-f:hover i,.vd-f:focus-visible i{background:#f2c565}.vd iframe{display:block;width:100%;aspect-ratio:16/9;border:0;border-radius:12px}'
             '@media (max-width:600px){.vd{padding:14px}.vd-f i{width:64px;height:64px;margin:-32px 0 0 -32px}.vd-f i:after{left:25px;top:18px;border-width:14px 0 14px 22px}}')


SLOGAN = {"/": "Pledge. Plan. Play.", "/fr/": "S'engager. Planifier. Jouer.", "/ja/": "決める。計画する。楽しむ。"}


def faq_accordion(html):
    """FAQ sections: each question (h3) and its answer fold into <details>. The h3 and the
    answer text stay in the page, so search engines still read every answer."""
    m = re.search(r'(<section class="seo[^"]*" id="faq">)(.*?)(</section>)', html, flags=re.S)
    if not m:
        return html
    body = re.sub(r'</?details[^>]*>|</?summary>', "", m.group(2))
    parts = re.split(r'(?=<h3>)', body)
    out, first = [parts[0].rstrip() + "\n"], True
    for part in parts[1:]:
        q, rest = part.split("</h3>", 1)
        marks = re.findall(r"<!--.*?-->", rest)     # markers other scripts insert after; keep them outside
        rest = re.sub(r"\s*<!--.*?-->\s*", "\n", rest).strip()
        out.append(f'<details{" open" if first else ""}><summary>{q}</h3></summary>{rest}</details>\n' + "".join(x + "\n" for x in marks))
        first = False
    return html[:m.start()] + m.group(1) + "".join(out) + m.group(3) + html[m.end():]


def home_reorder(html, path):
    """Home pages: nothing between the intro and the generator. The "also free" links move
    below the tool (just above the packs); the one-line pack summary is dropped, since the
    pack section sits right there."""
    if path not in ("/", "/fr/", "/ja/"):
        return html
    html = re.sub(r'<p class="pkf">.*?</p>\n?', "", html, count=1, flags=re.S)
    m = re.search(r'<nav class="rel".*?</nav>\n?', html, flags=re.S)
    if not m:
        return html
    nav = m.group(0).rstrip("\n") + "\n"
    html = html[:m.start()] + html[m.end():]
    i = html.find('<section class="pk')
    assert i > 0, path
    return html[:i].rstrip() + "\n\n" + nav + "\n" + html[i:]


def slogan(html, path):
    html = re.sub(r'<p class="slg">.*?</p>\n?', "", html)
    if path in SLOGAN:
        words = re.findall(r"[^.。]+[.。]", SLOGAN[path])
        slg = "".join(f"<span>{w.strip()}</span>" + ("" if w.endswith("。") else " ") for w in words).strip()
        html = html.replace("<h1>", f'<p class="slg">{slg}</p>\n<h1>', 1)
    return html


def video_block(html, path):
    html = re.sub(r'<section class="vd".*?</section>\n?', "", html, flags=re.S)
    html = re.sub(r'<script type="application/ld\+json" id="vd-ld">.*?</script>\n?', "", html, flags=re.S)
    if path not in VIDEO:
        return html
    lang, h, sub, play, cc = VIDEO[path]
    src = f"https://www.youtube-nocookie.com/embed/{VID}?autoplay=1&rel=0&playsinline=1"
    if cc:
        src += f"&cc_load_policy=1&cc_lang_pref={cc}&hl={cc}"
    img = f"/img/video/home-{lang}.jpg"
    sec = (f'<section class="vd" id="video" aria-label="{h}"><h2>{h}</h2><p>{sub}</p>'
           f'<button class="vd-f" type="button" data-src="{src}" aria-label="{play}"><img src="{img}" width="1280" height="720" alt="" loading="lazy"><i></i></button>'
           '<script>document.currentScript.previousElementSibling.addEventListener("click",function(){var f=document.createElement("iframe");'
           'f.src=this.getAttribute("data-src");f.title=this.getAttribute("aria-label");f.allow="autoplay; encrypted-media; picture-in-picture; fullscreen";f.allowFullscreen=true;'
           'this.replaceWith(f)})</script></section>\n')
    i = html.find('<section class="seo"')
    assert i > 0, path
    html = html[:i] + sec + html[i:]
    ld = {"@context": "https://schema.org", "@type": "VideoObject",
          "name": "Turn Your 2027 Goals Into a Bingo Card in 49 Seconds",
          "description": "Type three goals, get a full 2027 bingo card, then get three in a row. Made with bingocardgo.com.",
          "thumbnailUrl": [f"https://www.bingocardgo.com{img}", f"https://i.ytimg.com/vi/{VID}/hqdefault.jpg"],
          "uploadDate": "2026-12-29T12:00:00+07:00", "duration": "PT49S", "inLanguage": "en",
          "embedUrl": f"https://www.youtube.com/embed/{VID}", "url": f"https://www.youtube.com/watch?v={VID}"}
    html = html.replace("</head>", '<script type="application/ld+json" id="vd-ld">' + json.dumps(ld, ensure_ascii=False) + "</script>\n</head>", 1)
    return html


# ---------------------------------------------------------------- cookie consent (EEA, UK, Switzerland)
# Same rule as ichingyui.com: visitors from these countries see the banner, and no statistics script
# (GTM/GA, Clarity, pvuv) runs until they accept. /api/geo returns the country from Vercel's header.
CK_SRC = ("googletagmanager.com", "clarity.ms", "pvuv.ai")
CK_TEXT = {
    "en": ("May we use statistics cookies?", "We use Google, Clarity and pvuv to see which pages are read and to fix what is hard to use. They stay off unless you accept. If you decline, every tool still works.",
           "Privacy Policy", "Decline", "Accept", "Cookie settings", "/privacy/"),
    "fr": ("Pouvons-nous utiliser des cookies de statistiques ?", "Nous utilisons Google, Clarity et pvuv pour savoir quelles pages sont lues et corriger ce qui est difficile à utiliser. Ils restent désactivés tant que tu n'acceptes pas. Si tu refuses, tous les outils fonctionnent quand même.",
           "Politique de confidentialité", "Refuser", "Accepter", "Paramètres des cookies", "/fr/privacy/"),
    "ja": ("集計のCookieを使ってもよいですか", "どのページが読まれているかを知り、使いにくいところを直すために、Google・Clarity・pvuvを使います。同意するまで動きません。断っても、すべてのツールを使えます。",
           "プライバシーポリシー", "同意しない", "同意する", "Cookieの設定", "/ja/privacy/"),
}
CK_CSS = ('<style id="ck-css">.ck{position:fixed;left:0;right:0;bottom:0;z-index:80;display:flex;align-items:center;justify-content:center;gap:12px 32px;'
          'padding:14px max(4vw,16px);background:#fff;color:#1d232b;border-top:1.5px solid #d6dde6;box-shadow:0 -8px 24px rgba(31,58,95,.18);font-family:"Nunito",system-ui,sans-serif}'
          '.ck[hidden]{display:none}.ck>div{max-width:680px}.ck h2{margin:0;font-size:17px;line-height:1.4;font-family:inherit;font-weight:800;color:#1f3a5f}.ck h2:focus{outline:0}'
          '.ck p{margin:.2em 0 0;font-size:14px;line-height:1.55}.ck a{color:#1f3a5f}.ck .ck2{display:flex;gap:10px;margin:0;flex:none}'
          '.ck button{min-height:44px;min-width:120px;padding:6px 16px;font:inherit;font-weight:800;font-size:15px;border-radius:10px;cursor:pointer;border:1.5px solid #1f3a5f;background:#fff;color:#1f3a5f}'
          '.ck button[data-ck="1"]{background:#1f3a5f;color:#fff}'
          'footer.sf .ckset{border:0;background:none;padding:0;font:inherit;color:#5b6672;text-decoration:underline;cursor:pointer}footer.sf #ckset[hidden]{display:none}'
          '@media(max-width:700px){.ck{flex-direction:column;align-items:stretch;padding:12px 16px 14px}.ck p{font-size:13px}.ck button{flex:1;min-width:0}}'
          '@media print{.ck{display:none!important}}</style>')
CK_JS = (r"""<script id="ck-js">(function(){var K="bcg_ck",G="bcg_geo",d=document,v,m=/(?:^|; )bcg_ck=([01])/.exec(d.cookie);v=m&&m[1];
function q(s){return d.querySelector(s)}
function run(){d.querySelectorAll('script[type="text/plain"][data-ck]').forEach(function(s){var n=d.createElement("script");
for(var i=0;i<s.attributes.length;i++){var a=s.attributes[i];if(a.name!=="type"&&a.name!=="data-ck")n.setAttribute(a.name,a.value)}n.text=s.text;s.parentNode.replaceChild(n,s)})}
function eu(){var b=q("#ckset");if(b)b.hidden=false}
function ask(){eu();var c=q("#ck");if(c){c.hidden=false}}
function set(x){var was=v==="1";v=x;d.cookie=K+"="+x+"; Path=/; Max-Age=15552000; SameSite=Lax"+(location.protocol==="https:"?"; Secure":"");
var c=q("#ck");if(c)c.hidden=true;if(x==="1")run();
if(x==="0"){var h=location.hostname.split(".");d.cookie.split("; ").forEach(function(c){var k=c.split("=")[0];if(!k||/^bcg_/.test(k))return;
for(var i=0;i<=h.length;i++){d.cookie=k+"=; Path=/; Max-Age=0"+(i<h.length?"; Domain="+h.slice(i).join("."):"")}});if(was)location.reload()}}
d.addEventListener("click",function(e){var b=e.target.closest("[data-ck]");if(!b||b.tagName==="SCRIPT")return;var x=b.getAttribute("data-ck");if(x==="")return ask();set(x)});
function start(){if(v==="1")return eu(),run();if(v==="0")return eu();var g;try{g=localStorage.getItem(G)}catch(e){}
if(g){var p=g.split("|");if(+p[1]>Date.now())return p[0]==="1"?ask():run()}
fetch("/api/geo",{cache:"no-store"}).then(function(r){return r.json()}).then(function(j){try{localStorage.setItem(G,(j.eu?"1":"0")+"|"+(Date.now()+2592e6))}catch(e){}j.eu?ask():run()}).catch(ask)}
if(d.readyState==="loading")d.addEventListener("DOMContentLoaded",start);else start()})();</script>""")


def consent(html, lang):
    h2, p, pl, no, yes, setl, pu = CK_TEXT[lang]
    html = re.sub(r'<style id="ck-css">.*?</style>\n?', "", html, flags=re.S)
    html = re.sub(r'<script id="ck-js">.*?</script>\n?', "", html, flags=re.S)
    html = re.sub(r'<section class="ck".*?</section>\n?', "", html, flags=re.S)
    # make every statistics script inert until consent
    def inert(m):
        attrs, body = m.group(1), m.group(2)
        if 'type="text/plain"' in attrs or not any(k in attrs or k in body for k in CK_SRC):
            return m.group(0)
        return f'<script type="text/plain" data-ck="1"{attrs}>{body}</script>'
    html = re.sub(r"<script(\b[^>]*)>(.*?)</script>", inert, html, flags=re.S)
    if 'data-ck="1"' not in html:
        return html
    banner = (f'<section class="ck" id="ck" aria-labelledby="ckh" hidden><div><h2 id="ckh" tabindex="-1">{h2}</h2><p>{p} <a href="{pu}">{pl}</a></p></div>'
              f'<p class="ck2"><button type="button" data-ck="0">{no}</button><button type="button" data-ck="1">{yes}</button></p></section>\n')
    html = html.replace("</head>", CK_CSS + "\n</head>", 1)
    html = html.replace("</body>", banner + CK_JS + "\n</body>", 1)
    html = html.replace('<a href="mailto:support@bingocardgo.com">support@bingocardgo.com</a></div>',
                        f'<a href="mailto:support@bingocardgo.com">support@bingocardgo.com</a><span id="ckset" hidden><i></i><button type="button" class="ckset" data-ck="">{setl}</button></span></div>', 1)
    return html


# ---------------------------------------------------------------- pack facts (top of page, Product schema, llms.txt)
# Packs are PDF downloads: no shipping cost, delivered at once, no returns (see /refund-policy/).
SHIP_COUNTRIES = {"USD": ["US", "GB", "CA", "AU"], "EUR": ["FR", "BE", "CH", "CA"], "JPY": ["JP"]}


def return_policy(cur):
    return {"@type": "MerchantReturnPolicy", "applicableCountry": SHIP_COUNTRIES[cur],
            "returnPolicyCategory": "https://schema.org/MerchantReturnNotPermitted",
            "merchantReturnLink": "https://www.bingocardgo.com/refund-policy/"}


def shipping(cur):
    return {"@type": "OfferShippingDetails",
            "shippingRate": {"@type": "MonetaryAmount", "value": "0", "currency": cur},
            "shippingDestination": [{"@type": "DefinedRegion", "addressCountry": c} for c in SHIP_COUNTRIES[cur]],
            "deliveryTime": {"@type": "ShippingDeliveryTime",
                             "handlingTime": {"@type": "QuantitativeValue", "minValue": 0, "maxValue": 0, "unitCode": "DAY"},
                             "transitTime": {"@type": "QuantitativeValue", "minValue": 0, "maxValue": 0, "unitCode": "DAY"}}}

# key -> (lang, source key in PACKS or CARDS, ISO currency, amount, pages, formats, what is inside, sold on)
FACTS = {
    "en-bingo": ("en", "/", "USD", "4.90", 28, "PDF, US Letter + A4",
                 "12 blank cards in 6 colors, 4×4 and 3×3 cards, 10 ready-made goal cards (240 goals), a monthly tracker and a year-end review", "Creem"),
    "en-planner": ("en", "/2027-calendar-printable/", "USD", "4.90", 87, "PDF, US Letter + A4, weeks starting Sunday or Monday (4 files)",
                   "year at a glance with US holidays, goals and birthday pages, 12 monthly pages, 53 weekly pages, 12 monthly reviews and notes pages", "Creem"),
    "en-habit": ("en", "/habit-tracker/", "USD", "3.90", 21, "PDF, US Letter (weeks start Sunday) + A4 (weeks start Monday)",
                 "12 monthly trackers dated for 2027 (up to 15 habits each), 3 year-at-a-glance pages, 2 thirty-day challenges, a habit planner and a monthly review", "Creem"),
    "en-savings": ("en", "/savings-challenge/", "USD", "3.90", 19, "PDF, US Letter (in $) + A4 (any currency)",
                   "the 52 Week Challenge in 5 versions (up to $13,780), the 100 Envelope Challenge with 100 labels, $1,000 to $10,000 goal charts, sinking funds and a monthly log", "Creem"),
    "en-wheel": ("en", "/wheel-of-life/", "USD", "3.90", 14, "PDF, US Letter + A4",
                 "wheels with 8, 10 and 12 areas, a today / goal wheel, questions for each area, a 90-day action plan, quarterly check-ins and a year-end review", "Creem"),
    "fr-bingo": ("fr", "fr-bingo", "EUR", "3.90", 28, "PDF, A4 + US Letter",
                 "12 cartes vierges en 6 coloris, cartes 4×4 et 3×3, 10 cartes d'objectifs prêtes (240 idées), un suivi mensuel et un bilan de l'année", "Creem"),
    "fr-agenda": ("fr", "fr-agenda", "EUR", "4.90", 87, "PDF, A4 + US Letter, semaines du lundi au dimanche",
                  "vue de l'année avec les jours fériés français, objectifs, anniversaires, 12 mois, 53 semaines numérotées, 12 bilans mensuels et des pages de notes", "Creem"),
    "fr-habitudes": ("fr", "fr-habitudes", "EUR", "3.90", 21, "PDF, A4 + US Letter, semaines du lundi au dimanche",
                     "12 suivis mensuels datés 2027 (jusqu'à 15 habitudes), 3 vues de l'année, 2 défis de 30 jours, un plan d'habitudes et un bilan du mois", "Creem"),
    "fr-defi": ("fr", "/fr/defi-52-semaines/", "EUR", "3.90", 19, "PDF, A4 + US Letter, en euros",
                "le défi 52 semaines en 5 versions (jusqu'à 13 780 €), le défi 100 enveloppes avec 100 étiquettes, des objectifs de 1 000 à 10 000 €, des cagnottes et un suivi mensuel", "Creem"),
    "fr-roue": ("fr", "/fr/roue-de-la-vie/", "EUR", "3.90", 14, "PDF, A4 + US Letter",
                "roues à 8, 10 et 12 domaines, roue aujourd'hui / objectif, questions par domaine, plan d'action sur 90 jours, suivi trimestriel et bilan de l'année", "Creem"),
    "ja-mandala": ("ja", "/ja/mandala-chart/", "JPY", "1000", 16, "A4のPDF",
                   "空白シート4色＋モノクロ、3×3の整理シート、81マスすべて埋まった記入例5種、行動計画シート、月次・年間ふりかえりシート", "ココナラ"),
    "ja-techo": ("ja", "/ja/2027-calendar/", "JPY", "1000", 88, "A4のPDF（A5に縮小印刷も可）、月曜始まり",
                 "祝日入りの年間カレンダー、月間カレンダー12枚、週間ページ53枚、目標・誕生日リスト、月ごとのふりかえり、メモ・ドット方眼", "ココナラ"),
    "ja-fuutou": ("ja", "/ja/fuutou-chokin/", "JPY", "1000", 20, "A4のPDF",
                  "そのまま折れる封筒10種、年間計画表、月の袋分け記録表、100封筒チャレンジ記録表、番号ラベル1〜100", "ココナラ"),
}
FACTS.update({
    "en-weekly": ("en", "/weekly-planner/", "USD", "3.90", 23, "PDF, US Letter + A4, Monday and Sunday start",
                  "8 undated weekly layouts (classic, vertical, horizontal, time blocks, student, family, work, habits), a monthly calendar, a weekly review, a meal plan and notes", "Creem"),
    "en-budget": ("en", "/monthly-budget-template/", "USD", "3.90", 35, "PDF, US Letter + A4",
                  "12 monthly budgets and 12 expense trackers dated for 2027, a yearly overview, a bill tracker, financial goals, sinking funds, a debt snowball and payoff tracker, savings goals and a no-spend challenge", "Creem"),
    "en-spring": ("en", "/st-patricks-day-bingo/", "USD", "3.90", 56, "PDF, US Letter + A4",
                  "for St. Patrick's Day and for Easter: 30 different 5×5 cards, 16 easier 4×4 cards, cut-out caller cards, a caller checklist and blank cards", "Creem"),
    "en-reading": ("en", "/reading-log/", "USD", "3.90", 51, "PDF, US Letter + A4",
                   "reading goals, a 52-book tracker, a book log for 60 books, 24 book review pages, to-read lists, favorite quotes, a series tracker, reading bingo and 12 monthly reading logs for kids", "Creem"),
    "fr-semainier": ("fr", "/fr/semainier/", "EUR", "3.90", 26, "PDF, A4 + US Letter",
                     "8 semainiers non datés (classique, colonnes, créneaux horaires, étudiant, famille, travail, habitudes, menus), 12 mois 2027 avec les jours fériés, les vacances scolaires des zones A, B, C et un bilan de la semaine", "Creem"),
    "fr-revision": ("fr", "/fr/planning-de-revision/", "EUR", "3.90", 42, "PDF, A4 + US Letter",
                    "calendrier des épreuves, rétroplanning de mars à juillet 2027, inventaire des chapitres pour 8 matières, 12 plannings de semaine, suivi de la méthode des J, fiches de révision et suivi des annales", "Creem"),
    "ja-kakeibo": ("ja", "/ja/kakeibo/", "JPY", "1000", 32, "A4のPDF",
                   "月の家計簿12か月分、毎日の支出記録12か月分、年間の収支一覧、特別費の年間計画、固定費の見直しシート、目的別貯金の記録、1年のふりかえり", "ココナラ"),
    "ja-schedule": ("ja", "/ja/1nichi-schedule/", "JPY", "1000", 21, "A4のPDF",
                    "縦型（30分・1時間）と24時間の円グラフ、記入例6種（縦型と円グラフ）、1週間のタイムスケジュール、子ども用「夏休みの1日」、平日と休日の比べ表", "ココナラ"),
})
# pages -> packs to state at the top (first one in full, the rest by name and price)
FACT_PAGES = {
    "/": ["en-bingo", "en-planner", "en-habit", "en-savings", "en-wheel", "en-weekly", "en-budget", "en-reading", "en-spring"],
    "/word-of-the-year-generator/": ["en-bingo"],
    "/2027-calendar-printable/": ["en-planner"], "/habit-tracker/": ["en-habit"], "/savings-challenge/": ["en-savings"], "/wheel-of-life/": ["en-wheel"],
    "/fr/": ["fr-bingo", "fr-agenda", "fr-habitudes", "fr-defi", "fr-roue", "fr-semainier", "fr-revision"],
    "/fr/defi-52-semaines/": ["fr-defi"], "/fr/roue-de-la-vie/": ["fr-roue"],
    "/ja/": ["ja-mandala", "ja-techo", "ja-fuutou", "ja-kakeibo", "ja-schedule"],
    "/weekly-planner/": ["en-weekly"], "/monthly-budget-template/": ["en-budget"], "/st-patricks-day-bingo/": ["en-spring"], "/easter-bingo/": ["en-spring"],
    "/reading-log/": ["en-reading"], "/reading-bingo-2027/": ["en-reading"],
    "/fr/semainier/": ["fr-semainier"], "/fr/to-do-list/": ["fr-semainier"], "/fr/planning-de-revision/": ["fr-revision"],
    "/ja/kakeibo/": ["ja-kakeibo"], "/ja/1nichi-schedule/": ["ja-schedule"], "/ja/benkyou-keikaku/": ["ja-schedule"],
    "/ja/mandala-chart/": ["ja-mandala"], "/ja/2027-calendar/": ["ja-techo"], "/ja/fuutou-chokin/": ["ja-fuutou"],
}
FACT_TEXT = {
    "en": ("Printable pack", "{n}-page {f}", "See the pack", "Also:", "Sold on {p}, instant download."),
    "fr": ("Cahier à imprimer", "{n} pages, {f}", "Voir le cahier", "Aussi :", "Vendu sur {p}, téléchargement immédiat."),
    "ja": ("印刷用テンプレート", "全{n}ページ・{f}", "くわしく見る", "ほかに：", "{p}で販売・購入後すぐにダウンロード"),
}


def fact(k):
    lang, src, cur, amt, n, f, inside, plat = FACTS[k]
    if src in CARDS and not src.startswith("/"):
        slug, name, price, url = CARDS[src][:4]
    else:
        slug, name, price, url = PACKS[src][:4]
    return dict(lang=lang, cur=cur, amt=amt, n=n, f=f, inside=inside, plat=plat, slug=slug, name=name, price=price, url=url)


def pack_facts(html, path):
    html = re.sub(r'<p class="pkf">.*?</p>\n?', "", html, flags=re.S)
    html = re.sub(r'<script type="application/ld\+json" id="pk-ld">.*?</script>\n?', "", html, flags=re.S)
    keys = FACT_PAGES.get(path)
    if not keys or 'class="lead"' not in html:
        return html
    F = [fact(k) for k in keys]; a = F[0]
    kick, pages, see, also, sold = FACT_TEXT[a["lang"]]
    sep = "・" if a["lang"] == "ja" else " · "
    ja = a["lang"] == "ja"; dot, com = ("。", "、") if ja else (". ", ", ")
    line = (f'<p class="pkf"><span class="pkf-k">{kick}</span> <b>{a["name"]}</b>{sep}<b class="pkf-p">{a["price"]}</b>{sep}'
            f'{pages.format(n=a["n"], f=a["f"])}{(sep + a["inside"]) if len(F) == 1 else ""}{dot}{sold.format(p=a["plat"])}{"。" if ja else ""}')
    if len(F) > 1:
        n = len(F) - 1
        more = {"en": f"{n} more packs below.", "fr": f"{n} autres cahiers plus bas.", "ja": f"ほかに{n}点。"}[a["lang"]]
        line += ("" if ja else " ") + more
        see = {"en": "See all packs", "fr": "Voir les cahiers", "ja": "一覧を見る"}[a["lang"]]
    line += f' <a href="#pack">{see}</a></p>\n'
    if '<nav class="rel"' in html:   # after the "also free" links
        html = re.sub(r'(<nav class="rel".*?</nav>\n?)', lambda m: m.group(1) + ("" if m.group(1).endswith("\n") else "\n") + line, html, count=1, flags=re.S)
    else:
        html = re.sub(r'(<p class="lead"[^>]*>.*?</p>\n?)', lambda m: m.group(1) + ("" if m.group(1).endswith("\n") else "\n") + line, html, count=1, flags=re.S)
    ld = [{"@type": "Product", "name": x["name"], "description": (f'{x["n"]}ページ・{x["f"]}：{x["inside"]}。' if x["cur"] == "JPY" else f'{x["n"]} pages, {x["f"]} : {x["inside"]}.' if x["cur"] == "EUR" else f'{x["n"]} pages, {x["f"]}: {x["inside"]}.'),
           "image": f"https://www.bingocardgo.com/img/packs/{x['slug']}.jpg", "brand": {"@type": "Brand", "name": "bingocardgo"},
           "offers": {"@type": "Offer", "price": x["amt"], "priceCurrency": x["cur"], "availability": "https://schema.org/InStock", "url": x["url"],
                      "hasMerchantReturnPolicy": return_policy(x["cur"]), "shippingDetails": shipping(x["cur"])}} for x in F]
    import json
    js = json.dumps({"@context": "https://schema.org", "@graph": ld}, ensure_ascii=False)
    return html.replace("</head>", f'<script type="application/ld+json" id="pk-ld">{js}</script>\n</head>', 1)


LLMS_HEAD = {"en": "### English (Creem, USD)", "fr": "### Français (Creem, EUR)", "ja": "### 日本語 (ココナラ, JPY)"}


def llms_packs(root):
    p = os.path.join(root, "llms.txt")
    s = open(p, encoding="utf-8").read()
    s = re.sub(r"\n## Printable packs \(paid\).*?<!--/packs-->\n?", "\n", s, flags=re.S)
    out = ["", "## Printable packs (paid)", "Everything on the site is free. These optional PDF packs are sold separately; prices include all pages listed.", ""]
    for lang in ("en", "fr", "ja"):
        out.append(LLMS_HEAD[lang])
        for k in FACTS:
            if FACTS[k][0] != lang:
                continue
            x = fact(k)
            out.append(f'- {x["name"]}: {x["price"]}, {x["n"]} pages, {x["f"]}. Includes {x["inside"]}. Buy: {x["url"]}')
        out.append("")
    s = s.rstrip("\n") + "\n" + "\n".join(out) + "<!--/packs-->\n"
    open(p, "w", encoding="utf-8").write(s)



SEO_CSS = ('<style id="seo-css">section.seo.t2{background:#f3f6fa;border-color:#dce4ee}section.seo.tf{background:#fdf8ec;border-color:#ecdfbd}'
           'section.seo h2{color:#1f3a5f}section.seo h2::before{content:"";display:inline-block;width:5px;height:.85em;background:#c9a24b;border-radius:3px;margin-right:10px;vertical-align:-.04em}'
           'section.seo>h2:not(:first-child){margin-top:26px;padding-top:20px;border-top:1px dashed #cfd8e3}'
           'section.seo.tf h3{color:#1f3a5f;margin:18px 0 4px;padding-top:14px;border-top:1px solid #ecdfbd}section.seo.tf h2+h3{border-top:0;padding-top:0}'
           '@media print{section.seo.t2,section.seo.tf{background:#fff}}</style>')
FAQ_H = ("FAQ", "Questions fréquentes", "Foire aux questions", "よくある質問", "よくあるご質問", "Q&A")


def seo_tones(html):
    """Alternate the text sections: white / light blue-grey; the FAQ section in cream."""
    html = re.sub(r'<style id="seo-css">.*?</style>\n?', "", html, flags=re.S)
    html = re.sub(r'<section class="seo(?: t2| tf)"', '<section class="seo"', html)
    n = [0]
    def tone(m):
        i = m.start(); body = html[i:html.find("</section>", i)]
        h2 = re.search(r"<h2[^>]*>(.*?)</h2>", body, re.S)
        faq = 'id="faq"' in m.group(0) or (h2 and any(k in re.sub(r"<[^>]+>", "", h2.group(1)) for k in FAQ_H))
        if faq:
            return m.group(0).replace('class="seo"', 'class="seo tf"')
        n[0] += 1
        return m.group(0).replace('class="seo"', 'class="seo t2"') if n[0] % 2 == 0 else m.group(0)
    html = re.sub(r'<section class="seo"[^>]*>', tone, html)
    if 'class="seo' in html:
        html = html.replace("</head>", SEO_CSS + "\n</head>", 1)
    return html

def og_default(html, lang):
    """Pages without their own share image get the home page image of their language."""
    html = re.sub(r"<!--ogd-->.*?<!--/ogd-->\n?", "", html, flags=re.S)
    if 'property="og:image"' in html or "noindex" in html:
        return html
    img = f"https://www.bingocardgo.com/img/og/home-{lang}.png"
    tags = [f'<meta property="og:image" content="{img}">', '<meta property="og:image:width" content="1200">',
            '<meta property="og:image:height" content="630">']
    m = re.search(r'<link rel="canonical" href="([^"]+)"', html)
    if m and 'property="og:url"' not in html:
        tags.insert(0, f'<meta property="og:url" content="{m.group(1)}">')
    if 'property="og:site_name"' not in html:
        tags.append('<meta property="og:site_name" content="bingocardgo">')
    if 'name="twitter:card"' not in html:
        tags.append('<meta name="twitter:card" content="summary_large_image">')
    tags.append(f'<meta name="twitter:image" content="{img}">')
    return html.replace("</head>", "<!--ogd-->" + "".join(tags) + "<!--/ogd-->\n</head>", 1)


def main(root):
    for dp, dn, fn in os.walk(root):
        dn[:] = [d for d in dn if not d.startswith(".") and d not in ("node_modules", "scripts")]
        for f in fn:
            if f != "index.html":
                continue
            p = os.path.join(dp, f)
            s = open(p, encoding="utf-8").read()
            out, ok = apply(s, page_path(root, p))
            if ok and out != s:
                open(p, "w", encoding="utf-8").write(out)
                print("chrome", p)
    llms_packs(root)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
