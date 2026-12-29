"""Planner pages, batch 2: monthly budget template (EN), 家計簿 (JA),
reading log (EN), 振り返りシート (JA)."""

MONTHS = [f"2026-12"] + [f"2027-{m:02d}" for m in range(1, 13)]
EN_M = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def month_opts(lang):
    out = []
    for v in MONTHS:
        y, m = map(int, v.split("-"))
        out.append((v, f"{y}年{m}月" if lang == "ja" else f"{EN_M[m-1]} {y}"))
    return out


BUDGET_ALTS = [("en", "/monthly-budget-template/"), ("ja", "/ja/kakeibo/"), ("x-default", "/monthly-budget-template/")]

BUDGET_EN = dict(
    lang="en", path="/monthly-budget-template/", alts=BUDGET_ALTS, app_name="Monthly Budget Template",
    title="Monthly Budget Template – Free Printable Budget Planner (Auto Totals)",
    desc="Free monthly budget template: type your income, bills, spending and savings, see budget vs actual and what is left over, then print it on one page or save a PDF. No sign-up.",
    h1="Free Monthly Budget Template",
    lead=("Plan the month on one page: write what you expect to earn and spend in the Budget column, then fill in the Actual column as the month goes. "
          "Totals, differences and \"left over\" are worked out for you. Rename any category, choose your currency, then print it (Letter or A4) or save it as a PDF. "
          'Your numbers stay in this browser. Saving for something? Pair it with the <a href="/savings-challenge/">52 week savings challenge</a>.'),
    controls=[dict(id="month", label="Month", type="select", options=month_opts("en")),
              dict(id="cur", label="Currency", type="select", options=[("$", "$ (USD, CAD, AUD…)"), ("£", "£ (GBP)"), ("€", "€ (EUR)"), ("₹", "₹ (INR)"), ("", "No symbol")])],
    t={"sav": "Savings & debt"},
    cfg={"kind": "budget", "key": "budget_en", "sheetTitle": "Monthly Budget", "cur": "$", "def": {"month": "MONTH", "cur": "$"},
         "sections": [
             {"t": "Income", "inc": True, "col": 1, "rows": ["Paycheck", "Side income", "Other income"], "extra": 1},
             {"t": "Savings &amp; debt", "sav": True, "col": 1, "rows": ["Emergency fund", "Retirement", "Sinking funds", "Credit card payment", "Loan payment"], "extra": 1},
             {"t": "Fixed expenses", "col": 2, "rows": ["Rent / mortgage", "Utilities", "Phone & internet", "Insurance", "Car payment", "Transport", "Subscriptions", "Childcare"], "extra": 1},
             {"t": "Variable expenses", "col": 2, "rows": ["Groceries", "Eating out", "Gas / fuel", "Household", "Health", "Clothing", "Fun & hobbies", "Gifts", "Personal care"], "extra": 2}],
         "extra": [{"type": "lines", "t": "Notes &amp; goals for the month", "n": 4, "ck": False}]},
    seo='''<section class="seo" id="how">
<h2>How to use this monthly budget template</h2>
<ol>
<li><b>Start with income.</b> Write the money you expect to receive this month after tax: your paycheck, side income, child benefit, anything regular. If your income changes from month to month, use the lowest amount you can count on.</li>
<li><b>Pay yourself first.</b> In "Savings &amp; debt", decide how much goes to your emergency fund, retirement, sinking funds (money set aside for yearly costs like car repairs or holidays) and extra debt payments. Putting these before spending makes them happen.</li>
<li><b>List fixed expenses.</b> Rent or mortgage, utilities, phone, insurance, car payment, subscriptions: bills that are about the same every month. Check last month's bank statement so nothing is missing.</li>
<li><b>Plan variable expenses.</b> Groceries, eating out, fuel, clothes, fun. These are where most budgets go over, so give each one a realistic number based on what you spent last month.</li>
<li><b>Check "Left over".</b> The box at the top shows income minus expenses, savings and debt. If it is negative, lower a variable category or move money from a goal. If it is positive, give the extra a job (more savings or debt) rather than leaving it unplanned.</li>
<li><b>Fill in "Actual" during the month.</b> Once a week, add up what you spent in each category. The Difference column turns red when a category goes over budget, so you can adjust before the month ends.</li>
</ol>
</section>
<section class="seo">
<h2>Popular budgeting methods (and how to use them here)</h2>
<table>
<tr><th>Method</th><th>How it works</th><th>On this template</th></tr>
<tr><td>50/30/20 rule</td><td>About 50% of take-home pay for needs, 30% for wants, 20% for savings and debt.</td><td>Fixed expenses and groceries are mostly "needs", the rest of variable spending is "wants", and the Savings &amp; debt section is your 20%.</td></tr>
<tr><td>Zero-based budget</td><td>Every dollar gets a job, so income minus everything planned equals zero.</td><td>Adjust the Budget column until "Left over" shows 0.</td></tr>
<tr><td>Envelope method</td><td>Cash for each spending category goes into its own envelope; when it is empty, spending stops.</td><td>Use the Budget column as the amount for each envelope, and the Actual column to record what you took out.</td></tr>
<tr><td>Pay yourself first</td><td>Savings come out on payday, and you live on the rest.</td><td>Fill in Savings &amp; debt before any expenses.</td></tr>
</table>
<p>There is no single right method. Many people start with 50/30/20 to get a rough picture and move to a zero-based budget once they know their numbers.</p>
</section>
<section class="seo">
<h2>Example: a $4,000 month</h2>
<p>Take-home pay of $4,000, using the 50/30/20 rule as a starting point:</p>
<table>
<tr><th>Section</th><th>Budget</th><th>Share</th></tr>
<tr><td>Fixed expenses (rent $1,400, utilities $180, phone and internet $110, insurance $160, transport $150)</td><td>$2,000</td><td>50%</td></tr>
<tr><td>Variable expenses (groceries $450, eating out $200, fun $200, clothing $100, household and other $250)</td><td>$1,200</td><td>30%</td></tr>
<tr><td>Savings &amp; debt (emergency fund $300, retirement $300, sinking funds $200)</td><td>$800</td><td>20%</td></tr>
<tr><td>Left over</td><td>$0</td><td></td></tr>
</table>
<p>Your own numbers will be different: in an expensive city, housing alone can be more than 40% of income. Use the example to see the shape of a budget, not as a target.</p>
</section>
<section class="seo">
<h2>Tips to stick to your budget</h2>
<ul>
<li><b>Budget before the month starts.</b> Ten minutes at the end of each month to fill in next month's Budget column. Choose the next month in the options and print it.</li>
<li><b>Plan for irregular costs.</b> Car repairs, birthdays, annual subscriptions and holidays are not surprises; they are just not monthly. Divide the yearly cost by 12 and put it in sinking funds.</li>
<li><b>Track weekly, not daily.</b> Updating the Actual column once a week is enough for most people and much easier to keep up.</li>
<li><b>Keep a small buffer.</b> A "Misc" line of $50 to $100 in variable expenses absorbs the small things you forgot, so one coffee does not break the plan.</li>
<li><b>Review the month.</b> Before starting a new sheet, look at which categories went over and why. Adjust the next budget instead of feeling bad about the last one.</li>
</ul>
<p>Planning the whole year? Write your money goals on a <a href="/">2027 goal bingo card</a>, and use the <a href="/weekly-planner/">weekly planner</a> for bill due dates.</p>
</section>
''',
    faq=[("Is this budget template free?", "Yes. You can fill it in, print it and save it as a PDF as often as you like, with no sign-up and no watermark."),
         ("Does it calculate totals automatically?", "Yes. Section totals, the difference between budget and actual, and the income / expenses / savings / left over summary update as you type."),
         ("Can I change the categories?", "Yes. Click any category name and type a new one. Each section also has empty lines for your own categories."),
         ("Can I print a blank budget template?", "Yes. Press \"Clear all\" and print. The category names come back, and the amounts are left empty to fill in by hand."),
         ("Are my numbers saved or sent anywhere?", "They are saved only in this browser on this device. Nothing is sent to a server. Print or save a PDF to keep a copy."),
         ("What is a good monthly budget rule?", "The 50/30/20 rule is a common starting point: about 50% of take-home pay for needs, 30% for wants and 20% for savings and debt. Adjust it to your situation.")],
)

KAKEIBO_JA = dict(
    lang="ja", path="/ja/kakeibo/", alts=BUDGET_ALTS, app_name="家計簿テンプレート",
    title="家計簿テンプレート 無料｜1か月の予算と実績を自動計算（印刷・PDF）",
    desc="無料で使える家計簿テンプレート。収入・固定費・変動費・貯金の予算と実績を入力すると、差額と今月の残りを自動で計算。項目は自由に変更でき、A4・1枚で印刷やPDF保存もできます。登録不要。",
    h1="家計簿テンプレート（無料・自動計算）",
    lead=("1か月の家計を1枚で管理できる家計簿です。月のはじめに「予算」を、使ったら「実績」を入力すると、差額・合計・今月の残りが自動で計算されます。"
          "項目名はクリックして自由に書き換えられます。A4・1枚で印刷、PDFでの保存も可能。データはこのブラウザにだけ保存され、外部には送信されません。"
          '目的別に貯めるなら<a href="/ja/fuutou-chokin/">封筒貯金シート</a>も一緒にどうぞ。'),
    controls=[dict(id="month", label="月", type="select", options=month_opts("ja"))],
    t={"sav": "貯金・投資"},
    cfg={"kind": "budget", "key": "kakeibo_ja", "sheetTitle": "家計簿", "cur": "円", "curAfter": True, "dec": 0, "def": {"month": "MONTH", "cur": "円"},
         "sections": [
             {"t": "収入", "inc": True, "col": 1, "rows": ["給与（手取り）", "副業", "その他"], "extra": 1},
             {"t": "貯金・投資", "sav": True, "col": 1, "rows": ["先取り貯金", "積立投資（NISAなど）", "目的別の貯金"], "extra": 1},
             {"t": "固定費", "col": 2, "rows": ["住居費（家賃・ローン）", "水道光熱費", "通信費（スマホ・ネット）", "保険料", "サブスク", "教育費", "車・交通費"], "extra": 1},
             {"t": "変動費", "col": 2, "rows": ["食費", "日用品", "外食", "交際費", "趣味・娯楽", "衣服・美容", "医療費", "特別費"], "extra": 1}],
         "extra": [{"type": "lines", "t": "今月の目標", "n": 2, "ck": False}, {"type": "lines", "t": "今月のふりかえり", "n": 4, "ck": False}]},
    seo='''<section class="seo" id="how">
<h2>家計簿テンプレートの使い方</h2>
<ol>
<li><b>月のはじめに「収入」の予算を入れる。</b>給与は手取り額で書きます。副業やボーナスなど毎月決まっていない収入は、見込める最低額にしておくと安心です。</li>
<li><b>「貯金・投資」を先に決める。</b>残ったお金を貯金するのではなく、収入が入ったらまず貯める「先取り貯金」の金額を決めます。積立投資や、旅行・車検などの目的別の貯金もここに書きます。</li>
<li><b>「固定費」を書く。</b>家賃・水道光熱費・スマホ代・保険料・サブスクなど、毎月ほぼ同じ金額の支出です。通帳やカードの明細を見ながら、もれがないか確認しましょう。</li>
<li><b>「変動費」の予算を決める。</b>食費・日用品・外食・交際費など、月によって変わる支出です。先月いくら使ったかを目安に、無理のない金額にします。</li>
<li><b>上の「残り」を確認する。</b>収入から支出と貯金を引いた金額です。マイナスなら変動費を見直し、プラスなら貯金を増やすなど、余ったお金の使い道も決めておきます。</li>
<li><b>使ったら「実績」に入力する。</b>レシートをためておき、週に1回まとめて入力すれば十分です。予算をオーバーした項目は差額が赤く表示されます。</li>
</ol>
</section>
<section class="seo">
<h2>項目の分け方のめやす</h2>
<table>
<tr><th>区分</th><th>主な項目</th><th>ポイント</th></tr>
<tr><td>固定費</td><td>家賃・住宅ローン、水道光熱費、通信費、保険料、サブスク、教育費、車関連</td><td>一度見直すと毎月の節約になる。スマホのプランや保険、使っていないサブスクから。</td></tr>
<tr><td>変動費</td><td>食費、日用品、外食、交際費、趣味・娯楽、衣服・美容、医療費</td><td>予算オーバーしやすい部分。週ごとの金額に分けると管理しやすい。</td></tr>
<tr><td>特別費</td><td>帰省・旅行、冠婚葬祭、家電の買い替え、車検、年払いの保険</td><td>毎月ではないが毎年ある出費。年額を12で割って毎月積み立てると慌てない。</td></tr>
<tr><td>貯金・投資</td><td>先取り貯金、積立投資、目的別の貯金</td><td>手取りの1〜2割がひとつのめやす。まずは少額でも毎月続けることが大切。</td></tr>
</table>
<p>項目名はクリックすると書き換えられます。「ペット費」「こども費」「美容院」など、家庭に合わせて増やしてください。各区分の最後の行は空欄になっているので、自由に使えます。</p>
</section>
<section class="seo">
<h2>家計簿を続けるコツ</h2>
<ul>
<li><b>1円単位で合わせようとしない。</b>家計簿の目的は、お金の流れをつかむことです。だいたいの金額で十分です。</li>
<li><b>記録は週1回でいい。</b>毎日つけようとすると続きません。週末にレシートをまとめて入力する習慣にしましょう。</li>
<li><b>項目を増やしすぎない。</b>細かく分けすぎると、どこに書くか迷って面倒になります。最初は表にある項目だけで始めて、必要になったら足していきます。</li>
<li><b>月末にふりかえる。</b>下の「今月のふりかえり」に、予算オーバーした項目とその理由、来月の工夫を一言書いておくと、翌月の予算づくりがぐっと楽になります。</li>
<li><b>家族と共有する。</b>印刷して冷蔵庫に貼る、PDFで送るなど、家族で同じ数字を見ると協力してもらいやすくなります。</li>
</ul>
</section>
<section class="seo">
<h2>「かけいぼ」の4つの質問</h2>
<p>日本の家計簿は、海外でも「Kakeibo」として知られています。月のはじめと終わりに、次の4つを自分に問いかけるのがその考え方です。</p>
<ol>
<li>今月、いくらお金がありますか？（収入）</li>
<li>いくら貯めたいですか？（貯金の目標）</li>
<li>実際にいくら使いましたか？（支出の実績）</li>
<li>どうすればもっとよくなりますか？（ふりかえり）</li>
</ol>
<p>このテンプレートでは、1は「収入」、2は「貯金・投資」と「今月の目標」、3は「実績」、4は「今月のふりかえり」に書くと、この4つの質問がそのまま1枚にまとまります。</p>
<p>1年の目標づくりには<a href="/ja/">目標ビンゴ</a>や<a href="/ja/mandala-chart/">マンダラチャート</a>もどうぞ。</p>
</section>
''',
    faq=[("無料で使えますか？", "はい、無料です。会員登録も不要で、何か月分でも作成・印刷できます。"),
         ("自動で計算されますか？", "はい。予算と実績を入力すると、項目ごとの差額、区分ごとの合計、収入・支出・貯金・残りが自動で計算されます。"),
         ("項目を変えられますか？", "はい。項目名をクリックすると書き換えられます。各区分の最後に空欄の行もあります。"),
         ("入力した金額はどこに保存されますか？", "このブラウザ（この端末）にだけ保存されます。サーバーには送信されないので、金額を人に見られる心配はありません。別の端末で見たいときは印刷するかPDFで保存してください。"),
         ("手書き用に印刷できますか？", "はい。「すべて消す」を押してから印刷すると、項目名だけが入った手書き用の家計簿になります。"),
         ("月ごとに分けて使えますか？", "「月」を切り替えると表の見出しが変わります。月ごとにPDFで保存したり印刷したりして、記録を残してください。")],
)

READING_LOG = dict(
    lang="en", path="/reading-log/", app_name="Reading Log Printable",
    title="Reading Log Printable – Free Book Log & Kids Daily Reading Log",
    desc="Free printable reading log: a book log with dates, star ratings and notes, or a daily reading log for kids with minutes and parent initials. Fill it in online, then print on one page.",
    h1="Free Printable Reading Log",
    lead=("Two reading logs on one page: a <b>book log</b> for tracking every book you finish, with start and finish dates, a star rating and notes, "
          "and a <b>daily reading log</b> for kids, with minutes read and a column for a parent's initials. Fill it in on screen or print it blank. "
          'Your log is saved in this browser. Want a reading challenge? Try the <a href="/reading-bingo-2027/">2027 reading bingo card</a>.'),
    controls=[dict(id="layout", label="Log type", type="select", options=[("book", "Book log (adults & teens)"), ("daily", "Daily reading log (kids)")]),
              dict(id="rows", label="Rows on the page", type="select", options=[("15", "15 rows"), ("20", "20 rows"), ("25", "25 rows")])],
    t={"finished": "Books finished:"},
    cfg={"kind": "table", "key": "readlog_en", "sheetTitle": "Reading Log", "def": {"layout": "book", "rows": "20"},
         "layouts": [
             {"id": "book", "title": "Reading Log", "n": 20, "goal": True, "hf": ["Name", "Reading goal"],
              "cols": [{"h": "Title", "w": "29%"}, {"h": "Author", "w": "17%"}, {"h": "Started", "w": "10%"}, {"h": "Finished", "w": "10%", "done": True},
                       {"h": "Rating", "w": "12%", "type": "stars"}, {"h": "Notes", "w": "18%"}]},
             {"id": "daily", "title": "Daily Reading Log", "n": 20, "hf": ["Name", "Month", "Goal (minutes)"],
              "cols": [{"h": "Date", "w": "13%"}, {"h": "Book title", "w": "43%"}, {"h": "Minutes", "w": "13%", "type": "num"},
                       {"h": "Pages", "w": "11%", "type": "num"}, {"h": "Initials", "w": "16%"}]}]},
    seo='''<section class="seo" id="how">
<h2>Two reading logs in one</h2>
<h3>Book log</h3>
<p>One line per book: title, author, the date you started and finished, a rating from one to five stars (click the stars), and a short note, such as who recommended it or one line you want to remember. The count of finished books at the top updates as you add finish dates. Write your goal for the year at the top, for example "24 books in 2027", and you can see at a glance how far you are.</p>
<h3>Daily reading log for kids</h3>
<p>One line per day: the date, the book, the minutes read and the pages. The minutes and pages are added up at the bottom. The last column is for a parent's or teacher's initials, which many schools ask for. Choose 20 or 25 rows to cover a whole month on one page.</p>
</section>
<section class="seo">
<h2>How teachers and parents use a reading log</h2>
<ul>
<li><b>Homework reading.</b> Many classes ask for 20 minutes of reading a night. Print the daily log at the start of the month, keep it in the book bag, and sign each line.</li>
<li><b>Summer reading.</b> Libraries often run summer reading challenges. Use the daily log to count minutes, or the book log to list every book finished over the summer.</li>
<li><b>Reading goals.</b> Write a monthly goal in "Goal (minutes)", such as 400 minutes, and check the total at the bottom at the end of the month. Small rewards for reaching it work well with younger readers.</li>
<li><b>Book reports.</b> The notes column of the book log is a good place for one sentence about each book, which makes it easier to choose a book for a report later.</li>
</ul>
</section>
<section class="seo">
<h2>Reading log ideas for adults</h2>
<p>A reading log is not only for school. Keeping one helps you notice what you actually enjoy: maybe you rate mysteries higher than the literary prize winners you feel you should read, or you finish more books in winter. Some ideas:</p>
<ul>
<li><b>Track a yearly goal.</b> 12 books is one a month; 24 is two a month; 52 is one a week. Write the goal at the top of the book log.</li>
<li><b>Note where the book came from.</b> Library, gift, bookshop, ebook or audiobook. It is a nice record, and it shows how much the library saves you.</li>
<li><b>Write one line, not a review.</b> "Slow start, great last 100 pages" is enough to remember a book years later.</li>
<li><b>Mix it with a challenge.</b> The <a href="/reading-bingo-2027/">reading bingo card</a> gives you 24 prompts (a classic, a translated book, a book under 200 pages); log the books you read for it here.</li>
</ul>
</section>
<section class="seo">
<h2>Printing tips</h2>
<p>The log prints on one portrait page, US Letter or A4. To print a blank log, choose the log type and the number of rows, press "Clear all" if you have filled anything in, then print. For a whole year of books, print several pages; for a kids' log, print one page per month. Use "Save as PDF" in the print window to keep a digital copy or to send it to a teacher.</p>
<p>Planning reading time into your week? Write it into the <a href="/weekly-planner/">weekly planner</a>, or tick it daily in the <a href="/habit-tracker/">habit tracker</a>.</p>
</section>
''',
    faq=[("Is the reading log free?", "Yes. Fill it in, print it and save it as a PDF as often as you like. No sign-up and no watermark."),
         ("Can I print a blank reading log?", "Yes. Choose the log type and the number of rows, then print without filling anything in."),
         ("Is there a reading log for kids?", "Yes. Choose \"Daily reading log (kids)\": it has the date, book title, minutes, pages and a column for a parent's initials, with totals at the bottom."),
         ("How do I rate a book?", "In the book log, click a star in the Rating column. Click the same star again to clear the rating."),
         ("Is my log saved?", "Yes, in this browser on this device. Nothing is sent to a server. Print it or save a PDF to keep a copy."),
         ("How many books fit on one page?", "15, 20 or 25, depending on the number of rows you choose. Print more pages as your list grows.")],
)

FURIKAERI_JA = dict(
    lang="ja", path="/ja/furikaeri-sheet/", app_name="振り返りシート",
    title="振り返りシート テンプレート（無料・印刷）｜KPT・YWT・週・月・1年",
    desc="振り返りシートのテンプレートを無料で作成・印刷。KPT、YWT、1週間・1か月・1年のふりかえりの5種類から選んで、そのまま書き込めます。A4・1枚で印刷、PDF保存も。登録不要。",
    h1="振り返りシート テンプレート（無料）",
    lead=("仕事・勉強・研修・1年のまとめに使える振り返りシートです。KPT、YWT、1週間、1か月、1年の5種類から選び、行をクリックしてそのまま書き込めます。"
          "書いた内容はシートごとに保存されるので、種類を切り替えても消えません。A4・1枚で印刷、PDFでの保存もできます。"
          '1年の目標づくりには<a href="/ja/mandala-chart/">マンダラチャート</a>や<a href="/ja/">目標ビンゴ</a>もどうぞ。'),
    controls=[dict(id="layout", label="シートの種類", type="select", options=[("kpt", "KPT（Keep・Problem・Try）"), ("ywt", "YWT（やったこと・わかったこと・次にやること）"),
                                                                    ("week", "1週間のふりかえり"), ("month", "1か月のふりかえり"), ("year", "1年のふりかえり")]),
              dict(id="date", label="日付", type="date")],
    cfg={"kind": "boxes", "key": "furikaeri_ja", "sheetTitle": "振り返りシート", "def": {"layout": "kpt", "date": "TODAY"},
         "layouts": [
             {"id": "kpt", "title": "KPT ふりかえりシート", "hf": ["テーマ", "名前"], "cols": 2, "rows": "1.5fr 1fr 0.8fr",
              "boxes": [{"t": "Keep（よかったこと・続けたいこと）", "n": 7, "sub": "うまくいったこと、これからも続けたいこと"},
                        {"t": "Problem（問題・改善したいこと）", "n": 7, "sub": "うまくいかなかったこと、困ったこと"},
                        {"t": "Try（次に試すこと）", "n": 5, "ck": True, "span": 2, "sub": "KeepとProblemをもとに、次にやることを具体的に"},
                        {"t": "気づき・メモ", "n": 4, "span": 2}]},
             {"id": "ywt", "title": "YWT ふりかえりシート", "hf": ["テーマ", "名前"], "cols": 1,
              "boxes": [{"t": "Y：やったこと", "n": 6, "sub": "期間中に取り組んだこと、起きたことを事実で"},
                        {"t": "W：わかったこと", "n": 6, "sub": "やってみて気づいたこと、学んだこと"},
                        {"t": "T：次にやること", "n": 5, "ck": True, "sub": "わかったことをもとに、次の行動を具体的に"}]},
             {"id": "week", "title": "1週間のふりかえり", "hf": ["期間", "今週の点数（10点満点）"], "cols": 2,
              "boxes": [{"t": "今週よかったこと", "n": 6}, {"t": "うまくいかなかったこと", "n": 6},
                        {"t": "学んだこと・気づき", "n": 6}, {"t": "来週やること", "n": 6, "ck": True},
                        {"t": "来週の目標（ひとこと）", "n": 2, "span": 2}]},
             {"id": "month", "title": "1か月のふりかえり", "hf": ["月", "今月の点数（10点満点）"], "cols": 2,
              "boxes": [{"t": "今月の目標と結果", "n": 4, "span": 2}, {"t": "できたこと", "n": 6}, {"t": "できなかったこと・その理由", "n": 6},
                        {"t": "お金・健康・人間関係で気づいたこと", "n": 4, "span": 2}, {"t": "来月の目標", "n": 4, "ck": True, "span": 2}]},
             {"id": "year", "title": "1年のふりかえり", "hf": ["年", "今年を漢字一文字で"], "cols": 2,
              "boxes": [{"t": "今年できたこと・達成したこと", "n": 6}, {"t": "印象に残った出来事", "n": 6},
                        {"t": "学んだこと・成長したこと", "n": 5}, {"t": "やめたいこと・手放したいこと", "n": 5},
                        {"t": "感謝を伝えたい人", "n": 3}, {"t": "来年やってみたいこと", "n": 3},
                        {"t": "来年の目標", "n": 4, "ck": True, "span": 2}]}]},
    seo='''<section class="seo" id="how">
<h2>5種類の振り返りシートの使い分け</h2>
<table>
<tr><th>種類</th><th>向いている場面</th><th>書く内容</th></tr>
<tr><td>KPT</td><td>プロジェクト、チームの定例、イベントの後</td><td>Keep（続けたいこと）、Problem（問題）、Try（次に試すこと）</td></tr>
<tr><td>YWT</td><td>研修・実習・社内勉強会、日報、学校の行事</td><td>やったこと、わかったこと、次にやること</td></tr>
<tr><td>1週間</td><td>個人の週次レビュー、勉強や習慣の見直し</td><td>よかったこと、うまくいかなかったこと、学び、来週やること</td></tr>
<tr><td>1か月</td><td>月末の目標チェック、家計や健康の見直し</td><td>目標と結果、できたこと・できなかったこと、来月の目標</td></tr>
<tr><td>1年</td><td>年末の大掃除のあと、年始の目標づくりの前</td><td>今年の成果、印象に残った出来事、学び、来年の目標</td></tr>
</table>
<p>シートの種類を切り替えても、それぞれに書いた内容は残ります。KPTで書いたあとにYWTを試す、といった使い方もできます。</p>
</section>
<section class="seo">
<h2>KPTの書き方</h2>
<p>KPTは、ふりかえりの代表的な方法です。チームでも個人でも使えます。</p>
<ol>
<li><b>Keep</b>：うまくいったこと、これからも続けたいことを書きます。「毎朝15分の打ち合わせで認識がそろった」など、具体的に。</li>
<li><b>Problem</b>：うまくいかなかったこと、困ったことを書きます。人を責めるのではなく、起きたことと原因を書くのがポイントです。</li>
<li><b>Try</b>：KeepとProblemをもとに、次に試すことを決めます。「締め切りの3日前に一度見せ合う」のように、だれが見ても行動がわかる書き方にします。</li>
</ol>
<p>Tryには□がついているので、次のふりかえりのときに、実際にやれたかどうかをチェックできます。</p>
</section>
<section class="seo">
<h2>YWTの書き方</h2>
<p>YWTは、日本で生まれたふりかえりの方法で、「Y：やったこと」「W：わかったこと」「T：次にやること」の頭文字です。研修や実習のあと、日報のかわりにも使われます。</p>
<ul>
<li><b>やったこと</b>は、感想ではなく事実を書きます。「顧客訪問に3件同行した」「過去問を2年分解いた」など。</li>
<li><b>わかったこと</b>には、やってみて初めて気づいたことを書きます。うまくいった理由、つまずいた原因、意外だったこと。</li>
<li><b>次にやること</b>は、わかったことを生かす行動です。小さくてもいいので、すぐに始められることを書きましょう。</li>
</ul>
</section>
<section class="seo">
<h2>1年のふりかえりのすすめ</h2>
<p>年末に1年をふりかえると、できなかったことばかりが目につきがちです。まずは「今年できたこと・達成したこと」から書き始めると、思っていたより多くのことをしてきたと気づけます。</p>
<p>「やめたいこと・手放したいこと」は、来年の目標と同じくらい大切です。やることを増やす前に、時間やお金を使いすぎていたことを1つやめると、新しい目標に取り組む余裕が生まれます。</p>
<p>最後の「来年の目標」は、そのまま<a href="/ja/">目標ビンゴ</a>のマスや、<a href="/ja/kotoshi-no-houfu/">今年の抱負</a>の言葉づくりに使えます。来年の自分へ向けた1枚として、印刷して手帳にはさんでおくのもおすすめです。</p>
</section>
''',
    faq=[("無料で使えますか？", "はい、無料です。会員登録も不要で、何枚でも作成・印刷できます。"),
         ("書いた内容は保存されますか？", "はい、このブラウザ（この端末）にだけ保存されます。シートの種類ごとに保存されるので、切り替えても消えません。"),
         ("手書き用に印刷できますか？", "はい。何も書かずに印刷すれば、手書き用の振り返りシートになります。研修や会議で配る場合は、人数分印刷してください。"),
         ("KPTとYWTはどう違いますか？", "KPTは「続けたいこと・問題・次に試すこと」で、チームの改善に向いています。YWTは「やったこと・わかったこと・次にやること」で、研修や実習など個人の学びの整理に向いています。"),
         ("PDFで保存するには？", "「印刷する・PDFで保存」を押し、印刷画面でプリンターを「PDFに保存」に変更してください。"),
         ("会社や学校で使ってもいいですか？", "はい、研修・授業・会議などで自由にお使いください。")],
)

PAGES = [BUDGET_EN, KAKEIBO_JA, READING_LOG, FURIKAERI_JA]
