from pathlib import Path

from build_site import build, export_page, render_index
from helpers import FIXTURES, summary_fixture
from pages import PageMeta, read_page_meta


def meta(slug, **kw):
    return PageMeta(Path(f"{slug}.py"), slug, kw.pop("title", slug), "sum", **kw)


def test_index_lists_non_drafts_sorted_and_escaped():
    html = render_index(
        [meta("b", week=10), meta("a", week=3, title="<b>&</b>"), meta("d", draft=True), meta("n")],
        [meta("x", date="2026-12-01"), meta("y", date="2027-01-01")],
        summary_fixture(),
    )
    assert html.index('href="gallery/a.html"') < html.index('href="gallery/b.html"') < html.index('href="gallery/n.html"')
    assert "gallery/d.html" not in html and "&lt;b&gt;&amp;&lt;/b&gt;" in html
    assert html.index("articles/y.html") < html.index("articles/x.html")
    assert '<meta charset="utf-8">' in html and "0 / 4" in html


def test_empty_sections_say_coming_soon():
    assert render_index([], [], summary_fixture()).count("Coming soon") == 2


def test_build_without_export(tmp_path):
    build(tmp_path / "_site", export=False)
    assert {p.name for p in (tmp_path / "_site").iterdir()} >= {"index.html", "style.css", ".nojekyll"}
    assert "gallery/demo.html" not in (tmp_path / "_site/index.html").read_text(encoding="utf-8")  # demo is a draft


def test_export_demo_page(tmp_path):
    out = export_page(read_page_meta(FIXTURES / "demo_page.py"), "gallery", tmp_path)
    assert out == tmp_path / "gallery/demo_page.html" and "<html" in out.read_text(encoding="utf-8").lower()


def test_no_export_keeps_previous_exports(tmp_path):
    out = tmp_path / "_site"
    (out / "gallery").mkdir(parents=True)
    (out / "gallery" / "old.html").write_text("<html></html>", encoding="utf-8")
    (out / ".nojekyll").write_bytes(b"")  # every previous build leaves this marker
    build(out, export=False)
    assert (out / "gallery" / "old.html").exists() and (out / "index.html").exists()


def test_gallery_cards_link_to_source_without_nested_links():
    from html.parser import HTMLParser

    html = render_index([meta("a", week=3)], [], summary_fixture(), repo_url="https://github.com/u/r")
    assert 'href="https://github.com/u/r/blob/main/gallery/a.py"' in html and ">Source</a>" in html

    class Depth(HTMLParser):
        depth = deepest = 0

        def handle_starttag(self, tag, attrs):
            if tag == "a":
                self.depth += 1
                self.deepest = max(self.deepest, self.depth)

        def handle_endtag(self, tag):
            if tag == "a":
                self.depth -= 1

    parser = Depth()
    parser.feed(html)
    assert parser.deepest == 1  # an <a> inside an <a> is invalid HTML
