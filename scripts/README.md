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
