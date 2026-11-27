"""Parse and tick the checkpoint boxes (`- [ ]`) under each `## Stage N` heading of the master plan.

The original Chinese headings (`## 階段一` ...) are still recognised."""

import re
from dataclasses import dataclass

_STAGE = re.compile(r"^## (?:Stage (\d+)|階段([一二三四五六七八九]))")
_BOX = re.compile(r"^(\s*- \[)([ xX])(\] )(.*?)\s*$")
_NUMERALS = "一二三四五六七八九"


@dataclass(frozen=True)
class Checkpoint:
    stage: int
    number: int
    text: str
    done: bool


def _scan(lines: list[str]):
    """Yield (line index, Checkpoint) for every checkbox inside a stage section."""
    stage = None
    counts: dict[int, int] = {}
    for i, line in enumerate(lines):
        if line.startswith("## "):
            m = _STAGE.match(line)
            if not m:
                stage = None
            elif m.group(1):
                stage = int(m.group(1))
            else:
                stage = _NUMERALS.index(m.group(2)) + 1
            continue
        if stage is None:
            continue
        m = _BOX.match(line.rstrip("\r\n"))
        if m:
            counts[stage] = counts.get(stage, 0) + 1
            yield i, Checkpoint(stage, counts[stage], m.group(4), m.group(2) in "xX")


def parse_checkpoints(text: str) -> dict[int, list[Checkpoint]]:
    result: dict[int, list[Checkpoint]] = {}
    for _, cp in _scan(text.splitlines()):
        result.setdefault(cp.stage, []).append(cp)
    return result


def tick(text: str, stage: int, number: int) -> str:
    lines = text.splitlines(keepends=True)
    for i, cp in _scan(lines):
        if cp.stage == stage and cp.number == number:
            body = lines[i].rstrip("\r\n")
            m = _BOX.match(body)
            lines[i] = body[: m.start(2)] + "x" + body[m.end(2):] + lines[i][len(body):]
            return "".join(lines)
    raise KeyError(f"stage {stage} has no checkpoint {number}")
