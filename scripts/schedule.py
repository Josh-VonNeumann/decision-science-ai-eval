"""Parse a weekly schedule (e.g. plans/階段一課表.md) and update its 狀態 column.

The schedule's markdown tables are the single source of truth for week status.
Week start dates come from the first YYYY-MM-DD in the file plus 7 days per week.
"""

import re
from dataclasses import dataclass
from datetime import date, timedelta
from enum import Enum
from pathlib import Path

_PIPE = re.compile(r"(?<!\\)\|")
_ROW = re.compile(r"^\s*(\d+)\s*[（(]")
_ISO_DATE = re.compile(r"(\d{4})-(\d{2})-(\d{2})")
_COLUMNS = 6  # week, topic, reading, exercise, side project, status


class ScheduleError(Exception):
    pass


class Status(str, Enum):
    NOT_STARTED = "未開始"
    IN_PROGRESS = "進行中"
    DONE = "完成"
    SKIPPED = "略過"

    @classmethod
    def parse(cls, raw: str) -> "Status":
        key = raw.strip().lower()
        for status, synonyms in _SYNONYMS.items():
            if key in synonyms:
                return status
        raise ValueError(f"Unknown status '{raw.strip()}' (use 未開始, 進行中, 完成 or 略過)")


_SYNONYMS = {
    Status.NOT_STARTED: {"未開始", "not started"},
    Status.IN_PROGRESS: {"進行中", "in progress"},
    Status.DONE: {"完成", "done"},
    Status.SKIPPED: {"略過", "skipped"},
}


@dataclass(frozen=True)
class Week:
    number: int
    start: date
    section: str
    topic: str
    reading: str
    exercise: str
    side_project: str
    status: Status


def _cells(line: str) -> list[str]:
    parts = _PIPE.split(line.strip())
    return [p.strip().replace("\\|", "|") for p in parts[1:-1]]


def _row_number(line: str) -> int | None:
    if not line.lstrip().startswith("|"):
        return None
    cells = _PIPE.split(line.strip())
    if len(cells) < 2:
        return None
    m = _ROW.match(cells[1])
    return int(m.group(1)) if m else None


def _week1_start(text: str) -> date:
    m = _ISO_DATE.search(text)
    if not m:
        raise ScheduleError("no YYYY-MM-DD start date found in the schedule")
    return date(int(m.group(1)), int(m.group(2)), int(m.group(3)))


def parse_schedule(text: str) -> list[Week]:
    week1 = _week1_start(text)
    section = ""
    weeks: list[Week] = []
    for line in text.splitlines():
        if line.startswith("## "):
            section = line[3:].strip()
            continue
        number = _row_number(line)
        if number is None:
            continue
        cells = _cells(line)
        if len(cells) != _COLUMNS:
            raise ScheduleError(f"week {number}: expected {_COLUMNS} columns, found {len(cells)}")
        try:
            status = Status.parse(cells[5])
        except ValueError as e:
            raise ScheduleError(f"week {number}: {e}") from None
        weeks.append(
            Week(
                number=number,
                start=week1 + timedelta(days=7 * (number - 1)),
                section=section,
                topic=cells[1],
                reading=cells[2],
                exercise=cells[3],
                side_project=cells[4],
                status=status,
            )
        )
    if not weeks:
        raise ScheduleError("no week rows found; each row's first cell must look like '1（11/30）' or '1 (11/30)'")
    return weeks


def load_schedule(path: Path) -> list[Week]:
    return parse_schedule(path.read_text(encoding="utf-8"))


def set_status(text: str, week: int, status: Status) -> str:
    """Return `text` with only the status cell of `week` replaced."""
    lines = text.splitlines(keepends=True)
    for i, line in enumerate(lines):
        if _row_number(line) != week:
            continue
        body = line.rstrip("\r\n")
        ending = line[len(body):]
        pipes = [m.start() for m in _PIPE.finditer(body)]
        prev, last = pipes[-2], pipes[-1]
        lines[i] = f"{body[:prev + 1]} {status.value} {body[last:]}{ending}"
        return "".join(lines)
    raise ScheduleError(f"week {week} not found in the schedule")
