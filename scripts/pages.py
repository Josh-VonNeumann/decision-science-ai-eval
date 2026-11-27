"""Read the `# /// page` TOML header that gallery pages and articles carry.

Example header (top of a marimo notebook):

    # /// page
    # title = "Central Limit Theorem"
    # summary = "Pick a population and a sample size; watch sample means turn normal."
    # week = 3
    # tags = ["probability"]
    # draft = false          # drafts are built but not listed on the index
    # interactive = false    # articles only: true exports as WASM instead of static HTML
    # date = "2026-12-20"    # articles only
    # ///
"""

import datetime as dt
import re
import tomllib
from dataclasses import dataclass
from pathlib import Path

_BLOCK = re.compile(r"(?m)^# /// page[ \t]*\n((?:^#(?: .*)?\n)+?)^# ///[ \t]*$")


class PageMetaError(Exception):
    pass


@dataclass(frozen=True)
class PageMeta:
    path: Path
    slug: str
    title: str
    summary: str
    week: int | None = None
    date: str | None = None
    tags: tuple[str, ...] = ()
    draft: bool = False
    interactive: bool = False


def read_page_meta(path: Path) -> PageMeta | None:
    try:
        text = path.read_text(encoding="utf-8-sig")  # -sig: PowerShell 5.1 writes a BOM
    except UnicodeDecodeError:
        raise PageMetaError(f"{path.name}: not UTF-8; save it as UTF-8") from None
    m = _BLOCK.search(text)
    if not m:
        return None
    body = "\n".join(line[2:] if line.startswith("# ") else line[1:] for line in m.group(1).splitlines())
    try:
        data = tomllib.loads(body)
    except tomllib.TOMLDecodeError as e:
        raise PageMetaError(f"{path.name}: invalid page header: {e}") from None
    for key in ("title", "summary"):
        if not isinstance(data.get(key), str) or not data[key].strip():
            raise PageMetaError(f"{path.name}: page header needs a non-empty '{key}'")
    date = data.get("date")
    if isinstance(date, (dt.date, dt.datetime)):
        date = date.isoformat()
    try:
        return PageMeta(
            path=path,
            slug=path.stem,
            title=data["title"].strip(),
            summary=data["summary"].strip(),
            week=int(data["week"]) if data.get("week") is not None else None,
            date=str(date) if date is not None else None,
            tags=tuple(str(t) for t in data.get("tags", ())),
            draft=bool(data.get("draft", False)),
            interactive=bool(data.get("interactive", False)),
        )
    except (TypeError, ValueError) as e:
        raise PageMetaError(f"{path.name}: page header has a bad value: {e}") from None
