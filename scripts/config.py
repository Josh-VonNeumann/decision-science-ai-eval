"""Paths and per-stage settings. Every path function takes `root` so tests can use a temp copy."""

from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CURRENT_STAGE = 1


@dataclass(frozen=True)
class StageConfig:
    number: int
    name: str
    schedule: Path
    notebooks: Path
    hours_target: int


def stage_config(stage: int = CURRENT_STAGE, root: Path = ROOT) -> StageConfig:
    if stage == 1:
        return StageConfig(
            number=1,
            name="Stage 1 · Rebuilding statistical inference",
            schedule=root / "plans" / "stage1-schedule.md",
            notebooks=root / "notebooks" / "stage1",
            hours_target=180,
        )
    raise KeyError(f"stage {stage} has no schedule yet; add it to scripts/config.py")


def plan_file(root: Path = ROOT) -> Path:
    return root / "plans" / "master-plan.md"


def weekly_dir(root: Path = ROOT) -> Path:
    return root / "progress" / "weekly"


def readme_file(root: Path = ROOT) -> Path:
    return root / "README.md"
