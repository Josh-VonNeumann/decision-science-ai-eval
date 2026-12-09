import os
import subprocess
import sys
from datetime import date
from pathlib import Path

import pytest

import progress
from checkpoints import Checkpoint
from config import stage_config
from helpers import ROOT, copy_repo_bits, real_weeks
from progress import render_markdown, summarize, update_readme
from schedule import Status, load_schedule
from weekly import WeeklyEntry

S1 = stage_config(1)


def test_before_start():  # Review Focus 4
    s = summarize(real_weeks(), [], [], S1, today=date(2026, 11, 27))
    assert (s.current_week, s.calendar_week, s.weeks_behind) == (1, 0, 0)
    assert "Starts 2026-11-30" in render_markdown(s)


def test_behind_and_counts():
    weeks = real_weeks(done=[1, 2])
    cps = [Checkpoint(1, n, "t", n == 1) for n in range(1, 5)]
    weekly = [WeeklyEntry(Path("x"), 1, 1, 6.5, ()), WeeklyEntry(Path("y"), 2, 1, 99, ())]
    s = summarize(weeks, cps, weekly, S1, today=date(2026, 12, 21))
    assert (s.current_week, s.calendar_week, s.weeks_behind, s.done_weeks, s.hours, s.checkpoints_passed) == (
        3, 4, 1, 2, 6.5, 1,
    )
    md = render_markdown(s)
    assert all(t in md for t in ["2 / 26", f"6.5 / {S1.hours_target}", "1 / 4", "1 behind"])


def test_after_end_and_all_done():
    s = summarize(real_weeks(done=range(1, 27)), [], [], S1, today=date(2027, 12, 1))
    assert (s.calendar_week, s.current_week, s.weeks_behind) == (26, None, 0)


def test_skipped_counts_as_done():
    s = summarize(real_weeks(done=[1], skipped=[2]), [], [], S1, today=date(2026, 12, 7))
    assert (s.current_week, s.done_weeks) == (3, 2)


def test_update_readme():
    r = "a\n<!-- progress:start -->\nold\n<!-- progress:end -->\nb\n"
    assert update_readme(r, "NEW") == "a\n<!-- progress:start -->\nNEW\n<!-- progress:end -->\nb\n"
    with pytest.raises(ValueError):
        update_readme("no markers", "NEW")


def test_cli_survives_cp950_console():  # Review Focus 1
    env = {**os.environ, "PYTHONIOENCODING": "cp950", "PYTHONUTF8": "0"}
    r = subprocess.run(
        [sys.executable, "scripts/progress.py", "status", "--today", "2026-12-21"],
        cwd=ROOT, env=env, capture_output=True,
    )
    assert r.returncode == 0 and b"Weeks done:" in r.stdout


def test_cli_set_status_rejects_unknown_value(tmp_path, capsys):  # Review Focus 2
    root = copy_repo_bits(tmp_path)
    f = root / "plans/stage1-schedule.md"
    before = f.read_bytes()
    assert progress.main(["set-status", "1", "Dnoe"], root=root) == 1
    assert "Unknown status" in capsys.readouterr().err and f.read_bytes() == before


def test_cli_set_status_writes(tmp_path):
    root = copy_repo_bits(tmp_path)
    f = root / "plans/stage1-schedule.md"
    before = f.read_bytes()
    assert progress.main(["set-status", "1", "in progress"], root=root) == 0
    assert load_schedule(f)[0].status is Status.IN_PROGRESS and b"| In progress |" in f.read_bytes()
    after = f.read_bytes()  # Review Focus 3: no CRLF conversion, only one line changed
    assert b"\r\n" not in after
    assert sum(a != b for a, b in zip(before.split(b"\n"), after.split(b"\n"))) == 1


def test_cli_tick_writes_and_rejects_unknown(tmp_path, capsys):
    root = copy_repo_bits(tmp_path)
    plan = root / "plans/master-plan.md"
    assert progress.main(["tick", "1", "2"], root=root) == 0
    assert b"\r\n" not in plan.read_bytes() and b"- [x]" in plan.read_bytes()
    assert progress.main(["tick", "1", "9"], root=root) == 1
    assert "checkpoint 9" in capsys.readouterr().err


def test_update_readme_fills_an_empty_block():
    r = "a\n<!-- progress:start -->\n<!-- progress:end -->\nb\n"
    assert update_readme(r, "NEW") == "a\n<!-- progress:start -->\nNEW\n<!-- progress:end -->\nb\n"


def test_update_readme_handles_crlf():
    r = "a\r\n<!-- progress:start -->\r\nold\r\n<!-- progress:end -->\r\nb\r\n"
    out = update_readme(r, "L1\nL2")
    assert out == "a\r\n<!-- progress:start -->\r\nL1\r\nL2\r\n<!-- progress:end -->\r\nb\r\n"
