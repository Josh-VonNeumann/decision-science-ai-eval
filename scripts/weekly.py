"""Read the front matter (stage, week, hours) of weekly reviews in progress/weekly/."""

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class WeeklyEntry:
    path: Path
    stage: int
    week: int | None
    hours: float
    warnings: tuple[str, ...]


def _front_matter(text: str) -> dict[str, str] | None:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    fields: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            return fields
        key, sep, value = line.partition(":")
        if sep:
            fields[key.strip()] = value.strip()
    return None


def _read_one(path: Path) -> WeeklyEntry:
    try:
        text = path.read_text(encoding="utf-8-sig")  # -sig: PowerShell 5.1 writes a BOM
    except UnicodeDecodeError:
        return WeeklyEntry(path, 1, None, 0.0, (f"{path.name}: not UTF-8; hours not counted",))
    fields = _front_matter(text)
    if fields is None:
        return WeeklyEntry(path, 1, None, 0.0, (f"{path.name}: no front matter; hours not counted",))
    warnings: list[str] = []

    def number(key: str, cast, default):
        raw = fields.get(key, "")
        if raw == "":
            if key == "hours":
                warnings.append(f"{path.name}: missing hours; counted as 0")
            return default
        try:
            return cast(raw)
        except ValueError:
            warnings.append(f"{path.name}: {key} '{raw}' is not a number; ignored")
            return default

    stage = number("stage", int, 1)
    week = number("week", int, None)
    hours = number("hours", float, 0.0)
    return WeeklyEntry(path, stage, week, hours, tuple(warnings))


def read_weekly(directory: Path) -> list[WeeklyEntry]:
    if not directory.is_dir():
        return []
    return [_read_one(p) for p in sorted(directory.glob("*.md")) if not p.name.startswith("_")]
