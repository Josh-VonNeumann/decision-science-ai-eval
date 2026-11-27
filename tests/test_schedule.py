from datetime import date

import pytest

from helpers import ROOT
from schedule import ScheduleError, Status, load_schedule, parse_schedule, set_status

REAL = ROOT / "plans" / "階段一課表.md"


def test_real_schedule_has_26_weeks():
    weeks = load_schedule(REAL)
    assert [w.number for w in weeks] == list(range(1, 27))
    assert weeks[0].start == date(2026, 11, 30) and weeks[25].start == date(2027, 5, 24)
    assert weeks[0].topic == "線性代數直觀（上）"
    assert weeks[0].section.startswith("第 1–4 週")
    assert all(w.status is Status.NOT_STARTED for w in weeks)


def test_escaped_pipe_stays_in_cell():
    w4 = load_schedule(REAL)[3]
    assert "E[Y|X]" in w4.exercise
    assert w4.side_project == "第一篇公開文章：樣本平均數為什麼會接近常態"


def test_section_with_reading_header_parses():  # weeks 14–26 use 「閱讀」 not 「閱讀與影片」
    w14 = load_schedule(REAL)[13]
    assert (w14.reading, w14.side_project) == ("第 1–3 章", "整理圖鑑首頁")


@pytest.mark.parametrize(
    "raw,expected",
    [
        ("完成", Status.DONE),
        ("done", Status.DONE),
        ("In progress", Status.IN_PROGRESS),
        (" 略過 ", Status.SKIPPED),
        ("NOT STARTED", Status.NOT_STARTED),
    ],
)
def test_status_synonyms(raw, expected):
    assert Status.parse(raw) is expected


def test_unknown_status_names_the_week():
    text = REAL.read_text(encoding="utf-8").replace("| 未開始 |", "| 完程 |", 1)
    with pytest.raises(ScheduleError, match=r"week 1\b.*完程"):
        parse_schedule(text)


def test_set_status_changes_exactly_one_line():
    text = REAL.read_text(encoding="utf-8")
    new = set_status(text, 4, Status.DONE)
    old_l, new_l = text.splitlines(keepends=True), new.splitlines(keepends=True)
    changed = [b for a, b in zip(old_l, new_l) if a != b]
    assert len(old_l) == len(new_l) and len(changed) == 1
    assert changed[0].rstrip().endswith("| 完成 |") and "E[Y\\|X]" in changed[0]
    assert parse_schedule(new)[3].status is Status.DONE


def test_set_status_preserves_crlf():
    text = REAL.read_text(encoding="utf-8").replace("\n", "\r\n")
    assert set_status(text, 1, Status.IN_PROGRESS).count("\r\n") == text.count("\r\n")


def test_set_status_unknown_week():
    with pytest.raises(ScheduleError, match="week 99"):
        set_status(REAL.read_text(encoding="utf-8"), 99, Status.DONE)
