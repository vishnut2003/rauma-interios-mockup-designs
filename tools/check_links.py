"""Check every local link in the mockups.

    python tools/check_links.py

Checks designs/index.html and every page in designs/v1 and designs/v2.
Fails (exit 1) if any href/src points at a missing file, any #fragment points
at a missing id, any <use href="#i-..."> icon is not in the page's sprite, or a
CSS url() is missing. Links that carry data-page="..." (pages not built yet) or
data-demo="..." (demo-only actions) are intercepted by main.js, which shows a
note instead of navigating, so they are counted, not failed.
"""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote

DESIGNS = Path(__file__).resolve().parent.parent / "designs"
SITES = [DESIGNS / "v1", DESIGNS / "v2"]


class Collector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.refs, self.uses, self.pending = set(), [], [], []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.add(a["id"])
        if tag == "use":
            self.uses.append(a.get("href", ""))
            return
        if tag == "a" and ("data-page" in a or "data-demo" in a):
            # data-page: page not built yet; data-demo: demo-only action (video, call, WhatsApp).
            # main.js intercepts both and shows a note instead of navigating.
            self.pending.append(a.get("href", ""))
            return
        for key in ("href", "src", "poster"):
            if a.get(key):
                self.refs.append(a[key])


def parse(path):
    c = Collector()
    c.feed(path.read_text(encoding="utf-8"))
    return c


def main():
    pages = [DESIGNS / "index.html"] + [p for s in SITES for p in sorted(s.rglob("*.html"))]
    pages = [p for p in pages if p.exists()]
    parsed = {p.resolve(): parse(p) for p in pages}
    problems, checked, pending = [], 0, set()
    for page, c in parsed.items():
        rel = page.relative_to(DESIGNS)
        for u in c.uses:
            if u[1:] not in c.ids:
                problems.append(f"{rel}: missing icon {u}")
        for href in c.pending:
            pending.add(href)
        for ref in c.refs:
            parts = urlsplit(ref)
            if parts.scheme in ("http", "https", "mailto", "tel") or ref.startswith("//"):
                continue
            checked += 1
            target = page if not parts.path else (page.parent / unquote(parts.path)).resolve()
            if not target.exists():
                problems.append(f"{rel}: broken link {ref}")
                continue
            if parts.fragment and target.suffix == ".html":
                ids = parsed.get(target) or parse(target)
                if parts.fragment not in ids.ids:
                    problems.append(f"{rel}: missing anchor {ref}")
    for site in SITES:
        css = site / "css" / "style.css"
        if not css.exists():
            continue
        for m in re.finditer(r'url\("?([^")]+)"?\)', css.read_text(encoding="utf-8")):
            if not m.group(1).startswith(("http", "data:")):
                checked += 1
                if not (css.parent / m.group(1)).resolve().exists():
                    problems.append(f"{css.relative_to(DESIGNS)}: broken url {m.group(1)}")

    print(f"{len(pages)} pages, {checked} local references checked")
    print(f"{len(pending)} distinct links are placeholders (data-page / data-demo)")
    for p in problems:
        print("  FAIL", p)
    print("OK" if not problems else f"{len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
