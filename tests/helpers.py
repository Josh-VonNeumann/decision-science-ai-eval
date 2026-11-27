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
