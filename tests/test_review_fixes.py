"""Regression tests for the final-review findings (2026-11-27)."""

import shutil
import subprocess
import sys

import pytest

import progress
from build_site import BuildError, build
from helpers import ROOT, copy_repo_bits
from pages import PageMetaError, read_page_meta
from schedule import ScheduleError, parse_schedule
from weekly import read_weekly

_COPY = ("scripts", "tests", "plans", "notebooks", "gallery", "articles", "site", "pyproject.toml")


def _copy_repo(tmp_path):
    repo = tmp_path / "repo"
    for name in _COPY:
        src = ROOT / name
        if src.is_dir():
            shutil.copytree(src, repo / name, ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache"))
        else:
            shutil.copy2(src, repo / name)
    return repo


def _run(repo, *args):
    return subprocess.run(
        [sys.executable, *args], cwd=repo, capture_output=True, text=True, encoding="utf-8", errors="replace"
    )


# Finding 1 (critical): recording progress must not break the suite that CI runs before every deploy.
def test_suite_survives_recorded_progress(tmp_path):
    repo = _copy_repo(tmp_path)
    assert _run(repo, "scripts/progress.py", "set-status", "1", "Done").returncode == 0
    assert _run(repo, "scripts/progress.py", "set-status", "2", "In progress").returncode == 0
    assert _run(repo, "scripts/progress.py", "tick", "1", "3").returncode == 0
    (repo / "gallery" / "demo.py").unlink()  # the spec says to delete it once a real page is live
    r = _run(repo, "-m", "pytest", "-q", "-p", "no:cacheprovider", "-k", "not test_suite_survives_recorded_progress")
    assert r.returncode == 0, r.stdout[-3000:]


# Finding 2: `readme` must surface weekly warnings, not silently count 0 hours.
def test_readme_prints_weekly_warnings(tmp_path, capsys):
    root = copy_repo_bits(tmp_path)
    (root / "README.md").write_text("<!-- progress:start -->\n<!-- progress:end -->\n", encoding="utf-8")
    weekly = root / "progress" / "weekly"
    weekly.mkdir(parents=True)
    (weekly / "2026-W49.md").write_text("---\nweek: 1\nhours: ~6\n---\n", encoding="utf-8")
    assert progress.main(["readme", "--today", "2026-12-07"], root=root) == 0
    assert "2026-W49.md" in capsys.readouterr().err


# Finding 3: a status typo must give build_site a one-line error, not a traceback.
def test_build_site_reports_schedule_typo_cleanly(tmp_path):
    repo = _copy_repo(tmp_path)
    shutil.copytree(ROOT / "tests" / "fixtures" / "plans", repo / "plans", dirs_exist_ok=True)
    schedule = repo / "plans" / "stage1-schedule.md"
    schedule.write_text(schedule.read_text(encoding="utf-8").replace("| Not started |", "| Not strated |", 1), encoding="utf-8")
    r = _run(repo, "scripts/build_site.py", "--no-export", "--out", str(tmp_path / "_site"))
    assert r.returncode == 1 and "Traceback" not in r.stderr and "week 1" in r.stderr


# Finding 4: --out must never wipe or write into a folder that is not a previous site build.
def test_refuses_to_clobber_a_non_site_folder(tmp_path):
    src = tmp_path / "gallery"
    src.mkdir()
    (src / "my-page.py").write_text("x", encoding="utf-8")
    for export in (True, False):
        with pytest.raises(BuildError, match="refusing"):
            build(src, export=export)
    assert sorted(p.name for p in src.iterdir()) == ["my-page.py"]


# Finding 6: a UTF-8 BOM (PowerShell 5.1 writes one) must not hide hours or pages; bad encodings name the file.
def test_weekly_with_bom_counts_hours(tmp_path):
    (tmp_path / "2026-W49.md").write_bytes("﻿---\nweek: 1\nhours: 5\n---\n".encode("utf-8"))
    [e] = read_weekly(tmp_path)
    assert (e.hours, e.warnings) == (5.0, ())


def test_weekly_not_utf8_warns_with_file_name(tmp_path):
    (tmp_path / "bad.md").write_bytes("---\nhours: 3\n---\n\u8aaa\u660e".encode("cp950"))  # non-UTF-8 bytes
    [e] = read_weekly(tmp_path)
    assert e.hours == 0.0 and "bad.md" in e.warnings[0]


def test_page_with_bom_reads(tmp_path):
    p = tmp_path / "bom.py"
    p.write_bytes('﻿# /// page\n# title = "T"\n# summary = "s"\n# ///\nimport marimo\n'.encode("utf-8"))
    assert read_page_meta(p).title == "T"


def test_page_not_utf8_names_file(tmp_path):
    p = tmp_path / "bad.py"
    p.write_bytes('# /// page\n# title = "\u8aaa\u660e"\n# summary = "s"\n# ///\n'.encode("cp950"))  # non-UTF-8 bytes
    with pytest.raises(PageMetaError, match="bad.py"):
        read_page_meta(p)


# Finding 7: a schedule rewritten with ASCII parentheses must still parse; no rows at all is an error.
def test_ascii_parentheses_rows_parse():
    text = "Start 2026-11-30\n\n## Weeks\n\n| Week | Topic | Reading | Exercise | Gallery | Status |\n| --- | --- | --- | --- | --- | --- |\n| 1 (11/30) | Linear algebra | 3B1B | grids | repo | Not started |\n"
    [w] = parse_schedule(text)
    assert (w.number, w.topic) == (1, "Linear algebra")


def test_schedule_without_rows_is_an_error():
    with pytest.raises(ScheduleError, match="no week rows"):
        parse_schedule("Start 2026-11-30\n\nnothing here\n")


# Found during verification: OneDrive marks synced folders in _site/ read-only, and rmtree then fails on Windows.
def test_clear_removes_read_only_entries(tmp_path):
    import os
    import stat

    from build_site import _clear

    out = tmp_path / "_site"
    (out / "gallery").mkdir(parents=True)
    (out / "gallery" / "a.html").write_text("x", encoding="utf-8")
    os.chmod(out / "gallery" / "a.html", stat.S_IREAD)
    os.chmod(out / "gallery", stat.S_IREAD | stat.S_IEXEC)
    _clear(out)
    assert not out.exists()
