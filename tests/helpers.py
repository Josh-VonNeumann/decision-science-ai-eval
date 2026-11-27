"""Shared test helpers. Import as `from helpers import ...`."""

import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def copy_repo_bits(tmp_path: Path) -> Path:
    """Copy plans/ (and the notebook template, if present) into a temp repo root."""
    root = tmp_path / "repo"
    shutil.copytree(ROOT / "plans", root / "plans")
    template = ROOT / "notebooks" / "_template.py"
    if template.exists():
        (root / "notebooks").mkdir(parents=True, exist_ok=True)
        shutil.copy2(template, root / "notebooks" / "_template.py")
    return root


def real_weeks(done=(), skipped=()):
    """The real Stage 1 schedule with the given weeks marked DONE / SKIPPED."""
    from schedule import Status, parse_schedule, set_status

    text = (ROOT / "plans" / "階段一課表.md").read_text(encoding="utf-8")
    for n in done:
        text = set_status(text, n, Status.DONE)
    for n in skipped:
        text = set_status(text, n, Status.SKIPPED)
    return parse_schedule(text)


def summary_fixture():
    """A Summary for 2026-12-21 with nothing done, no checkpoints, no hours."""
    from datetime import date

    from config import stage_config
    from progress import summarize

    return summarize(real_weeks(), [], [], stage_config(1), date(2026, 12, 21))
