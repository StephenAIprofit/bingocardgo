"""Build ja/index.html (Japanese goal bingo) from the English index.html."""
import re, sys, os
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
ja = src.replace('hreflang="en" class="on">EN', 'hreflang="en">EN').replace('href="/ja/" hreflang="ja">日本語', 'href="/ja/" hreflang="ja" class="on">日本語')

IDEAS_JA = '''const IDEAS={
health:["5kmを走る","1か月、毎日水を多めに飲む","1週間、毎日1万歩あるく","ヨガを始める","週5日は自炊する","1か月、23時までに寝る","新しいスポーツに挑戦","30日間の筋トレチャレンジ","健康診断を受ける","海で泳ぐ","新しい山に登る","新しい料理を5つ覚える","1か月ジュースを控える","2週間、毎朝ストレッチ","ダンス教室に行く"],
money:["生活防衛資金を貯める","借金をひとつ完済する","10万円貯金する","つみたて投資を始める","1か月、家計簿をつける","昇給を相談する","履歴書を更新する","副業を始める","仕事の新しいスキルを学ぶ","お金の本を1冊読む","使っていないサブスクを解約","お金を使わない週末","オンライン講座を受ける","5人と新しくつながる","資格を取る"],
fun:["行ったことのない国へ行く","週末に小旅行する","ライブに行く","毎月、新しいお店を開拓","キャンプをする","日の出を見る","美術館に行く","新しいカードゲームを覚える","ピクニックをする","脱出ゲームに行く","国立公園を訪れる","1か月、毎日写真を1枚撮る","お笑いライブに行く","誰かにサプライズをする","温泉旅行に行く"],
growth:["本を12冊読む","新しい言語の単語を100個覚える","日記を始める","楽器の基礎を習う","短い物語を書く","陶芸体験をする","絵を描き始める","1000ピースのパズルを完成","新しいポッドキャストを10本聴く","デジタルデトックスの日","30日間、瞑想する","プログラミングの基礎を学ぶ","ボランティアに参加する","人前で話す","怖いことにひとつ挑戦"],
home:["毎週、家族に電話する","ひと部屋を断捨離する","植物を育てる","毎月デートの日をつくる","友達を招いてホームパーティー","感謝の手紙を5通書く","昔の友人に連絡する","フォトアルバムを作る","クローゼットを整理する","家の修理をひとつ覚える","家族でゲームの夜","パンを手作りする","部屋の模様替えをする","誕生日カードを送る","新しい友達をつくる"]
};'''
ja = re.sub(r'const IDEAS=\{.*?\n\};', lambda m: IDEAS_JA, ja, count=1, flags=re.S)

JSONLD_JA = '''<script type="application/ld+json">
{"@context":"https://schema.org","@graph":[
{"@type":"WebApplication","name":"目標ビンゴ メーカー 2027","inLanguage":"ja","applicationCategory":"LifestyleApplication","operatingSystem":"Any","offers":{"@type":"Offer","price":"0","priceCurrency":"JPY"},"description":"2027年の目標ビンゴを無料で作成・印刷・画像保存できるツール。"},
{"@type":"FAQPage","mainEntity":[
{"@type":"Question","name":"目標ビンゴとは何ですか？","acceptedAnswer":{"@type":"Answer","text":"1年の目標をビンゴカードのマスに書き込み、達成したマスに丸をつけていく目標の立て方です。縦・横・斜めのいずれか1列がそろえば「ビンゴ」です。"}},
{"@type":"Question","name":"目標はいくつ書けばいいですか？","acceptedAnswer":{"@type":"Answer","text":"5×5のカードなら24個（中央はFREE）です。多すぎる場合は4×4（16個）や3×3（9個）を選べます。"}},
{"@type":"Question","name":"無料で使えますか？","acceptedAnswer":{"@type":"Answer","text":"はい、登録不要・無料です。印刷するか、PNG画像として保存してスマホの待ち受けや手帳に使えます。"}},
{"@type":"Question","name":"作ったカードは保存されますか？","acceptedAnswer":{"@type":"Answer","text":"このブラウザにのみ保存されます。別の端末で開くときは共有リンクを使ってください。"}}
]}]}
</script>'''
ja = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: JSONLD_JA, ja, count=1, flags=re.S)

R = [
 ('<html lang="en">', '<html lang="ja">'),
 ('<title>2027 Bingo Card – Free Printable Template &amp; Generator</title>', '<title>目標ビンゴ 2027｜無料で作れるビンゴカード（印刷・画像保存OK）</title>'),
 ('content="Free 2027 bingo card generator. Add your New Year goals or pick from ready ideas, choose a color, then print it or save it as a PNG. No sign-up."',
  'content="2027年の目標ビンゴを1分で作成。目標を書き込むか例から選んで、色を決めて、印刷またはPNG画像で保存できます。登録不要・無料。"'),
 ('<link rel="canonical" href="https://www.bingocardgo.com/">', '<link rel="canonical" href="https://www.bingocardgo.com/ja/">'),
 ('content="2027 Bingo Card – Free Printable Template"', 'content="目標ビンゴ 2027｜無料ビンゴカードメーカー"'),
 ('content="Turn your 2027 goals into a bingo card. Edit, print or download free."', 'content="2027年の目標をビンゴカードに。無料で作成・印刷・画像保存。"'),
 ('<meta property="og:type" content="website">', '<meta property="og:type" content="website">\n<meta property="og:locale" content="ja_JP">'),
 ('family=Fredoka:wght@500;600;700&family=Nunito', 'family=Fredoka:wght@500;600;700&family=M+PLUS+Rounded+1c:wght@500;700;800&family=Nunito'),
 ('<a class="logo" href="/"', '<a class="logo" href="/ja/"'),
 ('<h1>2027 Bingo Card Generator &amp; Free Printable Template</h1>', '<h1>2027年の目標ビンゴを作ろう（無料）</h1>'),
 ('<p class="lead">Jot down a few things you\'d love to do in 2027 (or borrow our ideas) and get a free 2027 bingo template to print (US Letter or A4) or save as an image. Then cross off a square each time you do one. No sign-up.</p>',
  '<p class="lead">2027年にやりたいことを、ビンゴカードにしてみませんか。自分で目標を書いても、例から選んでもOK。色を選んだら、印刷するか画像で保存しましょう。できたマスに丸をつけていくたびに、1列そろうのが楽しみになります。登録不要・無料。</p>'),
 ('<nav class="rel" aria-label="More free tools"><span>Also free:</span><a href="/vision-board-maker/">2027 vision board</a><a href="/weekly-planner/">Weekly planner</a><a href="/monthly-budget-template/">Monthly budget</a><a href="/savings-challenge/">52 week savings challenge</a><a href="/wheel-of-life/">Wheel of life</a><a href="/habit-tracker/">Habit tracker</a><a href="/planners/">All printable planners</a></nav>', '<nav class="rel" aria-label="ほかの無料ツール"><span>あわせて使える：</span><a href="/ja/mandala-chart/">マンダラチャート</a><a href="/ja/vision-board/">ビジョンボード</a><a href="/ja/fuutou-chokin/">封筒貯金シート</a><a href="/ja/kotoshi-no-houfu/">今年の抱負の例文</a><a href="/ja/yaritaikoto-list/">やりたいことリスト100</a><a href="/ja/1nichi-schedule/">1日のスケジュール表</a><a href="/ja/kakeibo/">家計簿</a><a href="/ja/planner/">計画表の一覧</a></nav>'),
 ('<h2>1. Your card</h2>', '<h2>1. カードを作る</h2>'),
 ('<label for="title">Title</label>', '<label for="title">タイトル</label>'),
 ('value="My 2027 Bingo"', 'value="わたしの2027年ビンゴ"'),
 ('<label for="size">Card size</label>', '<label for="size">カードのサイズ</label>'),
 ('5 × 5 (24 goals + free space)', '5 × 5（目標24個＋FREE）'),
 ('4 × 4 (16 goals)', '4 × 4（目標16個）'),
 ('3 × 3 (9 goals)', '3 × 3（目標9個）'),
 ('<label for="goals">Your goals (one per line)</label>', '<label for="goals">あなたの目標（1行に1つ）</label>'),
 ('placeholder="Read 12 books&#10;Run a 5K&#10;Visit a new country"', 'placeholder="本を12冊読む&#10;5kmを走る&#10;行ったことのない国へ行く"'),
 ('Empty squares are filled from the idea list below.', '空いたマスは下の「目標の例」から自動で埋まります。'),
 ('<label for="cat">Fill empty squares with ideas from</label>', '<label for="cat">空いたマスに入れる目標のジャンル</label>'),
 ('>A mix of everything<', '>いろいろ<'),
 ('>Health &amp; fitness<', '>健康・運動<'),
 ('>Money &amp; career<', '>お金・仕事<'),
 ('>Fun &amp; travel<', '>遊び・旅行<'),
 ('>Learning &amp; growth<', '>学び・成長<'),
 ('>Home &amp; relationships<', '>暮らし・人間関係<'),
 ('id="make">Make my card<', 'id="make">カードを作る<'),
 ('id="shuffle">Shuffle<', 'id="shuffle">シャッフル<'),
 ('id="blank">Blank template<', 'id="blank">白紙テンプレート<'),
 ('<h2 style="margin-top:20px">2. Style</h2>', '<h2 style="margin-top:20px">2. デザイン</h2>'),
 ('Show B I N G O letters (5×5 only)', 'B I N G O の文字を表示（5×5のみ）'),
 ('<h2 style="margin-top:20px">3. Save</h2>', '<h2 style="margin-top:20px">3. 保存する</h2>'),
 ('id="png">Download PNG<', 'id="png">画像（PNG）を保存<'),
 ('id="print">Print<', 'id="print">印刷<'),
 ('id="share">Copy share link<', 'id="share">共有リンクをコピー<'),
 ('aria-label="Card mode"', 'aria-label="カードのモード"'),
 ('>✏️ Edit goals<', '>✏️ 書く<'),
 ('>✓ Mark done<', '>✓ 達成<'),
 ('<div class="ttl" id="cardTitle">My 2027 Bingo</div>', '<div class="ttl" id="cardTitle">わたしの2027年ビンゴ</div>'),
 ('<div class="sub">Cross off a goal when it\'s done. Get 5 in a row!</div>', '<div class="sub">達成したマスに丸をつけよう。1列そろえばビンゴ！</div>'),
 ('<h2>How to make a 2027 bingo card</h2>', '<h2>目標ビンゴの作り方</h2>'),
 ('<p>A goal bingo card replaces a long resolution list with a grid. Each square is one goal. When you finish a goal, you circle it. A full row, column or diagonal is a "bingo".</p>',
  '<p>目標ビンゴは、長い抱負リストの代わりにビンゴカードを使う目標の立て方です。1マスに1つの目標を書き、達成したら丸をつけます。縦・横・斜めのどれか1列がそろえば「ビンゴ」です。</p>'),
 ('<h3>1. Write 24 goals</h3>', '<h3>1. 目標を24個書く</h3>'),
 ('<p>Mix big goals (run a half marathon) with small ones (try a new recipe). Small wins keep you going in February, when most resolutions stop.</p>',
  '<p>大きな目標（ハーフマラソンを走る）と小さな目標（新しい料理を作る）を混ぜるのがコツです。小さな達成が続くと、三日坊主になりがちな2月以降も続けやすくなります。</p>'),
 ('<h3>2. Make them specific</h3>', '<h3>2. 具体的に書く</h3>'),
 ('<p>"Read more" is hard to tick off. "Read 12 books" is not. Each square should be something you can clearly say is done.</p>',
  '<p>「本をたくさん読む」では達成したか判断しにくいですが、「本を12冊読む」なら明確です。どのマスも「できた」とはっきり言える内容にしましょう。</p>'),
 ('<h3>3. Print it and put it where you\'ll see it</h3>', '<h3>3. 印刷して目につく場所に貼る</h3>'),
 ('<p>Print the card or download the PNG as a phone wallpaper. Come back to it at the start of each month and mark what you finished.</p>',
  '<p>印刷して冷蔵庫や机に貼るか、PNG画像をスマホの待ち受けにしましょう。毎月の初めに見返して、達成したマスに丸をつけます。</p>'),
 ('<h3>4. Make one with friends</h3>', '<h3>4. 友達や家族と一緒に作る</h3>'),
 ('<p>Send your share link to friends or family. Everyone makes a card, and you compare bingos at the end of 2027.</p>',
  '<p>共有リンクを友達や家族に送って、みんなでカードを作るのもおすすめです。2027年の終わりに、何ビンゴできたか見せ合いましょう。</p>'),
 ('<h3>Where can I get a free 2027 bingo template?</h3>', '<h3>白紙のビンゴカードはありますか？</h3>'),
 ('<p>On this page. The card above is a free 2027 bingo template in 5×5, 4×4 or 3×3. Fill it with your own goals or our ideas, or click "Blank template" to print it empty and write your goals by hand. Print it on US Letter or A4, or download it as a PNG. No sign-up.</p>', '<p>あります。「白紙テンプレート」を押して色を選び、印刷して手書きで目標を書き込めます。</p>'),
 ('<h3>What is a 2027 bingo card?</h3>', '<h3>目標ビンゴとは何ですか？</h3>'),
 ('<p>A grid of goals for the year. Each square holds one goal; you cross it off when it\'s done and try to get a full row, column or diagonal.</p>',
  '<p>1年の目標をビンゴカードのマスに書き込み、達成したマスに丸をつけていく方法です。縦・横・斜めのいずれか1列がそろえばビンゴです。</p>'),
 ('<h3>How many goals go on a bingo card?</h3>', '<h3>目標はいくつ書けばいいですか？</h3>'),
 ('<p>A classic 5×5 card holds 24 goals plus a free space in the middle. If 24 feels like too many, use a 4×4 (16 goals) or 3×3 (9 goals) card.</p>',
  '<p>5×5のカードなら24個（中央はFREE）です。多すぎる場合は4×4（16個）や3×3（9個）を選べます。</p>'),
 ('<h3>Is this generator free?</h3>', '<h3>無料で使えますか？</h3>'),
 ('<p>Yes. There is no sign-up. You can print the card or download it as a PNG.</p>', '<p>はい、登録不要・無料です。印刷するか、PNG画像として保存できます。</p>'),
 ('<h3>How do I mark a goal as done?</h3>', '<h3>達成したマスに丸をつけるには？</h3>'),
 ('<p>Switch to "✓ Mark done" above the card, then tap any square to circle it. The counter shows how many goals you finished and how many bingos you have.</p>',
  '<p>カードの上の「✓ 達成」に切り替えて、マスをタップすると丸がつきます。達成した数とビンゴの数がカウンターに表示されます。</p>'),
 ('<h3>Is my card saved?</h3>', '<h3>作ったカードは保存されますか？</h3>'),
 ('<p>It is saved in this browser only. Use "Copy share link" to open the same card on another device.</p>', '<p>このブラウザにのみ保存されます。別の端末で開くときは「共有リンクをコピー」を使ってください。</p>'),
 ('const GUMROAD_URL = "https://www.creem.io/payment/prod_1aF1XRSPQUw3oqLAdx09gO";', 'const GUMROAD_URL = ""; // 日本語版のPDFはまだないので非表示'),
 ('title:"My 2027 Bingo"', 'title:"わたしの2027年ビンゴ"'),
 ('const FREE_MSG="The middle square is your free space. It already counts as done.";', 'const FREE_MSG="真ん中はフリーマスです。最初から達成済みとして数えます。";'),
 ('"Tap a square to type your goal. Done one? Switch to ✓ Mark done."', '"マスをタップして目標を書きます。達成したら「✓ 達成」に切り替えましょう。"'),
 ('"Tap a square to circle it. Tap again to undo."', '"マスをタップすると丸がつきます。もう一度タップで取り消し。"'),
 ('`${done} / ${total} done`', '`${done} / ${total} 達成`'),
 ('${b} bingo${b>1?"s":""}', '${b} ビンゴ'),
 ('"🏆 BLACKOUT!"', '"🏆 全マス達成！"'),
 ('"🎉 BINGO!"', '"🎉 ビンゴ！"'),
 ('<div class="toast" id="toast">🎉 BINGO!</div>', '<div class="toast" id="toast">🎉 ビンゴ！</div>'),
 ('localStorage.setItem("bingo2027"', 'localStorage.setItem("bingo2027ja"'),
 ('localStorage.getItem("bingo2027")', 'localStorage.getItem("bingo2027ja")'),
 ('x.fillText("Cross off a goal when it\'s done. Get 5 in a row!",W/2,140)', 'x.fillText("達成したマスに丸をつけよう。1列そろえばビンゴ！",W/2,140)'),
 ('a.download="2027-bingo-card.png"', 'a.download="mokuhyo-bingo-2027.png"'),
 ('msg("Blank card ready. Print it and write your goals by hand.")', 'msg("白紙のカードができました。印刷して手書きで目標を書き込めます。")'),
 ('msg("Link copied.")', 'msg("リンクをコピーしました。")'),
 ('prompt("Copy this link:",u)', 'prompt("このリンクをコピーしてください：",u)'),
 ('state.title=e.target.value||"My 2027 Bingo"', 'state.title=e.target.value||"わたしの2027年ビンゴ"'),
]
for a, b in R:
    n = ja.count(a)
    assert n == 1, (n, a[:80])
    ja = ja.replace(a, b)
ja = re.sub(r'\n  <div id="buy".*?</a>\n  </div>', "", ja, count=1, flags=re.S)
assert 'id="buy"' not in ja
# Japanese-capable fonts
ja = ja.replace('"Fredoka",sans-serif', '"Fredoka","M PLUS Rounded 1c",sans-serif')
ja = ja.replace('font-family:"Nunito",system-ui', 'font-family:"Nunito","M PLUS Rounded 1c",system-ui')
ja = ja.replace('Nunito,Arial', "Nunito,'M PLUS Rounded 1c',Arial").replace('Fredoka,Arial', "Fredoka,'M PLUS Rounded 1c',Arial")
ja = ja.replace('+(free?"Fredoka,":"Nunito,")+"Arial"', '+(free?"Fredoka,":"Nunito,")+"\'M PLUS Rounded 1c\',Arial"')
ja = ja.replace('600 64px Fredoka,Nunito,Arial', "700 60px Fredoka,'M PLUS Rounded 1c',Arial")
left = [w for w in ["Make my card", "Your goals", "Download PNG", "Copy share link", "Mark done", "Edit goals", "How to make", "Want more?"] if w in ja]
assert not left, left
os.makedirs(f"{root}/ja", exist_ok=True)
open(f"{root}/ja/index.html", "w", encoding="utf-8").write(ja)
print("ja ok")
