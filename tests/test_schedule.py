from datetime import date

import pytest

from helpers import FIX_SCHEDULE
from schedule import ScheduleError, Status, load_schedule, parse_schedule, set_status

REAL = FIX_SCHEDULE


def test_real_schedule_has_26_weeks():
    weeks = load_schedule(REAL)
    assert [w.number for w in weeks] == list(range(1, 27))
    assert weeks[0].start == date(2026, 11, 30) and weeks[25].start == date(2027, 5, 24)
    assert weeks[0].topic == "Linear algebra intuition (I)"
    assert weeks[0].section.startswith("Weeks 1–4")
    assert all(w.status is Status.NOT_STARTED for w in weeks)


def test_escaped_pipe_stays_in_cell():
    w4 = load_schedule(REAL)[3]
    assert "E[Y|X]" in w4.exercise
    assert w4.side_project == "First public article: why sample means look normal"


def test_section_with_reading_header_parses():  # weeks 14–26 use "Reading", not "Reading and videos"
    w14 = load_schedule(REAL)[13]
    assert (w14.reading, w14.side_project) == ("Ch. 1–3", "Tidy up the gallery home page")


@pytest.mark.parametrize(
    "raw,expected",
    [
        ("Done", Status.DONE),
        ("完成", Status.DONE),  # Chinese values are still accepted
        ("in-progress", Status.IN_PROGRESS),
        ("done", Status.DONE),
        ("In progress", Status.IN_PROGRESS),
        (" 略過 ", Status.SKIPPED),
        ("NOT STARTED", Status.NOT_STARTED),
    ],
)
def test_status_synonyms(raw, expected):
    assert Status.parse(raw) is expected


def test_unknown_status_names_the_week():
    text = REAL.read_text(encoding="utf-8").replace("| Not started |", "| Not strated |", 1)
    with pytest.raises(ScheduleError, match=r"week 1\b.*Not strated"):
        parse_schedule(text)


def test_set_status_changes_exactly_one_line():
    text = REAL.read_text(encoding="utf-8")
    new = set_status(text, 4, Status.DONE)
    old_l, new_l = text.splitlines(keepends=True), new.splitlines(keepends=True)
    changed = [b for a, b in zip(old_l, new_l) if a != b]
    assert len(old_l) == len(new_l) and len(changed) == 1
    assert changed[0].rstrip().endswith("| Done |") and "E[Y\\|X]" in changed[0]
    assert parse_schedule(new)[3].status is Status.DONE


def test_set_status_preserves_crlf():
    text = REAL.read_text(encoding="utf-8").replace("\n", "\r\n")
    assert set_status(text, 1, Status.IN_PROGRESS).count("\r\n") == text.count("\r\n")


def test_set_status_unknown_week():
    with pytest.raises(ScheduleError, match="week 99"):
        set_status(REAL.read_text(encoding="utf-8"), 99, Status.DONE)


def test_chinese_row_with_full_width_parenthesis_still_parses():
    text = "Start 2026-11-30\n\n| 1（11/30） | 主題 | a | b | c | 完成 |\n"
    assert parse_schedule(text)[0].status is Status.DONE
