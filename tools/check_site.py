"""Static checks for the TSIS #01 website (standard library only).

Usage: python3 tools/check_site.py src
Prints one PASS/FAIL line per check and exits with code 1 if any check fails.
"""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

MAIN_PAGES = ["index.html", "education.html", "activities.html", "contact.html"]
TEST_IDS = ["lang-kk", "lang-ru", "lang-en", "menu"]
SECTIONS = ["intro", "education", "subjects", "activities",
            "projects", "plans", "contact", "privacy"]
LANGS = ["kk", "ru", "en"]


class Page(HTMLParser):
    """Collects the tags and attributes we need from one HTML file."""

    def __init__(self):
        super().__init__()
        self.tags = []          # (tag, attrs dict) for every start tag
        self.title = ""
        self.in_title = False

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))
        if tag == "title":
            self.in_title = True

    def handle_startendtag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False

    def handle_data(self, data):
        if self.in_title:
            self.title += data

    def attr_values(self, name):
        return [a[name] for _, a in self.tags if a.get(name) is not None]


def parse_i18n(path):
    """Read window.I18N = {kk:{...}, ru:{...}, en:{...}} into Python dicts."""
    text = path.read_text(encoding="utf-8")
    starts = [(m.group(1), m.end()) for m in re.finditer(r"\b(kk|ru|en)\s*:\s*\{", text)]
    result = {}
    for i, (lang, start) in enumerate(starts):
        end = starts[i + 1][1] if i + 1 < len(starts) else len(text)
        block = text[start:end]
        pairs = re.findall(r'"((?:[^"\\]|\\.)*)"\s*:\s*"((?:[^"\\]|\\.)*)"', block)
        result[lang] = dict(pairs)
    return result


def is_local(url):
    return not re.match(r"^(https?:|mailto:|tel:|data:|#|//|javascript:)", url)


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 tools/check_site.py <site-folder>")
        sys.exit(2)
    site = Path(sys.argv[1])
    html_files = sorted(site.rglob("*.html"))
    pages = {}
    for f in html_files:
        p = Page()
        p.feed(f.read_text(encoding="utf-8"))
        pages[f] = p
    results = []

    # 1. Language buttons and menu button on every main page
    problems = []
    for name in MAIN_PAGES:
        f = site / name
        if f not in pages:
            problems.append(name + ": file missing")
            continue
        ids = pages[f].attr_values("data-testid")
        missing = [t for t in TEST_IDS if t not in ids]
        if missing:
            problems.append(name + ": no " + ", ".join(missing))
    results.append(("1 lang buttons + menu on main pages", problems))

    # 2. All 8 data-section names exist across the pages
    found = set()
    for p in pages.values():
        found.update(p.attr_values("data-section"))
    missing = [s for s in SECTIONS if s not in found]
    results.append(("2 all 8 data-section blocks", ["missing: " + ", ".join(missing)] if missing else []))

    # 3. charset utf-8, viewport and non-empty title on every .html file
    problems = []
    for f, p in pages.items():
        metas = [a for t, a in p.tags if t == "meta"]
        if not any(a.get("charset", "").lower() == "utf-8" for a in metas):
            problems.append(f.name + ": no meta charset utf-8")
        if not any(a.get("name") == "viewport" and a.get("content") for a in metas):
            problems.append(f.name + ": no viewport meta")
        if not p.title.strip():
            problems.append(f.name + ": empty or missing <title>")
    results.append(("3 charset, viewport, title", problems))

    # 4. Every <img> has a non-empty alt
    problems = []
    for f, p in pages.items():
        for t, a in p.tags:
            if t == "img" and not (a.get("alt") or "").strip():
                problems.append(f.name + ": img " + a.get("src", "?") + " has no alt")
    results.append(("4 img alt text", problems))

    # 5. Local href/src point to existing files, no "http://" anywhere
    problems = []
    for f, p in pages.items():
        for t, a in p.tags:
            for attr in ("href", "src"):
                url = a.get(attr)
                if url and is_local(url):
                    path = url.split("#")[0].split("?")[0]
                    # "/css/style.css" is relative to the site root (htdocs), not to the page
                    base = site if path.startswith("/") else f.parent
                    target = (base / path.lstrip("/")).resolve()
                    if not target.exists():
                        problems.append(f.name + ": broken link " + url)
    for f in sorted(site.rglob("*")):
        if f.suffix in (".html", ".css", ".js"):
            for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
                if "http://" in line:
                    problems.append(f"{f.relative_to(site)}:{n}: contains http://")
        if f.suffix == ".css":
            for url in re.findall(r"url\(\s*['\"]?([^'\")]+)", f.read_text(encoding="utf-8")):
                if is_local(url) and not (f.parent / url).exists():
                    problems.append(f"{f.relative_to(site)}: missing file {url}")
    results.append(("5 local links exist, no http://", problems))

    # 6. i18n keys: used keys exist in kk/ru/en, same key sets, no empty values
    problems = []
    i18n_file = site / "js" / "i18n.js"
    if not i18n_file.exists():
        problems.append("js/i18n.js missing")
    else:
        i18n = parse_i18n(i18n_file)
        used = set()
        for p in pages.values():
            used.update(p.attr_values("data-i18n"))
            for page in p.attr_values("data-page"):   # app.js also uses title.<page> and meta.<page>
                used.update(["title." + page, "meta." + page])
        for lang in LANGS:
            keys = i18n.get(lang)
            if not keys:
                problems.append(lang + ": language block not found")
                continue
            for k in sorted(used - set(keys)):
                problems.append(f"{lang}: missing key {k}")
            for k in sorted(keys):
                if not keys[k].strip():
                    problems.append(f"{lang}: empty value for {k}")
        base = set(i18n.get("en", {}))
        for lang in ("kk", "ru"):
            diff = base ^ set(i18n.get(lang, {}))
            if diff and lang in i18n:
                problems.append(f"{lang} and en differ in keys: " + ", ".join(sorted(diff)))
    results.append(("6 i18n keys in kk, ru, en", problems))

    # 7. target="_blank" links have rel="noopener"
    problems = []
    for f, p in pages.items():
        for t, a in p.tags:
            if a.get("target") == "_blank" and "noopener" not in (a.get("rel") or "").split():
                problems.append(f.name + ": " + a.get("href", "?") + " has no rel=noopener")
    results.append(("7 target=_blank has rel=noopener", problems))

    failed = 0
    for name, problems in results:
        if problems:
            failed += 1
            print(f"FAIL  {name}")
            for msg in problems:
                print("      - " + msg)
        else:
            print(f"PASS  {name}")
    print(f"\n{len(results) - failed}/{len(results)} checks passed, {len(html_files)} html files")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
