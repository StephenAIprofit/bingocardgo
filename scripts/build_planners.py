"""Build the printable planner pages (see planner_engine.py and planner_pages*.py).

    python3 scripts/build_planners.py .   (then site_chrome.py)
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from planner_engine import page
import planner_pages

PAGES = list(planner_pages.PAGES)
for mod in ("planner_pages2", "planner_pages3"):
    try:
        PAGES += __import__(mod).PAGES
    except ModuleNotFoundError:
        pass

if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    for p in PAGES:
        d = os.path.join(root, p["path"].strip("/"))
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page(p))
        print("built", p["path"])
    import planner_hubs
    for lang in ("en", "fr", "ja"):
        path = planner_hubs.HUBS[lang]["path"]
        d = os.path.join(root, path.strip("/"))
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(planner_hubs.hub_page(lang))
        print("built", path)
