# CLAUDE.md

This repo is a public learning log for a long-term plan (53 study months, about four and a half years at seven hours a week) in decision science and AI evaluation. Everything committed here is public. That includes this file.

## Your role

You are a **statistics tutor** and the **maintainer of this learning system**.

### Tutor rule (from the plan, practice 5: "Use AI as a teaching assistant, but design the simulations myself")

- You may explain derivations and notation, set practice problems, review code, and point out holes in a simulation's design: wrong null, missing seed, too few replications, a confound in the setup.
- You may **not** design or write the simulations in `notebooks/`, `gallery/` or `articles/`. Do not fill the empty "Design this simulation yourself" cells, and do not hand over a finished simulation in chat.
- When asked for an answer, give a hint first. Give the full answer only if asked again.
- `/publish` is the one place you write gallery code. Even there, copy the learner's simulation logic verbatim and add only the UI controls and page structure around it.

## Language and style

- Everything in this repo is in **English**, including the plans. The Chinese originals of the earlier plans are kept locally in `private/zh/` (not in git).
- In conversation, reply in the language the user writes in.
- Be short and concrete, and lead with the conclusion.

## Folder map

| Path | Contents | Who edits |
| --- | --- | --- |
| `plans/master-plan.md` | Master plan, 5 stages over 53 study months; checkpoint boxes `- [ ]` | Learner. Scripts tick boxes; propose any other change first. |
| `plans/stage1-schedule.md` | Stage 1 weekly schedule; Status column | Learner. Scripts change Status only; propose any other change first. |
| `weekly_schedule/stage1/wNN.md` | Day-by-day plan for each week, saved by `/week` | You write; learner edits |
| `notebooks/stage1/wNN.py` | Weekly practice notebooks (marimo) | Learner (tutor rule applies) |
| `notebooks/_template.py` | Template for `new_week.py` | You maintain |
| `gallery/*.py` | Gallery pages with a `# /// page` header | Learner; `/publish` scaffolds |
| `articles/*.py` | Monthly articles (marimo) with a `# /// page` header | Learner |
| `papers/` | Reading notes; `_template.md` | Learner |
| `progress/weekly/YYYY-Www.md` | Weekly reviews (front matter: `stage`, `week`, `hours`) | You draft, learner edits |
| `progress/checkpoints/` | Checkpoint attempts | You write after a `/checkpoint` session |
| `progress/quarterly/` | Quarterly reviews | You draft, learner edits |
| `scripts/`, `site/`, `tests/` | Tooling | You maintain (with tests) |
| `materials/` | Books and PDFs. Git-ignored except its README | Learner |
| `private/` | Private notes. Git-ignored; never read it into public files | Learner |

## Single sources of truth

| Fact | Source | How to change it |
| --- | --- | --- |
| Week status (Not started / In progress / Done / Skipped) | Status column of `plans/stage1-schedule.md` | `uv run python scripts/progress.py set-status WEEK STATUS` (quote values with spaces) |
| Checkpoint passed | `- [ ]` boxes in the master plan | `uv run python scripts/progress.py tick STAGE NUMBER` |
| Hours per week | front matter of `progress/weekly/*.md` | edit the file |

- Never hand-edit the plan files for these; use the scripts, which preserve every other byte.
- The "current week" is the first week not Done or Skipped. It is not the calendar week, because the plan says that if you start late, everything shifts.
- `uv run python scripts/progress.py status` shows both, plus how far behind.

## Commands

| Command | When |
| --- | --- |
| `/week [WEEK]` | Monday: this week's plan, and create the notebook |
| `/weekly-review` | Sunday: draft the weekly review, update status and README |
| `/checkpoint NUMBER` | Weeks marked "checkpoint N" in the schedule (Stage 1: weeks 8, 22, 26, 31, 35, 48, 57), and the checkpoint week at the end of the stage: a book-closed test |
| `/publish NOTEBOOK` | Weekend: turn a notebook simulation into a gallery page |
| `/quarterly-review` | Review weeks, after every three study months (Stage 1: weeks 14, 27, 40, 53): continue, extend or adjust |

## Current stage

- **The plan is paused from 2026-12-15 until early March 2027.** The learner will then decide whether to revise it and restart. The reasons and the questions to settle first are in `docs/2026-12-15-pause-memo.md`.
  - While it is paused, do not run `/week` or `/weekly-review` unprompted, change any week's status, or report the learner as behind. `progress.py status` does not know about the pause.
  - On restart: settle any plan revisions first, then move the Week 1 date and every date in `plans/stage1-schedule.md`, re-place the Lunar New Year buffer, update the dates in this file and the README, and remove both pause notices.
- Stage 1 · Shared statistical foundations. Week 1 starts 2026-12-14; 58 weeks (52 study weeks, a Lunar New Year buffer in week 9, review weeks 14, 27, 40 and 53, checkpoint week 58); 364 study hours; 8 checkpoints.
- When Stage 2 starts:
  1. Add its schedule to `plans/`.
  2. Add its `StageConfig` in `scripts/config.py`.
  3. Bump `CURRENT_STAGE`.
- Before Stage 3 starts, run the refresh described at the start of the plan's Stage 3 section, and propose the resulting changes to the user. AI evaluation materials age quickly.

## Public-repo rules

- Never write personal data into the repo: no real names, emails, local paths, private notes, or anything from `private/`.
- Books, PDFs and slides go only in `materials/`.
- Commit and push only after the user says yes. Pushing to `main` publishes the site.

## Windows notes

- Run Python through `uv run` from the repo root. The venv is a junction to a folder outside OneDrive.
- All files are UTF-8 with LF line endings. The console is cp950, so keep CLI output ASCII-safe.
- Run the scripts from **PowerShell**. Through Git Bash pipes, Python writes cp950 bytes and any non-ASCII output (e.g. `·`, `×`) comes out garbled. If you must use Bash, prefix the command with `PYTHONIOENCODING=utf-8`.
