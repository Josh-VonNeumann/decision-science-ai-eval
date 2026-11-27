"""Progress summary for the current stage, the README progress block, and plan-file updates.

Usage (from the repo root):
    uv run python scripts/progress.py status [--today YYYY-MM-DD]
    uv run python scripts/progress.py readme [--today YYYY-MM-DD]
    uv run python scripts/progress.py set-status WEEK STATUS     # e.g. set-status 3 done
    uv run python scripts/progress.py tick STAGE NUMBER          # e.g. tick 1 2
"""

import argparse
import re
import sys
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from checkpoints import Checkpoint, parse_checkpoints, tick
from config import CURRENT_STAGE, ROOT, StageConfig, plan_file, readme_file, stage_config, weekly_dir
from schedule import ScheduleError, Status, Week, load_schedule, parse_schedule, set_status
from textio import read_exact, write_exact
from weekly import WeeklyEntry, read_weekly

_FINISHED = (Status.DONE, Status.SKIPPED)
_README_BLOCK = re.compile(r"(<!-- progress:start -->\r?\n)(?:.*?\n)?(<!-- progress:end -->)", re.DOTALL)


@dataclass(frozen=True)
class Summary:
    stage: int
    stage_name: str
    week1_start: date
    current_week: int | None
    calendar_week: int
    weeks_behind: int
    done_weeks: int
    total_weeks: int
    hours: float
    hours_target: int
    checkpoints_passed: int
    checkpoints_total: int
    today: date
    warnings: tuple[str, ...] = ()


def summarize(
    weeks: list[Week],
    checkpoints: list[Checkpoint],
    weekly: list[WeeklyEntry],
    stage: StageConfig,
    today: date,
) -> Summary:
    total = len(weeks)
    week1 = weeks[0].start
    current = next((w.number for w in weeks if w.status not in _FINISHED), None)
    calendar = 0 if today < week1 else min(total, (today - week1).days // 7 + 1)
    mine = [e for e in weekly if e.stage == stage.number]
    return Summary(
        stage=stage.number,
        stage_name=stage.name,
        week1_start=week1,
        current_week=current,
        calendar_week=calendar,
        weeks_behind=0 if current is None else max(0, calendar - current),
        done_weeks=sum(w.status in _FINISHED for w in weeks),
        total_weeks=total,
        hours=sum(e.hours for e in mine),
        hours_target=stage.hours_target,
        checkpoints_passed=sum(c.done for c in checkpoints),
        checkpoints_total=len(checkpoints),
        today=today,
        warnings=tuple(w for e in weekly for w in e.warnings),
    )


def summarize_repo(today: date | None = None, root: Path | None = None) -> Summary:
    root = root or ROOT
    stage = stage_config(CURRENT_STAGE, root)
    checkpoints = parse_checkpoints(plan_file(root).read_text(encoding="utf-8")).get(stage.number, [])
    return summarize(
        load_schedule(stage.schedule),
        checkpoints,
        read_weekly(weekly_dir(root)),
        stage,
        today or date.today(),
    )


def headline(s: Summary) -> str:
    if s.today < s.week1_start:
        return f"Starts {s.week1_start.isoformat()}."
    if s.current_week is None:
        return "Stage complete."
    line = f"Week {s.current_week} of {s.total_weeks}"
    if s.weeks_behind:
        line += f" (calendar week {s.calendar_week}, {s.weeks_behind} behind)"
    return line


def render_markdown(s: Summary) -> str:
    return "\n".join(
        [
            f"**{s.stage_name}** — {headline(s)}",
            "",
            "| Weeks done | Hours | Checkpoints |",
            "| --- | --- | --- |",
            f"| {s.done_weeks} / {s.total_weeks} | {s.hours:g} / {s.hours_target} "
            f"| {s.checkpoints_passed} / {s.checkpoints_total} |",
            "",
            f"_Updated {s.today.isoformat()}_",
        ]
    )


def render_status(s: Summary) -> str:
    filled = round(10 * s.done_weeks / s.total_weeks) if s.total_weeks else 0
    lines = [
        s.stage_name,
        f"Now:          {headline(s)}",
        f"Calendar:     week {s.calendar_week} of {s.total_weeks}",
        f"Weeks done:   {s.done_weeks} / {s.total_weeks}  [{'#' * filled}{'.' * (10 - filled)}]",
        f"Hours:        {s.hours:g} / {s.hours_target}",
        f"Checkpoints:  {s.checkpoints_passed} / {s.checkpoints_total}",
    ]
    lines += [f"Warning: {w}" for w in s.warnings]
    return "\n".join(lines)


def update_readme(readme: str, block: str) -> str:
    """Replace the text between the progress markers, keeping the README's line endings (LF or CRLF)."""
    m = _README_BLOCK.search(readme)
    if not m:
        raise ValueError("README is missing progress markers")
    eol = "\r\n" if m.group(1).endswith("\r\n") else "\n"
    body = eol.join(block.split("\n")) + eol
    return readme[: m.start()] + m.group(1) + body + m.group(2) + readme[m.end():]


def _parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="progress.py", description="Learning progress for the current stage.")
    sub = p.add_subparsers(dest="cmd", required=True)
    for name in ("status", "readme"):
        sp = sub.add_parser(name)
        sp.add_argument("--today", type=date.fromisoformat, default=None)
    sp = sub.add_parser("set-status")
    sp.add_argument("week", type=int)
    sp.add_argument("status")
    sp = sub.add_parser("tick")
    sp.add_argument("stage", type=int)
    sp.add_argument("number", type=int)
    return p


def main(argv: list[str], root: Path | None = None) -> int:
    root = root or ROOT
    args = _parser().parse_args(argv)
    try:
        if args.cmd == "status":
            print(render_status(summarize_repo(args.today, root)))
        elif args.cmd == "readme":
            path = readme_file(root)
            summary = summarize_repo(args.today, root)
            write_exact(path, update_readme(read_exact(path), render_markdown(summary)))
            print("README progress updated")
            for warning in summary.warnings:
                print(f"Warning: {warning}", file=sys.stderr)
        elif args.cmd == "set-status":
            path = stage_config(CURRENT_STAGE, root).schedule
            new = set_status(read_exact(path), args.week, Status.parse(args.status))
            parse_schedule(new)
            write_exact(path, new)
            print(f"Week {args.week} -> {Status.parse(args.status).value}")
        elif args.cmd == "tick":
            path = plan_file(root)
            new = tick(read_exact(path), args.stage, args.number)
            parse_checkpoints(new)
            write_exact(path, new)
            print(f"Stage {args.stage} checkpoint {args.number} ticked")
    except KeyError as e:
        print(e.args[0] if e.args else str(e), file=sys.stderr)
        return 1
    except (ScheduleError, ValueError, OSError) as e:
        print(e, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(errors="replace")
    sys.stderr.reconfigure(errors="replace")
    sys.exit(main(sys.argv[1:]))
