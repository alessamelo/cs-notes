#!/usr/bin/env python3
"""Normalise every note page and regenerate the course and home pages.

Usage:  python tools/build.py            (from the repository root)

What it does
  * Wraps each page listed in tools/site_data.py in the shared template:
    consistent <head>, top bar with breadcrumb, page header, table of
    contents, previous/next links and footer.
  * Legacy pages are converted once: inline <style> blocks, old "back" links,
    duplicated <h1> titles and hand-written tables of contents are removed,
    because the shared stylesheet and template now provide them.
  * Pages that were already converted are re-wrapped from their
    <article class="article"> content, so the script is idempotent.
  * Generates every course index.html and the home page from the manifest.

Requires: beautifulsoup4
"""
from __future__ import annotations

import html
import os
import re
import sys
from pathlib import Path

from bs4 import BeautifulSoup, Comment, NavigableString, Tag

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from site_data import AREAS, COURSES  # noqa: E402

SITE = "CS Notes"
REPO = "https://github.com/alessamelo/cs-notes"
MATHJAX = "https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"
KIND_LABEL = {"theory": "Theory", "practice": "Practice", "exercise": "Exercises", "reference": "Review"}

warnings: list[str] = []
page_headings: dict[str, list[tuple[str, str]]] = {}


# ---------------------------------------------------------------- helpers
def esc(s: str) -> str:
    return html.escape(s, quote=True)


def rel(from_file: Path, to_file: Path) -> str:
    return os.path.relpath(to_file, from_file.parent).replace(os.sep, "/")


def slugify(text: str) -> str:
    text = re.sub(r"<[^>]+>", "", text)
    text = html.unescape(text).lower()
    text = re.sub(r"^\s*(\d+(\.\d+)*)\.?\s*", "", text)          # drop "3.2 " numbering
    text = re.sub(r"[^\w\s-]", "", text, flags=re.UNICODE)
    text = re.sub(r"[\s_]+", "-", text).strip("-")
    return text[:60] or "section"


def text_of(tag: Tag) -> str:
    return re.sub(r"\s+", " ", tag.get_text(" ", strip=True)).strip()


# ------------------------------------------------------- legacy extraction
BACK_RE = re.compile(r"(←|&larr;|back to)", re.I)


def detect_math(raw: str, soup: BeautifulSoup) -> str | None:
    """Return None, 'tex' or 'dollar' depending on how the page writes maths."""
    dollar = False
    for s in soup.find_all("script"):
        body = s.string or ""
        if "MathJax" in body and re.search(r"inlineMath\s*:\s*\[\s*\[\s*['\"]\$['\"]", body):
            dollar = True
    marker = soup.find(attrs={"data-math": True})
    if marker is not None:
        return marker["data-math"]
    content = raw
    has_tex = bool(re.search(r"\\\(|\\\[|\$\$|\\begin\{", content))
    if dollar:
        return "dollar"
    if has_tex or any("mathjax" in (s.get("src") or "").lower() for s in soup.find_all("script")):
        return "tex"
    return None


def extract_legacy(soup: BeautifulSoup, title: str) -> tuple[Tag, str | None]:
    """Return a container holding the page content and an optional lede."""
    body = soup.body or soup
    lede = None
    header = body.find("header", recursive=False) or body.find("header")
    if header is not None:
        p = header.find("p")
        if p is not None and text_of(p):
            lede = text_of(p)
    main = body.find("main")
    container = main if main is not None else body

    for t in container.find_all(["style", "script", "link", "meta", "title"]):
        t.decompose()
    for t in container.find_all("header"):
        # a <header> inside <main> normally repeats the title
        if t.find("h1"):
            t.unwrap()
    for t in container.find_all(["aside", "nav"], class_=re.compile(r"contents|toc")):
        t.decompose()
    for t in container.find_all("main"):        # nested <main> inside the page's <main>
        t.unwrap()
    for t in container.find_all("aside"):       # side comments become callouts (not landmarks)
        t.name = "div"
        t["class"] = (t.get("class") or []) + ["note-box"]
    for cls in ("page-layout", "notes-content", "wrap", "container-notes"):
        for t in container.find_all("div", class_=cls):
            t.unwrap()
    # old "← Back to ..." links (and the <p>/<nav> that held only them)
    for a in container.find_all("a"):
        if BACK_RE.search(a.get_text() or "") and len(text_of(a)) < 60:
            parent = a.parent
            a.decompose()
            if parent is not None and parent.name in ("p", "nav", "div") and not text_of(parent) and not parent.find(["img", "table", "pre"]):
                parent.decompose()
    for c in container.find_all(string=lambda s: isinstance(s, Comment)):
        c.extract()
    # titles: drop h1s that repeat the page title, demote the rest
    # h1s that come before the first h2 restate the page title; later ones
    # start a new part of the note and become h2
    first_h2 = container.find("h2")
    for h1 in container.find_all("h1"):
        before_content = first_h2 is None or (h1.sourceline or 0) < (first_h2.sourceline or 0)
        if before_content or "doc-title" in (h1.get("class") or []):
            h1.decompose()
        else:
            h1.name = "h2"
    # stray footers inside main
    for f in container.find_all("footer"):
        f.decompose()
    return container, lede


def wrap_tables(container: Tag, soup: BeautifulSoup) -> None:
    for table in container.find_all("table"):
        # rows directly under <table> go into an explicit <tbody>
        direct_rows = [r for r in table.find_all("tr", recursive=False)]
        if direct_rows:
            tbody = soup.new_tag("tbody")
            direct_rows[0].insert_before(tbody)
            for r in direct_rows:
                tbody.append(r.extract())
        parent = table.parent
        if parent is not None and parent.name == "div" and "table-wrap" in (parent.get("class") or []):
            continue
        if table.find_parent(class_=re.compile(r"entity-table|table-example|diagram")):
            continue
        wrapper = soup.new_tag("div", attrs={"class": "table-wrap"})
        table.wrap(wrapper)


def label_code(container: Tag) -> None:
    for pre in container.find_all("pre"):
        code = pre.find("code")
        classes = (code.get("class") if code else None) or pre.get("class") or []
        for c in classes:
            m = re.match(r"(?:language|lang)-([\w+#-]+)", c)
            if m and not pre.get("data-lang"):
                pre["data-lang"] = m.group(1).replace("cpp", "C++").replace("csharp", "C#")
        if pre.get("tabindex") is None:
            pre["tabindex"] = "0"        # scrollable regions must be keyboard reachable


def assign_ids(container: Tag) -> list[tuple[int, str, str]]:
    used: set[str] = set()
    for el in container.find_all(id=True):
        used.add(el["id"])
    heads = []
    for h in container.find_all(["h2", "h3"]):
        if h.find_parent(class_=re.compile(r"diagram|card|example-card|method|comparison-item|voice-box")):
            continue
        label = text_of(h)
        if not label:
            continue
        hid = h.get("id")
        if not hid:
            sec = h.parent
            if sec is not None and sec.name == "section" and sec.get("id") and sec.find(["h2", "h3"]) is h:
                hid = sec["id"]
            else:
                base = slugify(label)
                hid = base
                n = 2
                while hid in used:
                    hid = f"{base}-{n}"
                    n += 1
                h["id"] = hid
                used.add(hid)
        heads.append((2 if h.name == "h2" else 3, hid, label))
    return heads


def build_toc(heads: list[tuple[int, str, str]]) -> str:
    h2 = [h for h in heads if h[0] == 2]
    if len(h2) < 2 and len(heads) < 3:
        return ""
    include_h3 = len(heads) <= 30
    out, open_sub = [], False
    for lvl, hid, label in heads:
        if lvl == 3 and not include_h3:
            continue
        if lvl == 2:
            if open_sub:
                out.append("</ol></li>")
                open_sub = False
            elif out:
                out.append("</li>")
            out.append(f'<li><a href="#{esc(hid)}">{esc(label)}</a>')
        else:
            if not out:
                out.append(f'<li><a href="#{esc(hid)}">{esc(label)}</a>')
                continue
            if not open_sub:
                out.append("<ol>")
                open_sub = True
            out.append(f'<li><a href="#{esc(hid)}">{esc(label)}</a></li>')
    if open_sub:
        out.append("</ol></li>")
    elif out:
        out.append("</li>")
    return ('<details class="toc"><summary>On this page</summary>'
            f'<nav aria-label="Table of contents"><ol>{"".join(out)}</ol></nav></details>')


# ---------------------------------------------------------------- template
def head(title: str, description: str, here: Path, math: str | None) -> str:
    css = rel(here, ROOT / "style.css")
    js = rel(here, ROOT / "assets/js/site.js")
    icon = rel(here, ROOT / "assets/icon.png")
    mj = ""
    if math:
        inline = "[['\\\\(', '\\\\)']" + (", ['$', '$']" if math == "dollar" else "") + "]"
        mj = (f"""    <script>window.MathJax = {{ tex: {{ inlineMath: {inline}, displayMath: [['\\\\[', '\\\\]'], ['$$', '$$']] }}, options: {{ skipHtmlTags: ['script', 'noscript', 'style', 'textarea', 'pre', 'code'] }} }};</script>
    <script defer src="{MATHJAX}"></script>
""")
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="{esc(description)}">
    <title>{esc(title)}</title>
    <link rel="icon" type="image/png" href="{icon}">
    <link rel="stylesheet" href="{css}">
    <script src="{js}"></script>
{mj}</head>
"""


def topbar(here: Path, crumbs: list[tuple[str, str | None]]) -> str:
    home = rel(here, ROOT / "index.html")
    icon = rel(here, ROOT / "assets/icon.png")
    items = []
    for i, (label, href) in enumerate(crumbs):
        if href and i < len(crumbs) - 1:
            items.append(f'<li><a href="{href}">{esc(label)}</a></li>')
        else:
            items.append(f'<li aria-current="page">{esc(label)}</li>')
    return f"""<body>
<a class="skip-link" href="#main-content">Skip to content</a>
<div class="topbar">
    <a class="brand" href="{home}"><img src="{icon}" alt="" width="28" height="28">{SITE}</a>
    <nav class="breadcrumb" aria-label="Breadcrumb"><ol>{''.join(items)}</ol></nav>
    <button class="theme-toggle" type="button" aria-label="Toggle dark mode">☾ <span>Dark</span></button>
</div>
"""


def footer(here: Path) -> str:
    return f"""<footer class="site-footer">
    <p>{SITE} — personal Computer Science course notes · <a href="{REPO}">Source on GitHub</a></p>
</footer>
</body>
</html>
"""


# ------------------------------------------------------------- note pages
def process_page(course: dict, unit_idx: int, unit: dict, num: str, page: tuple,
                 prev: tuple | None, nxt: tuple | None) -> None:
    file, title, desc, kind = page
    path = ROOT / course["dir"] / file
    if not path.exists() or path.stat().st_size == 0:
        warnings.append(f"missing page: {course['dir']}/{file}")
        return
    raw = path.read_text(encoding="utf-8", errors="replace")
    soup = BeautifulSoup(raw, "html.parser")
    math = detect_math(raw, soup)
    article = soup.find("article", class_="article")
    lang = None
    if article is not None:                       # already in the new format
        container = article
        lang = article.get("lang")
    else:
        lang = (soup.html.get("lang") if soup.html else None)
        if course["dir"] == "Neural_Networks" and file.endswith("Class3.html"):
            lang = "es"
        container, _ = extract_legacy(soup, title)
        lang = lang if lang and lang != "en" else None

    wrap_tables(container, soup)
    label_code(container)
    heads = assign_ids(container)
    page_headings[f"{course['dir']}/{file}"] = [(hid, label) for lvl, hid, label in heads if lvl == 2]
    toc = build_toc(heads)
    inner = "".join(str(c) for c in container.contents).strip()

    course_index = ROOT / course["dir"] / "index.html"
    crumbs = [("Home", rel(path, ROOT / "index.html")), (course["title"], rel(path, course_index)), (title, None)]
    chips = [f'<span class="chip k-{kind}">{KIND_LABEL[kind]}</span>']
    if lang == "es":
        chips.append('<span class="chip lang-es">Español</span>')
    lang_attr = f' lang="{lang}"' if lang else ""
    math_attr = f' data-math="{math}"' if math else ""

    def pager_link(p, cls, label):
        if not p:
            return ""
        href = rel(path, ROOT / course["dir"] / p[0])
        return f'<a class="{cls}" href="{href}" rel="{"prev" if cls == "prev" else "next"}"><small>{label}</small><span>{esc(p[1])}</span></a>'

    pager = pager_link(prev, "prev", "← Previous") + pager_link(nxt, "next", "Next →")
    layout_cls = "note-layout" if toc else "note-layout no-toc"
    doc = (head(f"{title} · {course['title']} · {SITE}", desc, path, math)
           + topbar(path, crumbs)
           + f"""<div class="page">
<header class="page-header">
    <p class="kicker">{esc(course['title'])} · Unit {unit_idx}: {esc(unit['title'])}</p>
    <h1>{esc(title)}</h1>
    <p class="lede">{esc(desc)}</p>
    <div class="meta">{''.join(chips)}<span class="chip">Note {num}</span></div>
</header>
<div class="{layout_cls}">
<main id="main-content" class="article-wrap">
<article class="article"{lang_attr}{math_attr}>
{inner}
</article>
<nav class="pager" aria-label="Previous and next notes">{pager}</nav>
</main>
{toc}
</div>
</div>
""" + footer(path))
    path.write_text(doc, encoding="utf-8")


# ----------------------------------------------------------- course pages
def page_card(course: dict, num: str, page: tuple, here: Path) -> str:
    file, title, desc, kind = page
    target = ROOT / course["dir"] / file
    if not target.exists() or target.stat().st_size == 0:
        return ""
    href = rel(here, target)
    topics = page_headings.get(f"{course['dir']}/{file}", [])[:8]
    chips = "".join(f'<li><a href="{href}#{esc(hid)}">{esc(re.sub(r"^[0-9.]+ ?", "", label))}</a></li>' for hid, label in topics)
    topic_html = f'<ul class="topic-list">{chips}</ul>' if chips else ""
    return (f'<li><a class="unit-page" href="{href}"><span class="num">{num}</span>'
            f'<span class="title">{esc(title)}</span><span class="desc">{esc(desc)} '
            f'<span class="chip k-{kind}">{KIND_LABEL[kind]}</span></span></a>{topic_html}</li>')


def course_page(course: dict) -> None:
    here = ROOT / course["dir"] / "index.html"
    units_html = []
    n_pages = 0
    for ui, unit in enumerate(course["units"], 1):
        cards = []
        for pi, page in enumerate(unit.get("pages", []), 1):
            card = page_card(course, f"{ui}.{pi}", page, here)
            if card:
                cards.append(card)
                n_pages += 1
        for href, label in unit.get("links", []):
            target = (here.parent / href).resolve()
            if target.exists():
                cards.append(f'<li><a class="unit-page" href="{href}"><span class="num">↗</span>'
                             f'<span class="title">{esc(label)}</span><span class="desc">Covered in another course</span></a></li>')
        units_html.append(f"""<section class="unit" aria-labelledby="unit-{ui}">
    <div class="unit-head"><h3 id="unit-{ui}">Unit {ui} · {esc(unit['title'])}</h3></div>
    <ul class="unit-pages">{''.join(cards)}</ul>
</section>""")
    course["_n_pages"] = n_pages
    tools = ""
    if course.get("tools"):
        items = "".join(f'<li><a class="unit-page" href="{f}"><span class="num">⚙</span><span class="title">{esc(t)}</span><span class="desc">{esc(d)}</span></a></li>' for f, t, d in course["tools"])
        tools = f'<section class="panel" aria-labelledby="tools"><h2 id="tools">Tools and demos</h2><ul class="unit-pages">{items}</ul></section>'
    projects = ""
    if course.get("projects"):
        items = "".join(f"<li>{esc(p)}</li>" for p in course["projects"])
        projects = f'<section class="panel prose" aria-labelledby="projects"><h2 id="projects">Suggested projects</h2><p>Practice projects that apply the notes above.</p><ul>{items}</ul></section>'
    refs = "".join(
        f'<li>{esc(t)}' + (f' — <a href="{u}">{esc(re.sub(r"^https?://", "", u).rstrip("/"))}</a>' if u else "") + "</li>"
        for t, u in course.get("references", []))
    area = dict(AREAS)[course["area"]]
    doc = (head(f"{course['title']} · {SITE}", course["description"], here, None)
           + topbar(here, [("Home", "../index.html"), (course["title"], None)])
           + f"""<div class="page course">
<header class="page-header">
    <p class="kicker">{esc(area)}</p>
    <h1>{esc(course['title'])}</h1>
    <p class="lede">{esc(course['description'])}</p>
    <div class="meta"><span class="chip">{n_pages} notes</span><span class="chip">{len(course['units'])} units</span></div>
</header>
<main id="main-content">
<section class="panel prose" aria-labelledby="about"><h2 id="about">About this course</h2>{course.get('about', '')}
<div class="legend"><span class="chip k-theory">Theory</span><span class="chip k-practice">Practice</span><span class="chip k-exercise">Exercises</span><span class="chip k-reference">Review</span></div>
</section>
<section class="panel" aria-labelledby="units"><h2 id="units">Units and notes</h2>
{''.join(units_html)}
</section>
{tools}{projects}
<section class="panel prose references" aria-labelledby="refs"><h2 id="refs">References and further reading</h2><ul>{refs}</ul></section>
</main>
</div>
""" + footer(here))
    here.write_text(doc, encoding="utf-8")


def home_page() -> None:
    here = ROOT / "index.html"
    sections = []
    for key, label in AREAS:
        cards = []
        for c in COURSES:
            if c["area"] != key:
                continue
            cards.append(f'<a class="course-card" href="{c["dir"]}/index.html"><h3>{esc(c["title"])}</h3>'
                         f'<p>{esc(c["description"])}</p><span class="stats">{c["_n_pages"]} notes · {len(c["units"])} units</span></a>')
        if cards:
            sections.append(f'<section class="panel" aria-labelledby="area-{key}"><h2 class="area-title" id="area-{key}">{esc(label)}</h2><div class="course-grid">{"".join(cards)}</div></section>')
    total = sum(c["_n_pages"] for c in COURSES)
    doc = (head(f"{SITE} — Computer Science Course Notes", "Structured Computer Science course notes: AI, machine learning, NLP, optimization, systems, networks, programming and web development.", here, None)
           + topbar(here, [("Home", None)])
           + f"""<div class="page home">
<header class="page-header">
    <p class="kicker">Personal knowledge base</p>
    <h1>Computer Science Course Notes</h1>
    <p class="lede">Notes, worked examples and references written throughout my Computer Science degree, organised by course and unit so they can be read like a small textbook.</p>
    <div class="meta"><span class="chip">{len(COURSES)} courses</span><span class="chip">{total} notes</span></div>
</header>
<main id="main-content">
<section class="panel prose" aria-labelledby="how"><h2 id="how">How the notes are organised</h2>
<p>Each course has a landing page with a short description, its units in teaching order, and a list of references. Inside a unit, notes move from definitions and theory to algorithms, worked examples and code. Every note has a table of contents and links to the previous and next note in the course.</p>
<div class="legend"><span class="chip k-theory">Theory — concepts, definitions, derivations</span><span class="chip k-practice">Practice — code and step-by-step implementation</span><span class="chip k-exercise">Exercises — solved problems</span><span class="chip k-reference">Review — summaries and study guides</span></div>
</section>
{''.join(sections)}
</main>
</div>
""" + footer(here))
    here.write_text(doc, encoding="utf-8")


def main() -> None:
    for course in COURSES:
        flat = []
        for ui, unit in enumerate(course["units"], 1):
            for pi, page in enumerate(unit.get("pages", []), 1):
                if (ROOT / course["dir"] / page[0]).exists() and (ROOT / course["dir"] / page[0]).stat().st_size:
                    flat.append((ui, unit, f"{ui}.{pi}", page))
        for i, (ui, unit, num, page) in enumerate(flat):
            prev = flat[i - 1][3] if i > 0 else None
            nxt = flat[i + 1][3] if i + 1 < len(flat) else None
            process_page(course, ui, unit, num, page, prev, nxt)
        course_page(course)
    home_page()
    for w in warnings:
        print("WARN", w)
    print(f"built {sum(c.get('_n_pages', 0) for c in COURSES)} notes in {len(COURSES)} courses")


if __name__ == "__main__":
    main()
