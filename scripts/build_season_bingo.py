"""Build the seasonal party/class bingo pages from the Valentine's page:

    /st-patricks-day-bingo/   /easter-bingo/

The card generator (Classroom set with caller list, Party set without caller,
up to 30 different cards, 2 per page, PNG) is the one on /valentines-bingo/;
this script swaps the words, the colors and the text.

    python3 scripts/build_season_bingo.py .   (then bingo_play.py and site_chrome.py)
"""
import html, json, os, re, sys

E = html.escape
SITE = "https://www.bingocardgo.com"


def faq_ld(qs):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": html.unescape(q), "acceptedAnswer": {"@type": "Answer", "text": html.unescape(re.sub(r"<[^>]+>", "", a))}} for q, a in qs]}


PAGES = [
dict(
    slug="st-patricks-day-bingo", key="stpatricks-bingo", glyph="☘", c1="#17703e", c2="#e6f4ea", c3="#2e9a58", theme="#17703e",
    deftitle="St. Patrick's Day Bingo",
    title="St. Patrick's Day Bingo Cards – Free Printable Generator (Class & Party)",
    desc="Free printable St. Patrick's Day bingo cards for the classroom or a party. Make up to 30 different cards, print 2 per page, plus a caller list. No sign-up.",
    ogt="St. Patrick's Day Bingo – Free Printable Cards",
    ogd="Make up to 30 different St. Patrick's Day bingo cards for your class or party and print them free.",
    h1="St. Patrick's Day Bingo Cards (Free &amp; Printable)",
    lead=("Print a set of St. Patrick's Day bingo cards in a couple of minutes, for a classroom or a party on March 17. "
          "Choose shamrock-and-leprechaun words for kids or a party set for grown-ups, say how many players you have (up to 30), and each one gets a unique card. "
          "Two cards fit on a page, and the kids' set comes with a caller sheet. Free, nothing to sign up for."),
    opt_class="Classroom words (kids)", opt_party="Party (friends &amp; grown-ups)", ph="Green cupcakes&#10;Someone wears a shamrock pin",
    hint_class="The caller reads the words out. Print the caller list too.", hint_party="Guests cross off a square when it happens. No caller needed.",
    sub_class="Mark the word when it's called. First full line wins!", sub_party="Cross it off when it happens. First full line wins!",
    cls=["Shamrock", "Leprechaun", "Rainbow", "Pot of gold", "Gold coin", "Green", "Four-leaf clover", "Irish flag", "Harp", "Top hat",
         "Lucky", "Ireland", "March 17", "Parade", "Bagpipes", "Fiddle", "Irish dance", "Celtic knot", "Castle", "Dublin", "Clover",
         "Horseshoe", "Treasure", "Boots", "Red beard", "Buckle", "Bow tie", "Trap", "Cabbage", "Potato", "Soda bread", "Green hat",
         "Sheep", "Green hills", "Rain", "Saint Patrick", "Emerald", "Mischief", "Make a wish", "Luck", "Pinch", "Parade float",
         "Balloon", "Cupcake", "Gold", "Wishing well", "Rainbow's end", "Green socks", "Coins", "Magic"],
    party=["Someone wears green", "Someone forgot to wear green", "Someone gets pinched", "A shamrock painted on a face", "Irish music plays",
           "Someone tries an Irish accent", "Someone dances a jig", "A green drink is served", "Someone wears a leprechaun hat", "Someone says \"Sláinte!\"",
           "Corned beef is served", "Someone talks about a trip to Ireland", "Someone has Irish roots", "Someone wears beads", "A toast is made",
           "Rainbow decorations", "Someone says \"luck of the Irish\"", "Someone sings along", "Someone wears shamrock glasses", "Someone tells a joke",
           "Soda bread is served", "Someone wears a green tie", "Someone wears green socks", "Someone talks about a parade", "Someone shows parade photos",
           "Someone spills a drink", "Someone arrives late", "Someone eats a green cupcake", "Bagpipe music plays", "Someone mentions Saint Patrick",
           "Someone shares a fact about Ireland", "Someone wears a shamrock pin", "Green balloons", "A potato dish is served", "Someone mentions a pot of gold",
           "Someone says \"Kiss me, I'm Irish\"", "Someone hums Danny Boy", "Someone plans next year's party", "Gold chocolate coins on the table",
           "Someone takes a group photo", "Someone wears green nail polish", "Someone orders an Irish stout", "Someone finds a four-leaf clover",
           "Someone wears a green scarf", "Someone mentions a rainbow"],
    faq=[("How do you play St. Patrick's Day bingo?", "Every player gets a unique card. With the classroom words, someone reads out words from the caller sheet and players cover them; with the party set, players mark things as they happen. A complete line wins."),
         ("Which age is the classroom set for?", "It suits roughly ages 4 to 10: the words are short and familiar, such as shamrock, rainbow, harp and pot of gold. Pick the 4 × 4 size for kindergarten and first grade."),
         ("How many different cards does it make?", "As many as you have players, up to 30 per batch. Make another batch whenever you want fresh cards."),
         ("Which paper size should I use?", "US Letter or A4 both print two cards per sheet. Leave the scale at 100% in the print dialog so the cards stay square."),
         ("What can players use as markers?", "Gold chocolate coins, green cereal pieces, dried beans painted gold, or a green crayon. Coins are popular because the winner gets to keep them."),
         ("How long does a round last?", "Plan on around a quarter of an hour for 5 × 5 cards with 25 children; the smaller 4 × 4 cards finish in under ten minutes."),
         ("Does it cost anything?", "No. There is no account to create, and you can print as many sets as you like.")],
    seo='''<section class="seo" id="how">
<h2>How the game works on March 17</h2>
<p>Hand out one card to each player. Because the generator shuffles the words for every card, nobody holds the same grid, and the game doesn't end with half the room calling out at once. On the 5 × 5 card, a shamrock fills the free middle square.</p>
<h3>Classroom words</h3>
<p>Print the caller sheet as well and snip the words apart. A small black cauldron from a craft store makes a perfect "pot of gold" to draw them from. Pull out a word, say it clearly, and children cover it if they have it. Younger pupils find it easier if you show the slip, so they can compare the spelling, or sketch the word on the whiteboard.</p>
<h3>Party set</h3>
<p>This version runs itself. Everyone holds on to a card through the evening and marks a square the moment it comes true: a guest turns up without any green, someone raises a glass, a fiddle tune comes on, an accent gets attempted. Use it at a house party, in the pub, over dinner with family or during a coffee break at the office.</p>
<p>A straight line across, down or corner to corner wins the round. Want the fun to last? Ask for two lines, all four corners, or every square.</p>
<h3>Prize ideas</h3>
<p>For children: gold chocolate coins, shamrock stickers, a green pencil, a rainbow bookmark, a small bag of green candy, or the first pick of the treasure box. Adults are happy with a mug, Irish shortbread, a little potted shamrock plant for luck, or the right to pick the music.</p>
<p>If you'd rather write every word yourself, start from the <a href="/blank-bingo-card-template/">empty bingo template</a>. Spring comes next: the same tool also makes <a href="/easter-bingo/">Easter bingo cards</a>.</p>
</section>
<section class="seo">
<h2>Ideas for school, home and the parade</h2>
<h3>A class game on March 17</h3>
<p>Pick the classroom words and generate a card per pupil, plus a couple of extras for a visitor or a card that goes missing. Expect a full 5 × 5 round to last roughly a quarter of an hour with a class of 25, which slots in neatly after a craft session or before lunch. If March 17 falls on a weekend, play on the Friday before. For preschool and kindergarten, use 4 × 4 cards: there are only 16 squares, and a game ends in under 10 minutes.</p>
<p>Example words: <i>shamrock, leprechaun, rainbow, pot of gold, harp, parade, lucky, green, top hat, four-leaf clover.</i> Use the game to talk about the words: where Ireland is on a map, why the shamrock has three leaves, or what a harp sounds like.</p>
<h3>A party at home or at the pub</h3>
<p>Give a card to each guest when they arrive, with a pen. The Party squares are things that happen at almost every St. Patrick's gathering, so cards fill up without anyone having to organize anything. Put the gold chocolate coins on the table as the prize. If your group has its own jokes, add them in the "Your own squares" box, one per line, and they will be mixed into every card.</p>
<h3>Watching the parade</h3>
<p>Write your own squares for the parade you watch, in person or on TV: <i>bagpipe band, someone on stilts, a green dog, a giant leprechaun balloon, a fire truck, Irish dancers, a float with a castle.</i> Tick "Only use my squares" and make one card per person. Children love it on a long parade day because there is always something to look for.</p>
</section>
<section class="seo">
<h2>Planning tips</h2>
<p>Get the printing done a couple of days early, around March 15, so the school printer queue doesn't catch you out. Thicker green or white card survives the trip home in a backpack. Cut the caller words the day before and put each drawn word aside as you go: checking a winning card then takes seconds. Small prizes for every bingo work better with children than one big prize: more players win something, and the game can go on for several rounds.</p>
<p>If you play several rounds, press "Make cards" again between rounds for a fresh set, or keep the same cards and play for a different pattern each time: a line, then the corners, then the full card.</p>
<p>Some children call the day "Saint Patty's Day" or "Paddy's Day". The day itself remembers Saint Patrick, the patron saint of Ireland, on March 17, and is celebrated with parades and green clothes in many countries. If you want to add a short history question to the game, a simple one is "Why do people wear green?" (to be "invisible" to leprechauns, who pinch anyone they can see).</p>
</section>
''' ),
dict(
    slug="easter-bingo", key="easter-bingo", glyph="✿", c1="#6a46a6", c2="#f2ecfa", c3="#9a72d4", theme="#6a46a6",
    deftitle="Easter Bingo",
    title="Easter Bingo Cards – Free Printable Generator (Kids, Class & Family)",
    desc="Free printable Easter bingo cards for kids, the classroom or a family Easter party. Make up to 30 different cards, print 2 per page, plus a caller list. No sign-up.",
    ogt="Easter Bingo – Free Printable Cards",
    ogd="Make up to 30 different Easter bingo cards for kids, a class or a family party and print them free.",
    h1="Easter Bingo Cards (Free &amp; Printable)",
    lead=("Easter bingo for the whole family or a class before spring break: choose between simple spring words for children and a set of moments from a family egg-hunt day. "
          "Enter the number of players (30 at most) and the tool deals everyone a card of their own. "
          "Print two per sheet, with a list of words to call out. It's free and you don't need an account."),
    opt_class="Easter words (kids &amp; class)", opt_party="Egg hunt &amp; family day", ph="Chocolate bunny&#10;Grandpa finds an egg",
    hint_class="The caller reads the words out. Print the caller list too.", hint_party="Players cross off a square when it happens. No caller needed.",
    sub_class="Mark the word when it's called. First full line wins!", sub_party="Cross it off when it happens. First full line wins!",
    cls=["Bunny", "Egg", "Basket", "Chick", "Duckling", "Lamb", "Tulip", "Daffodil", "Lily", "Carrot", "Jelly beans", "Chocolate egg",
         "Egg hunt", "Spring", "Rain boots", "Butterfly", "Grass", "Nest", "Hatch", "Pastel", "Bonnet", "Ribbon", "Lollipop", "Hop",
         "Garden", "Sunshine", "Rainbow", "Bow", "Paint", "Egg dye", "Hot cross bun", "Picnic", "Bird", "Robin", "Caterpillar", "Flower",
         "Blossom", "Umbrella", "Puddle", "Bee", "Ladybug", "Kite", "Seeds", "Watering can", "Marshmallow chick", "Cookie", "Cupcake",
         "Family", "April", "Bunny ears"],
    party=["Someone finds the first egg", "Someone finds a golden egg", "An egg in a funny hiding spot", "Someone wears bunny ears", "Someone wears pastel colors",
           "A chocolate bunny is eaten ears first", "Jelly beans are spilled", "Someone dyes an egg", "Someone takes a family photo", "Someone has chocolate on their face",
           "Hot cross buns are served", "Someone says \"Happy Easter!\"", "Someone wears a new outfit", "Ham is served", "Deviled eggs are served",
           "Someone finds an empty plastic egg", "An egg is still missing at the end", "Someone hops like a bunny", "Someone hides the eggs again", "Someone trades candy",
           "Someone finds a coin in an egg", "Someone gets an Easter basket", "Someone says \"Spring is here\"", "Flowers on the table", "Someone plays a lawn game",
           "Someone naps after lunch", "Someone eats a marshmallow chick", "Someone draws a face on an egg", "A grandparent tells a story", "Someone wears a hat",
           "Someone gets grass stains", "Someone counts their eggs", "Someone finds more than 10 eggs", "It starts to rain", "Someone sneezes from pollen",
           "A selfie with the Easter bunny", "Carrot cake is served", "A dog finds an egg", "Someone brings dessert", "Someone wins the egg hunt",
           "Someone helps a little one find an egg", "An egg rolling race", "Someone finds a chocolate bunny", "Someone eats the last cookie", "A bird sings in the garden"],
    faq=[("How do you play Easter bingo?", "Everyone receives a card with their own mix of squares. With the spring words, a caller reads from the list and players cover what they hear; with the egg hunt &amp; family set, players tick moments as the day goes on. Completing a line wins."),
         ("Is it good for young children?", "Yes. The Easter words are short and simple: bunny, egg, chick, basket, tulip. For children aged 3 to 6, choose the 4 × 4 card and draw a small picture next to each word on the caller slips."),
         ("Can every child get a different card?", "Yes, for groups of up to 30. Run it again for a second batch if more people join."),
         ("Will it print on my paper?", "It is laid out for both A4 and US Letter, two cards to a sheet. Keep printing at actual size (100%)."),
         ("What can children use as markers?", "Jelly beans, mini chocolate eggs, small pom-poms or a crayon. Jelly beans are the favorite, as long as nobody eats them before the game ends."),
         ("When is Easter 2027?", "Easter Sunday is March 28, 2027. Good Friday is March 26 and Easter Monday is March 29."),
         ("Do I have to pay or register?", "Neither. Print as many cards as your Easter party needs.")],
    seo='''<section class="seo" id="how">
<h2>Two ways to play</h2>
<p>Each child or grown-up needs one card. The words are mixed differently on every card, which keeps the winners coming one at a time instead of all together. A spring flower marks the free centre square of the big card.</p>
<h3>Easter words</h3>
<p>Snip the word list into pieces and hide each one inside a plastic egg. Let a child play caller: crack open an egg, announce the word, and everybody who has it covers the square. Pre-readers manage fine if you add a tiny drawing beside each word and show it around.</p>
<h3>Egg hunt &amp; family day</h3>
<p>Here nobody calls anything. Cards stay in pockets all afternoon, and players tick a square whenever the moment arrives: the first egg turns up, a chocolate bunny loses its ears, grandpa starts a story, a shower sends everyone inside. Teenagers who are "too old" for the egg hunt usually play this one happily.</p>
<p>Five in a line wins. To stretch it out, keep playing for a second line, the corners, or a completely marked card.</p>
<h3>Prize ideas</h3>
<p>Small treats work best: one chocolate egg, a twist of jelly beans, bunny stickers, seed packets to plant, or first pick at the next hunt. In a family game, let the winner choose dessert or get out of drying the dishes.</p>
<p>Prefer your own word list? Fill in a <a href="/blank-bingo-card-template/">blank card template</a> instead. Earlier in March, try the <a href="/st-patricks-day-bingo/">St. Patrick's Day bingo</a> version.</p>
</section>
<section class="seo">
<h2>Where Easter bingo works well</h2>
<h3>In the classroom before the spring break</h3>
<p>Generate a card per pupil from the spring words, with an extra one or two in reserve. Twenty-five children get through a big card in about fifteen minutes, so it fits nicely into the quiet last afternoon before the holidays, once the egg decorating is done. Use the words to talk about spring: which animals are born in spring, which flowers come out first, what a caterpillar turns into.</p>
<p>Example words: <i>bunny, chick, lamb, tulip, daffodil, nest, butterfly, basket, rain boots, hot cross bun.</i> If some families in the class don't celebrate Easter, most of the words are simply about spring, so the game still works for everyone.</p>
<h3>During the family egg hunt</h3>
<p>Hand cards out before the hunt begins, toddlers to grandparents. Most squares are things that crop up at nearly any Easter get-together, so the cards fill without anyone planning it. Add your family's own traditions in the "Your own squares" box, one per line: <i>Uncle Tom hides an egg in the gutter, the dog steals a chocolate, we eat lunch outside.</i> They are mixed into every card.</p>
<h3>A spring nature walk</h3>
<p>Write your own squares for things to spot outside: <i>a robin, a daffodil, a bee, a puddle, a nest, a white flower, a butterfly, a lamb, a cherry blossom.</i> Tick "Only use my squares" and use the 4 × 4 card. Children take the card on a walk and tick each thing when they see it.</p>
</section>
<section class="seo">
<h2>Planning tips</h2>
<p>Easter Sunday 2027 is on March 28, earlier than most years, so many schools play before a break that starts in late March. Print the cards a few days ahead. Card stock in pastel colors lasts longer if children take the cards home, and it looks nice on the Easter table.</p>
<p>Put the words you have already called into a separate bowl; when someone shouts bingo, checking takes a moment. Little ones enjoy lots of tiny prizes more than one big one, and short rounds keep them engaged. Between rounds you can generate brand-new cards, or keep the same ones and ask for a different shape each time.</p>
<p>If you plan an egg hunt for a group, count the eggs before you hide them and write the number down. The square "An egg is still missing at the end" will almost always come true, and it is easier to search when you know how many are left.</p>
</section>
''' ),
]


def build(root, p):
    src = open(os.path.join(root, "valentines-bingo", "index.html"), encoding="utf-8").read()
    s = src
    path = f"/{p['slug']}/"

    def sub(pat, rep, flags=re.S, count=1):
        nonlocal s
        s, n = re.subn(pat, lambda m: rep, s, count=count, flags=flags)
        assert n, (p["slug"], pat[:60])

    sub(r"<title>.*?</title>", f"<title>{E(p['title'])}</title>")
    sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{E(p["desc"])}">')
    sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{SITE}{path}">')
    sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{E(p["ogt"])}">')
    sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{E(p["ogd"])}">')
    sub(r'<meta name="theme-color" content="[^"]*">', f'<meta name="theme-color" content="{p["theme"]}">')
    s = re.sub(r"<!--ogd-->.*?<!--/ogd-->\n?", "", s, flags=re.S)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebApplication", "name": p["deftitle"] + " Card Generator", "applicationCategory": "GameApplication", "operatingSystem": "Any",
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "description": p["desc"]}, faq_ld(p["faq"])]}
    sub(r'<script type="application/ld\+json">.*?</script>', '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False) + "\n</script>")
    # colors
    for a, b in (("#c2185b", p["c1"]), ("#fde7ef", p["c2"]), ("#e8578a", p["c3"])):
        assert a in s
        s = s.replace(a, b)
    # intro
    sub(r"<h1>.*?</h1>\s*<p class=\"lead\">.*?</p>", f'<h1>{p["h1"]}</h1>\n<p class="lead">{p["lead"]}</p>')
    sub(r'<option value="class">[^<]*</option><option value="party">[^<]*</option>',
        f'<option value="class">{p["opt_class"]}</option><option value="party">{p["opt_party"]}</option>')
    sub(r'placeholder="Pink cupcakes&#10;Someone wears red socks"', f'placeholder="{p["ph"]}"')
    sub(r'id="title" maxlength="36" value="[^"]*"', f'id="title" maxlength="36" value="{E(p["deftitle"])}"')
    # text sections + FAQ
    faq = ('<section class="seo" id="faq">\n<h2>FAQ</h2>\n' + "".join(f"<h3>{E(q)}</h3>\n<p>{a}</p>\n" for q, a in p["faq"]) + "</section>\n")
    sub(r'<section class="seo[^"]*" id="how">.*</section>\s*</main>', p["seo"] + faq + "</main>")
    # script
    js = ("const PROMPTS={\nclass:" + json.dumps(p["cls"], ensure_ascii=False) + ",\nparty:" + json.dumps(p["party"], ensure_ascii=False) + "\n};\n"
          f'const HINTS={json.dumps({"class": p["hint_class"], "party": p["hint_party"]}, ensure_ascii=False)};\n'
          f'const SUB={json.dumps({"class": p["sub_class"], "party": p["sub_party"]}, ensure_ascii=False)};\n')
    sub(r"const PROMPTS=\{.*?\nconst SUB=\{[^\n]*\n", js)
    deft = json.dumps(p["deftitle"])
    assert s.count("\"Valentine's Day Bingo\"") == 3
    s = s.replace("\"Valentine's Day Bingo\"", deft)
    sub(r'<div class="cell free">♥<br>FREE</div>', f'<div class="cell free">{p["glyph"]}<br>FREE</div>')
    sub(r"heart\(x,X\+cell/2,Y\+cell\*0\.36,cell\*0\.2\);",
        f'x.font=Math.round(cell*0.3)+"px Arial";x.fillText("{p["glyph"]}",X+cell/2,Y+cell*0.38);')
    sub(r'"valentines-bingo-card-"', f'"{p["slug"]}-card-"')
    s = s.replace('"valentine-bingo"', f'"{p["key"]}"')
    # chrome / play blocks are re-applied by bingo_play.py and site_chrome.py
    for k in ("bp-css", "seo-css", "ck-css"):
        s = re.sub(rf'<style id="{k}">.*?</style>\n?', "", s, flags=re.S)
    for k in ("bp-js", "bp-init", "ck-js"):
        s = re.sub(rf'<script id="{k}">.*?</script>\n?', "", s, flags=re.S)
    s = re.sub(r'<section class="ck" id="ck".*?</section>\n?', "", s, flags=re.S)
    s = s.replace('<a class="on" href="/valentines-bingo/">', '<a href="/valentines-bingo/">')
    main = s[s.find("<main"):s.find("</main>")]
    assert "alentine" not in main.replace("/valentines-bingo/", ""), p["slug"]
    d = os.path.join(root, p["slug"])
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(s)
    print("built", path)


if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    for p in PAGES:
        build(root, p)
