"""Create this week's practice notebook from notebooks/_template.py. Never overwrites.

Usage (from the repo root):
    uv run python scripts/new_week.py          # current progress week
    uv run python scripts/new_week.py 3        # a specific week
"""

import sys
from pathlib import Path

from config import CURRENT_STAGE, ROOT, stage_config
from schedule import ScheduleError, Week, load_schedule
from textio import read_exact, write_exact


def _safe(text: str) -> str:
    """Make cell text safe inside the template's r\"\"\"...\"\"\" markdown strings."""
    text = text.replace('"""', "'''")
    return text + " " if text.endswith("\\") else text


def render_notebook(template: str, week: Week, stage: int) -> str:
    values = {
        "WEEK": str(week.number),
        "STAGE": str(stage),
        "START": week.start.isoformat(),
        "TOPIC": _safe(week.topic),
        "READING": _safe(week.reading),
        "EXERCISE": _safe(week.exercise),
        "SIDE_PROJECT": _safe(week.side_project),
    }
    for key, value in values.items():
        template = template.replace("{{" + key + "}}", value)
    return template


def create_week_notebook(week_number: int, stage: int = CURRENT_STAGE, root: Path | None = None) -> tuple[Path, bool]:
    root = root or ROOT
    config = stage_config(stage, root)
    week = next((w for w in load_schedule(config.schedule) if w.number == week_number), None)
    if week is None:
        raise ScheduleError(f"week {week_number} is not in {config.schedule.name}")
    path = config.notebooks / f"w{week_number:02d}.py"
    if path.exists():
        return path, False
    template = read_exact(root / "notebooks" / "_template.py")
    path.parent.mkdir(parents=True, exist_ok=True)
    write_exact(path, render_notebook(template, week, stage))
    return path, True


def main(argv: list[str]) -> int:
    try:
        if argv:
            week_number = int(argv[0])
        else:
            from progress import summarize_repo

            week_number = summarize_repo().current_week
            if week_number is None:
                print("Every week of this stage is done; pass a week number.", file=sys.stderr)
                return 1
        path, created = create_week_notebook(week_number)
    except (ScheduleError, ValueError) as e:
        print(e, file=sys.stderr)
        return 1
    rel = path.relative_to(ROOT).as_posix()
    print(f"{'Created' if created else 'Exists'} {rel}")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(errors="replace")
    sys.stderr.reconfigure(errors="replace")
    sys.exit(main(sys.argv[1:]))
