from weekly import read_weekly


def test_reads_front_matter(tmp_path):
    (tmp_path / "2026-W49.md").write_text("---\nstage: 1\nweek: 1\nhours: 6.5\n---\nbody", encoding="utf-8")
    [e] = read_weekly(tmp_path)
    assert (e.stage, e.week, e.hours, e.warnings) == (1, 1, 6.5, ())


def test_bad_or_missing_hours_warn(tmp_path):
    (tmp_path / "a.md").write_text("---\nweek: 2\nhours: ~6\n---\n", encoding="utf-8")
    (tmp_path / "b.md").write_text("no front matter", encoding="utf-8")
    es = read_weekly(tmp_path)
    assert [e.hours for e in es] == [0.0, 0.0]
    assert "a.md" in es[0].warnings[0] and "b.md" in es[1].warnings[0]


def test_skips_templates_and_missing_dir(tmp_path):
    (tmp_path / "_template.md").write_text("---\nhours: 9\n---\n", encoding="utf-8")
    assert read_weekly(tmp_path) == [] and read_weekly(tmp_path / "nope") == []
