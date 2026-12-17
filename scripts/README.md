# Build scripts

`index.html` (English) is the source. After changing it, rebuild the translated pages:

```
python3 scripts/build_fr.py .
python3 scripts/build_ja.py .
```

`ja/mandala-chart/index.html` is a standalone page and is edited directly.

Vision board pages (EN / FR / JA) are generated from one template and the language texts in one script:

```
python3 scripts/build_vision_board.py .
```

About and Privacy pages (EN / FR / JA):

```
python3 scripts/build_info_pages.py .
```

Savings challenge pages (EN `/savings-challenge/` + FR `/fr/defi-52-semaines/`):

```
python3 scripts/build_savings.py .
```

Wheel of life pages (EN `/wheel-of-life/` + FR `/fr/roue-de-la-vie/`):

```
python3 scripts/build_wheel.py .
```

`habit-tracker/`, `ja/fuutou-chokin/`, `ja/bonenkai-bingo/` `new-years-eve-bingo/` `valentines-bingo/` and `couples-bingo/` are standalone pages and are edited directly.

2027 printable calendar (EN `/2027-calendar-printable/` + JA `/ja/2027-calendar/`) and its PDFs in `/downloads/2027-calendar/` (needs `google-chrome` and `qpdf`; add `--no-pdf` to rebuild only the pages):

```
python3 scripts/build_calendar.py .
```

JA `/ja/otoshidama/` (お年玉の相場・計算) and EN `/word-of-the-year-generator/`:

```
python3 scripts/build_newyear_pages.py .
```

Holiday and お年玉 sources are listed at the top of each script.

Edit squares / mark squares on the bingo card pages (NYE, Valentine's, couples, 忘年会, blank template). Run after the page builds and before `site_chrome.py`:

```
python3 scripts/bingo_play.py .
```

**Always run this last.** It writes the shared top navigation and the mobile menu into every page:

```
python3 scripts/site_chrome.py .
```

To change the menu items, edit `NAV` in `scripts/site_chrome.py`.

## llms.txt and robots.txt

`llms.txt` at the root is a plain summary of the site for AI tools, with every page in `sitemap.xml`. When you add or remove a page, add or remove it in `llms.txt` too. `robots.txt` allows all crawlers and names the main AI crawlers explicitly.
