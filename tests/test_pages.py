import pytest

from pages import PageMetaError, read_page_meta


def write(tmp_path, header):
    p = tmp_path / "clt-demo.py"
    p.write_text(header + "import marimo\n", encoding="utf-8")
    return p


def test_reads_meta(tmp_path):
    m = read_page_meta(
        write(tmp_path, '# /// page\n# title = "Bayes × priors"\n# summary = "s"\n# week = 3\n# tags = ["a"]\n# ///\n')
    )
    assert (m.slug, m.title, m.week, m.tags, m.draft, m.interactive) == ("clt-demo", "Bayes × priors", 3, ("a",), False, False)


def test_no_block_is_none(tmp_path):
    assert read_page_meta(write(tmp_path, "")) is None


def test_missing_title_names_file(tmp_path):
    with pytest.raises(PageMetaError, match="clt-demo.py"):
        read_page_meta(write(tmp_path, '# /// page\n# summary = "s"\n# ///\n'))


def test_bad_toml_names_file(tmp_path):
    with pytest.raises(PageMetaError, match="clt-demo.py"):
        read_page_meta(write(tmp_path, "# /// page\n# title = \n# ///\n"))


def test_crlf_file_still_reads(tmp_path):
    p = tmp_path / "crlf.py"
    p.write_bytes(b'# /// page\r\n# title = "T"\r\n# summary = "s"\r\n# ///\r\nimport marimo\r\n')
    assert read_page_meta(p).title == "T"
