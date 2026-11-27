# Decision Science × AI Evaluation Learning System — Implementation Plan

> **Historical record.** This is the plan as it was executed on 2026-11-27. Afterwards the plans were translated to English:
> - `plans/統計與量化分析學習計畫.md` became `plans/master-plan.md`.
> - `plans/階段一課表.md` became `plans/stage1-schedule.md`.
> - Status values changed from 未開始 / 進行中 / 完成 / 略過 to Not started / In progress / Done / Skipped. The scripts still accept the old values.
>
> The Chinese file names and values below refer to that original version.

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Turn this OneDrive folder into a public GitHub repo that stores study materials, tracks progress against the 26-week Stage 1 schedule, scaffolds weekly marimo practice notebooks, and auto-publishes a "Statistical Intuition Gallery" site to GitHub Pages.

**Architecture:** Plain Python scripts in `scripts/` (stdlib only, plus marimo for export) read the two Chinese plan files as the single source of truth for week status and checkpoints; weekly reviews add hours. Gallery pages and articles are marimo notebooks carrying a `# /// page` TOML header; `build_site.py` exports them (gallery: single-file WASM; articles: static HTML) and renders a static index. Claude Code skills in `.claude/skills/` wrap the scripts for the weekly routine.

**Tech Stack:** Python 3.12, uv 0.12, marimo 0.25.x, NumPy/SciPy/pandas/matplotlib/Altair, pytest, GitHub Actions (checkout@v7, setup-uv@v10, configure-pages@v6, upload-pages-artifact@v5, deploy-pages@v5).

**Spec:** `docs/design/2026-11-27-learning-system-design.md` (Traditional Chinese; approved 2026-11-27).

## Global Constraints

- Repo root is this folder (`OneDrive/文件/My Learning/Decision Science and AI Evaluation`). Committed files never contain absolute local paths or the Windows user name. GitHub repo `Josh-VonNeumann/decision-science-ai-eval`, **public**; site `https://josh-vonneumann.github.io/decision-science-ai-eval/`.
- Commit identity is set **locally only**: `user.name "Josh-VonNeumann"`, `user.email "141123041+Josh-VonNeumann@users.noreply.github.com"`. Never touch global git config. Commit messages end with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.
- Nothing is pushed until Task 7. No PDFs, nothing from `materials/` (except `materials/README.md`) or `private/` may ever be committed.
- All new files are written in English. The two existing plan files keep their Chinese names and content; scripts may change only the 狀態 cells of `plans/階段一課表.md` and the `- [ ]` boxes of `plans/統計與量化分析學習計畫.md`.
- Windows locale is cp950: every `open()`/`read_text()`/`write_text()` passes `encoding="utf-8"`; every CLI calls `sys.stdout.reconfigure(errors="replace")` at startup and uses ASCII-only decoration (e.g. `[###.......]`, not `▓`).
- Scripts run from the repo root as `uv run python scripts/<name>.py`; modules in `scripts/` import each other as siblings; pytest has `pythonpath = ["scripts"]`.
- Status values: `未開始`, `進行中`, `完成`, `略過`; also accepted case-insensitively: `Not started`, `In progress`, `Done`, `Skipped`. Writing always uses the Chinese value.
- Stage 1: 26 weeks, week 1 starts **2026-11-30** (ISO 2026-W49), hours target **180**, 4 checkpoints. Week start dates are computed from the first `YYYY-MM-DD` in the schedule file plus 7 days per week; the `（M/D）` in each row is ignored.
- Gallery/article file names are lowercase-hyphen English slugs; files whose names start with `_` are templates and are never exported or listed.
- Tutor rule: the implementer writes **no simulation code** into notebook templates. The only exception is `gallery/demo.py`, a trivial draft page that exists to prove the pipeline.
- The Python venv lives outside OneDrive at `%LOCALAPPDATA%\venvs\decision-science-ai-eval`, reached through a `.venv` directory junction. Because it is a junction, `.gitignore` lists `.venv` **without** a trailing slash.

## Review Focus

1. **cp950 console:** running any CLI from a default Windows PowerShell must not raise `UnicodeEncodeError`/`UnicodeDecodeError`. The user would expect readable output. (Test in Task 3.)
2. **Hand-edited status typos:** the user types `完程` or `done` into a 狀態 cell. Synonyms should work, and an unknown value should fail with a message naming the week, not a traceback or a silent "not started". (Tests in Task 2.)
3. **Plan files must not be mangled:** `set-status` and `tick` change exactly one line. Escaped `\|`, LF/CRLF endings and every other byte must stay as they were. (Tests in Tasks 2 and 3.)
4. **Dates outside the stage:** today is 2026-11-27, before week 1. The summary should say "Starts 2026-11-30" and must not show negative weeks. After week 26 it should clamp at 26. (Tests in Task 3.)
5. **Messy weekly reviews:** the user edits a weekly file and writes `hours: ~6` or deletes the line. Counting should skip it with a warning naming the file, and the README should still update. (Tests in Task 3.)

## File Map

| File | Responsibility | Task |
| --- | --- | --- |
| `pyproject.toml`, `uv.lock`, `.gitignore`, `LICENSE`, `LICENSE-CONTENT`, `materials/README.md` | environment, ignore rules, licenses, materials index | 1 |
| `scripts/config.py` | paths, `CURRENT_STAGE`, per-stage config | 2 |
| `scripts/schedule.py` | parse schedule table, `Status`, `set_status` | 2 |
| `scripts/checkpoints.py` | parse and tick checkpoint boxes | 3 |
| `scripts/weekly.py` | read weekly-review front matter | 3 |
| `scripts/progress.py` | summary, README block, CLI (`status`, `readme`, `set-status`, `tick`) | 3 |
| `notebooks/_template.py`, `scripts/new_week.py` | weekly notebook scaffold | 4 |
| `scripts/pages.py`, `scripts/build_site.py`, `site/index.html`, `site/style.css`, `gallery/demo.py` | gallery/article metadata, export, index | 5 |
| `README.md`, `CLAUDE.md`, `papers/_template.md`, `progress/weekly/_template.md`, `.claude/skills/*/SKILL.md` | docs and Claude Code commands | 6 |
| `.github/workflows/pages.yml` | CI build + deploy | 7 |

**Spec deviations (deliberate):** `progress.py` has no `json` subcommand; `build_site.py` imports `summarize_repo()` directly instead. `progress.py` gains `set-status` and `tick` so that skills never hand-edit plan files. `progress/weekly/_template.md` is added so that weekly files share one shape.

---

### Task 1: Repository skeleton and environment

**Files:**
- Move: `統計與量化分析學習計畫.md`, `階段一課表.md` → `plans/`
- Create: `.gitignore`, `pyproject.toml`, `LICENSE` (MIT, "Copyright (c) 2026 Josh-VonNeumann", using the GitHub handle, not the real name), `LICENSE-CONTENT` (CC BY 4.0 notice covering `articles/`, `notebooks/`, `papers/`, `progress/`), `materials/README.md`, `.gitkeep` in `notebooks/stage1/`, `gallery/`, `articles/`, `papers/`, `progress/weekly/`, `progress/checkpoints/`, `progress/quarterly/`, `site/`, `tests/`; empty dir `private/`

**Interfaces:**
- Produces: a working `uv run` environment; a local git repo on `main` with the local identity from Global Constraints.

- [ ] **Step 1: Move the plan files and create directories**

PowerShell: `New-Item -ItemType Directory plans, notebooks\stage1, gallery, articles, papers, progress\weekly, progress\checkpoints, progress\quarterly, site, tests, scripts, materials, private` and then `Move-Item 統計與量化分析學習計畫.md, 階段一課表.md plans\`. The master plan's relative link `[階段一課表](階段一課表.md)` keeps working.

- [ ] **Step 2: Write `.gitignore`**

Entries: `.venv`, `_site/`, `__pycache__/`, `__marimo__/`, `.pytest_cache/`, `materials/*`, `!materials/README.md`, `private/`, `.claude/settings.local.json`, `~$*`, `.~lock.*#`, `Thumbs.db`, `.DS_Store`.

- [ ] **Step 3: Write `pyproject.toml`**

```toml
[project]
name = "decision-science-ai-eval"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = ["marimo>=0.25", "numpy", "scipy", "pandas", "matplotlib", "altair"]

[dependency-groups]
dev = ["pytest>=8"]
bayes = ["pymc", "arviz"]

[tool.uv]
package = false
default-groups = ["dev"]

[tool.pytest.ini_options]
pythonpath = ["scripts"]
testpaths = ["tests"]
```

- [ ] **Step 4: Create the venv outside OneDrive, junction it, sync**

```powershell
$venv = "$env:LOCALAPPDATA\venvs\decision-science-ai-eval"
uv venv $venv --python 3.12
New-Item -ItemType Junction -Path .venv -Target $venv
uv sync
```
The venv must be created **before** the junction. An empty junction target makes uv treat `.venv` as invalid.

- [ ] **Step 5: Verify the environment**

Run: `(Get-Item .venv).LinkType; uv run python -c "import marimo, numpy, scipy, pandas, matplotlib, altair; print('ok')"`
Expected: `Junction` then `ok`. Also `Test-Path "$env:LOCALAPPDATA\venvs\decision-science-ai-eval\Lib\site-packages\marimo"` → `True`.

- [ ] **Step 6: Write `materials/README.md`**

The first line explains that this folder is git-ignored except this file. Then a table of Stage 1 materials copied from `plans/階段一課表.md` §開始前的準備: *All of Statistics* (Wasserman), *Statistical Rethinking* 2e (McElreath), *Introduction to Probability* (Blitzstein & Hwang, free online), 3Blue1Brown, Seeing Theory, StatQuest, and the Rethinking PyMC port. Columns are Material | Used from | How to get it. Suggest subfolders `books/`, `papers/`, `slides/`.

- [ ] **Step 7: Initialise git and verify ignores**

```bash
git init -b main
git config --local user.name "Josh-VonNeumann"
git config --local user.email "141123041+Josh-VonNeumann@users.noreply.github.com"
echo test > materials/probe.pdf && echo test > private/probe.md
git status --porcelain --ignored
```
Expected: `materials/probe.pdf`, `private/` and `.venv` appear only as `!!` (ignored); `materials/README.md` appears as `??`. Then delete both probe files.

- [ ] **Step 8: Commit**

```bash
git add -A && git commit -m "chore: repo skeleton, uv environment, plans moved to plans/"
```

---

### Task 2: Schedule parser

**Files:**
- Create: `scripts/config.py`, `scripts/schedule.py`, `tests/helpers.py`
- Test: `tests/test_schedule.py`

**Interfaces:**
- Produces (`config.py`). Every path function takes `root` so that tests can point at a temporary copy:
  - `ROOT: Path` (the repo root) and `CURRENT_STAGE = 1`
  - `@dataclass(frozen=True) class StageConfig(number: int, name: str, schedule: Path, notebooks: Path, hours_target: int)`
  - `stage_config(stage: int = CURRENT_STAGE, root: Path = ROOT) -> StageConfig`. Stage 1 is `("Stage 1 · Rebuilding statistical inference", root/"plans"/"階段一課表.md", root/"notebooks"/"stage1", 180)`; any other stage raises `KeyError`.
  - `plan_file(root=ROOT) -> Path` (`root/"plans"/"統計與量化分析學習計畫.md"`), `weekly_dir(root=ROOT) -> Path` (`root/"progress"/"weekly"`), `readme_file(root=ROOT) -> Path`
- Produces (`tests/helpers.py`, imported as `from helpers import ...`; extended by later tasks):
  - `ROOT`
  - `copy_repo_bits(tmp_path) -> Path`: copies `plans/`, plus `notebooks/_template.py` if it exists, into `tmp_path/"repo"` and returns that root.
- Produces (`schedule.py`):
  - `class Status(str, Enum)` with `NOT_STARTED="未開始"`, `IN_PROGRESS="進行中"`, `DONE="完成"`, `SKIPPED="略過"`, and `@classmethod parse(raw: str) -> Status`, which raises `ValueError` on an unknown value.
  - `class ScheduleError(Exception)`
  - `@dataclass(frozen=True) class Week(number: int, start: date, section: str, topic: str, reading: str, exercise: str, side_project: str, status: Status)`
  - `parse_schedule(text: str) -> list[Week]`, `load_schedule(path: Path) -> list[Week]`
  - `set_status(text: str, week: int, status: Status) -> str`

- [ ] **Step 1: Write the failing tests**

```python
REAL = Path(__file__).resolve().parents[1] / "plans" / "階段一課表.md"

def test_real_schedule_has_26_weeks():
    weeks = load_schedule(REAL)
    assert [w.number for w in weeks] == list(range(1, 27))
    assert weeks[0].start == date(2026, 11, 30) and weeks[25].start == date(2027, 5, 24)
    assert weeks[0].topic == "線性代數直觀（上）"
    assert weeks[0].section.startswith("第 1–4 週")
    assert all(w.status is Status.NOT_STARTED for w in weeks)

def test_escaped_pipe_stays_in_cell():
    w4 = load_schedule(REAL)[3]
    assert "E[Y|X]" in w4.exercise
    assert w4.side_project == "第一篇公開文章：樣本平均數為什麼會接近常態"

def test_section_with_reading_header_parses():          # weeks 14–26 use 「閱讀」 not 「閱讀與影片」
    w14 = load_schedule(REAL)[13]
    assert (w14.reading, w14.side_project) == ("第 1–3 章", "整理圖鑑首頁")

@pytest.mark.parametrize("raw,expected", [("完成", Status.DONE), ("done", Status.DONE),
    ("In progress", Status.IN_PROGRESS), (" 略過 ", Status.SKIPPED), ("NOT STARTED", Status.NOT_STARTED)])
def test_status_synonyms(raw, expected):
    assert Status.parse(raw) is expected

def test_unknown_status_names_the_week():
    text = REAL.read_text(encoding="utf-8").replace("| 未開始 |", "| 完程 |", 1)
    with pytest.raises(ScheduleError, match=r"week 1\b.*完程"):
        parse_schedule(text)

def test_set_status_changes_exactly_one_line():
    text = REAL.read_text(encoding="utf-8")
    new = set_status(text, 4, Status.DONE)
    old_l, new_l = text.splitlines(keepends=True), new.splitlines(keepends=True)
    changed = [b for a, b in zip(old_l, new_l) if a != b]
    assert len(old_l) == len(new_l) and len(changed) == 1
    assert changed[0].rstrip().endswith("| 完成 |") and "E[Y\\|X]" in changed[0]
    assert parse_schedule(new)[3].status is Status.DONE

def test_set_status_preserves_crlf():
    text = REAL.read_text(encoding="utf-8").replace("\n", "\r\n")
    assert set_status(text, 1, Status.IN_PROGRESS).count("\r\n") == text.count("\r\n")

def test_set_status_unknown_week():
    with pytest.raises(ScheduleError, match="week 99"):
        set_status(REAL.read_text(encoding="utf-8"), 99, Status.DONE)
```

- [ ] **Step 2: Run the tests to verify they fail**

Run: `uv run pytest tests/test_schedule.py -v`
Expected: collection error (`ModuleNotFoundError: schedule`).

- [ ] **Step 3: Implement `config.py` and `schedule.py`**

- A row is a line starting with `|` whose first cell matches `^(\d+)（`.
- Split cells on unescaped pipes with `re.split(r"(?<!\\)\|", line)`, then unescape `\|` → `|` in the parsed values.
- Columns are positional: week, topic, reading, exercise, side project, status.
- `section` is the text of the nearest preceding `## ` heading.
- `set_status` rewrites only the status cell of the matching line. It keeps that cell's surrounding single spaces and leaves every other character, including line endings, unchanged. Work on `text.splitlines(keepends=True)`.

- [ ] **Step 4: Run the tests to verify they pass**

Run: `uv run pytest tests/test_schedule.py -v`
Expected: all PASS.

- [ ] **Step 5: Commit**

```bash
git add scripts/config.py scripts/schedule.py tests/helpers.py tests/test_schedule.py
git commit -m "feat: parse the Stage 1 schedule and update week status"
```

---

### Task 3: Checkpoints, weekly hours, progress summary and CLI

**Files:**
- Create: `scripts/checkpoints.py`, `scripts/weekly.py`, `scripts/progress.py`
- Test: `tests/test_checkpoints.py`, `tests/test_weekly.py`, `tests/test_progress.py`

**Interfaces:**
- Consumes: `config.stage_config`, `config.plan_file`, `config.weekly_dir`, `config.readme_file`, `schedule.parse_schedule`, `schedule.set_status`, `schedule.Status`, `schedule.Week`, `helpers.copy_repo_bits`.
- Produces (`tests/helpers.py` additions):
  - `real_weeks(done=(), skipped=()) -> list[Week]`: the real schedule with those weeks set to `DONE`/`SKIPPED` via `set_status`
  - `summary_fixture() -> Summary`: `summarize(real_weeks(), [], [], stage_config(1), date(2026, 12, 21))`
- Produces (`checkpoints.py`):
  - `@dataclass(frozen=True) class Checkpoint(stage: int, number: int, text: str, done: bool)`, where `number` is 1-based within its stage
  - `parse_checkpoints(text: str) -> dict[int, list[Checkpoint]]`
  - `tick(text: str, stage: int, number: int) -> str`, which raises `KeyError` for an unknown stage or number
  - Stages come from `## 階段一/二/三/四` headings. Boxes are `- [ ]`, `- [x]` or `- [X]` lines inside the section.
- Produces (`weekly.py`):
  - `@dataclass(frozen=True) class WeeklyEntry(path: Path, stage: int, week: int | None, hours: float, warnings: tuple[str, ...])`
  - `read_weekly(directory: Path) -> list[WeeklyEntry]`, which skips `_*.md`, returns `[]` for a missing directory, and reads front matter with keys `stage` (default 1), `week`, `hours`.
- Produces (`progress.py`):
  - `@dataclass(frozen=True) class Summary(stage: int, stage_name: str, week1_start: date, current_week: int | None, calendar_week: int, weeks_behind: int, done_weeks: int, total_weeks: int, hours: float, hours_target: int, checkpoints_passed: int, checkpoints_total: int, today: date)`
  - `summarize(weeks: list[Week], checkpoints: list[Checkpoint], weekly: list[WeeklyEntry], stage: StageConfig, today: date) -> Summary`, where `checkpoints` is that stage's list only
  - `summarize_repo(today: date | None = None, root: Path | None = None) -> Summary`
  - `render_markdown(s: Summary) -> str`
  - `update_readme(readme: str, block: str) -> str`, which raises `ValueError("README is missing progress markers")`
  - `main(argv: list[str], root: Path | None = None) -> int`, behind `if __name__ == "__main__": sys.exit(main(sys.argv[1:]))`
  - CLI: `progress.py status|readme [--today YYYY-MM-DD]`, `progress.py set-status WEEK STATUS`, `progress.py tick STAGE NUMBER`. Return 1 and print a one-line message to stderr on any `ScheduleError`/`KeyError`/`ValueError`; an unknown status prints `Unknown status '<raw>'`.
- Summary rules:
  - `current_week` is the first week whose status is not `DONE`/`SKIPPED` (`None` when all are).
  - `calendar_week` is 0 before week 1; otherwise `min(total, (today - week1_start).days // 7 + 1)`.
  - `weeks_behind = max(0, calendar_week - current_week)`, or 0 when `current_week is None`.
  - `done_weeks` counts both `DONE` and `SKIPPED`.
  - `hours` sums the entries whose stage matches.

- [ ] **Step 1: Write the failing tests**

```python
# test_checkpoints.py
PLAN = ROOT / "plans" / "統計與量化分析學習計畫.md"
def test_real_plan_checkpoints():
    cps = parse_checkpoints(PLAN.read_text(encoding="utf-8"))
    assert [len(cps[s]) for s in (1, 2, 3)] == [4, 4, 4]
    assert cps[1][0].text.startswith("不看書，能用模擬算出") and not any(c.done for c in cps[1])
def test_tick_marks_only_that_box():
    text = PLAN.read_text(encoding="utf-8"); new = tick(text, 1, 3)
    assert sum(a != b for a, b in zip(text.splitlines(), new.splitlines())) == 1
    cps = parse_checkpoints(new); assert cps[1][2].done and sum(c.done for v in cps.values() for c in v) == 1
def test_uppercase_x_is_done():
    assert parse_checkpoints("## 階段一：x\n- [X] a\n")[1][0].done
def test_tick_unknown_raises():
    with pytest.raises(KeyError): tick(PLAN.read_text(encoding="utf-8"), 1, 9)

# test_weekly.py
def test_reads_front_matter(tmp_path):
    (tmp_path / "2026-W49.md").write_text("---\nstage: 1\nweek: 1\nhours: 6.5\n---\nbody", encoding="utf-8")
    [e] = read_weekly(tmp_path); assert (e.stage, e.week, e.hours, e.warnings) == (1, 1, 6.5, ())
def test_bad_or_missing_hours_warn(tmp_path):
    (tmp_path / "a.md").write_text("---\nweek: 2\nhours: ~6\n---\n", encoding="utf-8")
    (tmp_path / "b.md").write_text("no front matter", encoding="utf-8")
    es = read_weekly(tmp_path); assert [e.hours for e in es] == [0.0, 0.0]
    assert "a.md" in es[0].warnings[0] and "b.md" in es[1].warnings[0]
def test_skips_templates_and_missing_dir(tmp_path):
    (tmp_path / "_template.md").write_text("---\nhours: 9\n---\n", encoding="utf-8")
    assert read_weekly(tmp_path) == [] and read_weekly(tmp_path / "nope") == []

# test_progress.py  (S1 = stage_config(1))
def test_before_start():                        # Review Focus 4
    s = summarize(real_weeks(), [], [], S1, today=date(2026, 11, 27))
    assert (s.current_week, s.calendar_week, s.weeks_behind) == (1, 0, 0)
    assert "Starts 2026-11-30" in render_markdown(s)
def test_behind_and_counts():
    weeks = real_weeks(done=[1, 2]); cps = [Checkpoint(1, n, "t", n == 1) for n in range(1, 5)]
    weekly = [WeeklyEntry(Path("x"), 1, 1, 6.5, ()), WeeklyEntry(Path("y"), 2, 1, 99, ())]
    s = summarize(weeks, cps, weekly, S1, today=date(2026, 12, 21))
    assert (s.current_week, s.calendar_week, s.weeks_behind, s.done_weeks, s.hours, s.checkpoints_passed) == (3, 4, 1, 2, 6.5, 1)
    md = render_markdown(s); assert all(t in md for t in ["2 / 26", "6.5 / 180", "1 / 4", "1 behind"])
def test_after_end_and_all_done():
    s = summarize(real_weeks(done=range(1, 27)), [], [], S1, today=date(2027, 12, 1))
    assert (s.calendar_week, s.current_week, s.weeks_behind) == (26, None, 0)
def test_skipped_counts_as_done():
    s = summarize(real_weeks(done=[1], skipped=[2]), [], [], S1, today=date(2026, 12, 7))
    assert (s.current_week, s.done_weeks) == (3, 2)
def test_update_readme():
    r = "a\n<!-- progress:start -->\nold\n<!-- progress:end -->\nb\n"
    assert update_readme(r, "NEW") == "a\n<!-- progress:start -->\nNEW\n<!-- progress:end -->\nb\n"
    with pytest.raises(ValueError): update_readme("no markers", "NEW")
def test_cli_survives_cp950_console():          # Review Focus 1
    env = {**os.environ, "PYTHONIOENCODING": "cp950", "PYTHONUTF8": "0"}
    r = subprocess.run([sys.executable, "scripts/progress.py", "status", "--today", "2026-12-21"],
                       cwd=ROOT, env=env, capture_output=True)
    assert r.returncode == 0 and b"26" in r.stdout
def test_cli_set_status_rejects_unknown_value(tmp_path, capsys):   # Review Focus 2
    root = copy_repo_bits(tmp_path); f = root / "plans/階段一課表.md"; before = f.read_bytes()
    assert progress.main(["set-status", "1", "完程"], root=root) == 1
    assert "Unknown status" in capsys.readouterr().err and f.read_bytes() == before
def test_cli_set_status_writes(tmp_path):
    root = copy_repo_bits(tmp_path)
    assert progress.main(["set-status", "1", "進行中"], root=root) == 0
    assert load_schedule(root / "plans/階段一課表.md")[0].status is Status.IN_PROGRESS
```

- [ ] **Step 2: Run the tests to verify they fail**

Run: `uv run pytest tests/test_checkpoints.py tests/test_weekly.py tests/test_progress.py -v`
Expected: collection errors (modules missing).

- [ ] **Step 3: Implement `checkpoints.py`, `weekly.py`, `progress.py`**

- The front matter is the block between the first two `---` lines; parse `key: value` lines by hand, with no YAML dependency.
- `render_markdown` produces an English block:
  - a bold stage-name line;
  - `Week N of 26` plus `(calendar week M, K behind)` when behind, or `Starts YYYY-MM-DD.` before week 1, or `Stage complete.` when all weeks are done;
  - a 3-column table with Weeks done | Hours | Checkpoints, using `"{done} / {total}"`, `"{hours:g} / {target}"` and `"{passed} / {total}"`;
  - `_Updated YYYY-MM-DD_`.
- `status` prints the same facts as plain ASCII-decorated text, followed by any weekly warnings.
- `set-status` and `tick` write the file back only if parsing the new text succeeds.

- [ ] **Step 4: Run the tests to verify they pass**

Run: `uv run pytest -v`
Expected: all PASS (Task 2 tests included).

- [ ] **Step 5: Commit**

```bash
git add scripts/checkpoints.py scripts/weekly.py scripts/progress.py tests/
git commit -m "feat: progress summary, README block, set-status and tick commands"
```

---

### Task 4: Weekly notebook scaffold

**Files:**
- Create: `notebooks/_template.py`, `scripts/new_week.py`
- Test: `tests/test_new_week.py`

**Interfaces:**
- Consumes: `config.stage_config`, `config.CURRENT_STAGE`, `config.ROOT`, `schedule.load_schedule`, `schedule.Week`, `schedule.ScheduleError`, `progress.summarize_repo`, `helpers.copy_repo_bits`.
- Produces:
  - `render_notebook(template: str, week: Week, stage: int) -> str`
  - `create_week_notebook(week_number: int, stage: int = CURRENT_STAGE, root: Path | None = None) -> tuple[Path, bool]`, which returns `(path, created)`, never overwrites, and raises `ScheduleError` for an unknown week. It reads the template from `root/"notebooks"/"_template.py"` and the schedule from `stage_config(stage, root)`.
  - CLI: `new_week.py [WEEK]`, where the default is `summarize_repo().current_week`. It prints `Created <path>` or `Exists <path>`, and exits 1 on an unknown week.
  - The output path is `<stage.notebooks>/wNN.py` (two digits).

- [ ] **Step 1: Write the failing tests**

```python
TPL = (ROOT / "notebooks/_template.py").read_text(encoding="utf-8")
S1 = stage_config(1)
def test_week1_renders_and_parses(tmp_path):
    path, created = create_week_notebook(1, root=copy_repo_bits(tmp_path))
    src = path.read_text(encoding="utf-8")
    assert created and path.name == "w01.py" and "線性代數直觀（上）" in src and "2026-11-30" in src
    ast.parse(src); assert "{{" not in src
def test_never_overwrites(tmp_path):
    root = copy_repo_bits(tmp_path); path, _ = create_week_notebook(1, root=root)
    path.write_text("mine", encoding="utf-8")
    assert create_week_notebook(1, root=root) == (path, False) and path.read_text(encoding="utf-8") == "mine"
def test_all_26_weeks_parse():
    for w in load_schedule(S1.schedule): ast.parse(render_notebook(TPL, w, 1))
def test_hostile_cell_text_still_parses():
    w = dataclasses.replace(load_schedule(S1.schedule)[0], exercise='say """hi""" \\')
    ast.parse(render_notebook(TPL, w, 1))
def test_unknown_week(tmp_path):
    with pytest.raises(ScheduleError): create_week_notebook(99, root=copy_repo_bits(tmp_path))
```

- [ ] **Step 2: Run the tests to verify they fail**

Run: `uv run pytest tests/test_new_week.py -v`
Expected: collection error.

- [ ] **Step 3: Write `notebooks/_template.py`**

It must be a valid marimo notebook as-is (placeholders sit inside `r"""…"""` strings): `app = marimo.App(width="medium", app_title="Week {{WEEK}}")`. Cells, in order:
1. `import marimo as mo`, `import numpy as np`, `import matplotlib.pyplot as plt`
2. Markdown: `# Week {{WEEK}} — {{TOPIC}}`, `Stage {{STAGE}} · starts {{START}}`, then **Reading:** {{READING}}, **Simulation exercise:** {{EXERCISE}}, **Gallery task:** {{SIDE_PROJECT}}, and a quoted note: "Rewrite these lines in English in your own words."
3. For Concept 1 and Concept 2, three cells each:
   - markdown: `## Concept N: <name>` and **What I expect to see:**
   - an empty code cell commented `# Design this simulation yourself.`
   - markdown: **What I actually saw:**
4. `## One figure` (markdown), followed by an empty code cell
5. `## 30-second explanation` with three numbered blank lines
6. `## Still unclear`
7. `## Gallery candidate` with the prompt "Which simulation deserves a gallery page, and what should a reader be able to change?"

The template contains no simulation code.

- [ ] **Step 4: Implement `scripts/new_week.py`**

Substitute `{{WEEK}}` (unpadded), `{{STAGE}}`, `{{START}}` (ISO date), `{{TOPIC}}`, `{{READING}}`, `{{EXERCISE}}` and `{{SIDE_PROJECT}}`. Before substituting, neutralise inserted text by replacing `"""` with `'''` and appending a space if the text ends with `\`.

- [ ] **Step 5: Run the tests to verify they pass, then check with marimo**

Run: `uv run pytest -v` then `uv run marimo check notebooks/_template.py`
Expected: all PASS; `marimo check` exits 0.

- [ ] **Step 6: Commit**

```bash
git add notebooks/_template.py scripts/new_week.py tests/test_new_week.py
git commit -m "feat: weekly marimo notebook scaffold from the schedule"
```

---

### Task 5: Page metadata, site builder, demo page

**Files:**
- Create: `scripts/pages.py`, `scripts/build_site.py`, `site/index.html`, `site/style.css`, `gallery/demo.py`
- Test: `tests/test_pages.py`, `tests/test_build_site.py`

**Interfaces:**
- Consumes: `progress.summarize_repo`, `progress.Summary`, `config.ROOT`.
- Produces (`pages.py`):
  - `@dataclass(frozen=True) class PageMeta(path: Path, slug: str, title: str, summary: str, week: int | None = None, date: str | None = None, tags: tuple[str, ...] = (), draft: bool = False, interactive: bool = False)`
  - `class PageMetaError(Exception)`
  - `read_page_meta(path: Path) -> PageMeta | None`, which returns `None` when there is no `# /// page` block. It raises `PageMetaError` naming the file for invalid TOML or a missing `title`/`summary`.
  - Block regex: `(?m)^# /// page[ \t]*\n((?:^#(?: .*)?\n)+?)^# ///[ \t]*$`. Strip the leading `# ` or `#` from each line and parse the result with `tomllib`.
- Produces (`build_site.py`):
  - `REPO_URL = "https://github.com/Josh-VonNeumann/decision-science-ai-eval"`
  - `class BuildError(Exception)`
  - `collect(directory: Path) -> list[PageMeta]`, which covers `*.py` files not starting with `_` and warns and skips those whose meta is `None`
  - `render_index(gallery: list[PageMeta], articles: list[PageMeta], summary: Summary, repo_url: str = REPO_URL) -> str`
  - `export_page(meta: PageMeta, kind: Literal["gallery", "article"], out: Path) -> Path`
  - `build(out: Path, export: bool = True) -> None`
  - CLI: `build_site.py [--out _site] [--no-export]`. It exits 1 on `BuildError`/`PageMetaError`, printing the file and the last 20 lines of marimo's stderr.
- Export commands, run via `[sys.executable, "-m", "marimo", ...]`:
  - gallery, or an article with `interactive = true`: `export html-wasm SRC -o OUT/<kind dir>/<slug>.html --mode run --single-file -f`
  - other articles: `export html SRC -o OUT/articles/<slug>.html --no-include-code -f`
- `build()` does the following:
  - deletes and recreates `out`
  - exports **every** page, drafts included
  - lists only non-drafts in the index; gallery is sorted by `week` (None last) and articles by `date` descending
  - writes `index.html` via `string.Template` with `$progress $gallery $articles $repo_url $updated`
  - copies `site/style.css` and writes an empty `.nojekyll`

- [ ] **Step 1: Write the failing tests**

```python
# test_pages.py
def write(tmp_path, header): p = tmp_path / "clt-demo.py"; p.write_text(header + "import marimo\n", encoding="utf-8"); return p
def test_reads_meta(tmp_path):
    m = read_page_meta(write(tmp_path, '# /// page\n# title = "Bayes × priors"\n# summary = "s"\n# week = 3\n# tags = ["a"]\n# ///\n'))
    assert (m.slug, m.title, m.week, m.tags, m.draft, m.interactive) == ("clt-demo", "Bayes × priors", 3, ("a",), False, False)
def test_no_block_is_none(tmp_path): assert read_page_meta(write(tmp_path, "")) is None
def test_missing_title_names_file(tmp_path):
    with pytest.raises(PageMetaError, match="clt-demo.py"): read_page_meta(write(tmp_path, '# /// page\n# summary = "s"\n# ///\n'))
def test_bad_toml_names_file(tmp_path):
    with pytest.raises(PageMetaError, match="clt-demo.py"): read_page_meta(write(tmp_path, "# /// page\n# title = \n# ///\n"))

# test_build_site.py
def meta(slug, **kw): return PageMeta(Path(f"{slug}.py"), slug, kw.pop("title", slug), "sum", **kw)
def test_index_lists_non_drafts_sorted_and_escaped():
    html = render_index([meta("b", week=10), meta("a", week=3, title="<b>&</b>"), meta("d", draft=True), meta("n")],
                        [meta("x", date="2026-12-01"), meta("y", date="2027-01-01")], summary_fixture())
    assert html.index('href="gallery/a.html"') < html.index('href="gallery/b.html"') < html.index('href="gallery/n.html"')
    assert "gallery/d.html" not in html and "&lt;b&gt;&amp;&lt;/b&gt;" in html
    assert html.index("articles/y.html") < html.index("articles/x.html")
    assert '<meta charset="utf-8">' in html and "0 / 4" in html
def test_empty_sections_say_coming_soon():
    assert render_index([], [], summary_fixture()).count("Coming soon") == 2
def test_build_without_export(tmp_path):
    build(tmp_path / "_site", export=False)
    assert {p.name for p in (tmp_path / "_site").iterdir()} >= {"index.html", "style.css", ".nojekyll"}
    assert "gallery/demo.html" not in (tmp_path / "_site/index.html").read_text(encoding="utf-8")   # demo is a draft
def test_export_demo_page(tmp_path):
    out = export_page(read_page_meta(ROOT / "gallery/demo.py"), "gallery", tmp_path)
    assert out == tmp_path / "gallery/demo.html" and "<html" in out.read_text(encoding="utf-8").lower()
```

- [ ] **Step 2: Run the tests to verify they fail**

Run: `uv run pytest tests/test_pages.py tests/test_build_site.py -v`
Expected: collection errors.

- [ ] **Step 3: Write `gallery/demo.py`**

Header: `title = "Pipeline check"`, `summary = "Proves the WASM export and deploy work."`, `week = 0`, `tags = ["meta"]`, `draft = true`. The body is one `mo.ui.slider(1, 100, value=10, label="n")` and a markdown cell echoing `n.value`. It contains no statistics. Run `uv run marimo check gallery/demo.py` and expect exit 0.

- [ ] **Step 4: Write `site/index.html` and `site/style.css`**

The layout follows the spec §5.5 sketch:
- a header with "Statistical Intuition Gallery", "Seeing statistics through simulation." and "A learning log on decision science × AI evaluation."
- a Progress section with an HTML `<progress>` bar showing done/total, `Week N of 26` and `Checkpoints P / 4`
- a Gallery card grid where each card shows title, summary and "Week N"
- a Writing list where each item shows date and title
- a footer with links to GitHub repo and Learning plan (`$repo_url/blob/main/plans/統計與量化分析學習計畫.md`)

Include `<meta charset="utf-8">` and a viewport meta tag. Use a system font stack and a single CSS file with a `prefers-color-scheme: dark` block. No JavaScript, no framework.

- [ ] **Step 5: Implement `pages.py` and `build_site.py`**

Escape every metadata value with `html.escape`. Gallery cards link to `gallery/<slug>.html` and articles to `articles/<slug>.html`, both as relative hrefs, because the site is served under `/decision-science-ai-eval/`.

- [ ] **Step 6: Run the tests to verify they pass**

Run: `uv run pytest -v`
Expected: all PASS.

- [ ] **Step 7: Build locally and look at it**

Run: `uv run python scripts/build_site.py` then `uv run python -m http.server -d _site 8000`, and open `http://localhost:8000/` and `http://localhost:8000/gallery/demo.html`.
Expected:
- The index shows the progress bar with "Starts 2026-11-30" (or the current week).
- Both sections say "Coming soon".
- The demo page loads its slider after the Pyodide download.

Stop the server afterwards.

- [ ] **Step 8: Commit**

```bash
git add scripts/pages.py scripts/build_site.py site/ gallery/demo.py tests/
git commit -m "feat: gallery/article metadata, static site builder, draft demo page"
```

---

### Task 6: README, CLAUDE.md, templates, Claude Code skills

**Files:**
- Create: `README.md`, `CLAUDE.md`, `papers/_template.md`, `progress/weekly/_template.md`, `.claude/skills/{week,weekly-review,checkpoint,publish,quarterly-review}/SKILL.md`

**Interfaces:**
- Consumes: the CLIs `progress.py status|readme|set-status|tick`, `new_week.py`, `build_site.py`; the `# /// page` header format from Task 5; the weekly front matter keys `stage`, `week`, `hours` from Task 3.

- [ ] **Step 1: Write `README.md`**

Sections, in this order:
1. Title "Decision Science × AI Evaluation", with a one-line description and a link to the site.
2. `<!-- progress:start -->` / `<!-- progress:end -->` markers.
3. "What's here": a folder table mirroring spec §5.1.
4. "How I work": the weekly rhythm (Mon–Thu reading + simulation, Fri paper/video, weekend gallery), plus links to both plans, noting they are in Traditional Chinese.
5. "Running it locally":
   - `uv sync`;
   - the OneDrive note: create the venv under `%LOCALAPPDATA%` and junction it, using the Task 1 commands;
   - `uv run marimo edit notebooks/stage1/w01.py`;
   - `uv run python scripts/build_site.py`.
6. "Licence": MIT for code and CC BY 4.0 for writing.

- [ ] **Step 2: Write `CLAUDE.md` (English, no personal background)**

It covers the following, in this order:
- **Role:** statistics tutor and maintainer of this system.
- **Tutor rule**, quoted from plan practice 5:
  - Claude may explain derivations, set exercises, review code and point out holes in a simulation's design.
  - It must not design or write the simulations in `notebooks/`.
  - When asked for an answer, it gives a hint first and the answer only if asked again.
- **Language:** files are written in English; replies use the user's language. Replies are short, concrete and lead with the conclusion.
- **Folder map:** who edits what.
- **Single sources of truth:** spec §5.2.
- **Plan edits:** only the status cells and checkboxes change through the scripts; anything else is proposed first.
- **Commands table.**
- **Current stage:** Stage 1, week 1 = 2026-11-30.
- **Public-repo rules:** no personal data; books only in `materials/`; commit and push only after the user says yes.
- **Windows notes:** always use `uv run`; files are UTF-8.

- [ ] **Step 3: Write the two templates**

- `progress/weekly/_template.md`:
  - front matter `stage: 1`, `week:`, `hours:`;
  - headings Done, Still unclear, Next week, One line: what did I actually understand this week?
- `papers/_template.md`:
  - front matter: source, type (paper/video), date read;
  - headings Pass 1 — claim, figures, conclusion; Pass 2 — method, assumptions, notation table (symbol | meaning | where it's used); Pass 3 — reproduction (what I simulated, did it match?); Does it hold in my setting?

- [ ] **Step 4: Write the five skills**

Each skill has frontmatter `description:` (when to use it) and `argument-hint:` where it takes an argument. Each one's body must contain these behaviours:

- **week** `[WEEK]`:
  - Get the week from the argument or from `progress.py status`.
  - Read that row of the schedule and the plan's weekly rhythm.
  - Run `new_week.py WEEK`.
  - If the status is 未開始, run `progress.py set-status WEEK 進行中`.
  - Output a Mon–Sun table with Slot | What | Output, followed by at most three lines.
  - If the week is >2 behind, quote the plan's adjustment rule: extend the stage, never compress Stage 1.
  - Never restate the whole plan.
- **weekly-review:**
  - Read this week's notebook and `git log --since=<week start> --stat`.
  - Ask the user for hours and for what is still unclear.
  - Draft `progress/weekly/<ISO year>-W<ww>.md` from the template, where the ISO week is that of the week's start date.
  - Ask whether the week is done. If yes, run `set-status WEEK 完成`.
  - Run `progress.py readme`.
  - Show `git status` and commit/push only on a yes.
  - Comment on gaps in the simulations, but never fix them.
- **checkpoint** `<NUMBER>`:
  - Read stage checkpoint N.
  - State a book-closed task and the pass criteria **before** the user starts.
  - The user answers in chat or in a scratch notebook; give hints only when asked.
  - Write `progress/checkpoints/stage1-cpN-YYYY-MM-DD.md` with task, criteria, summary of the answer, verdict (pass / not yet) and gaps.
  - On pass, run `progress.py tick 1 N`.
- **publish** `<NOTEBOOK>`:
  - Ask which simulation, which reader controls, and the slug.
  - Create `gallery/<slug>.py` with a `# /// page` header (`draft = true`).
  - Copy the user's simulation code verbatim and wire its parameters to `mo.ui` controls.
  - Add markdown headings "What you're seeing / Try this / Why it happens" for the user to fill.
  - Flag anything that won't run in Pyodide (PyMC).
  - Run `uv run marimo check`.
  - Tell the user to preview with `uv run marimo run gallery/<slug>.py`.
  - When the user approves, set `draft = false`, run `build_site.py` and offer to commit/push.
- **quarterly-review:**
  - Run `progress.py status`, then read the checkpoints and the quarter's weekly files (hours trend) and count the gallery pages.
  - Recommend continue / extend / adjust, citing the plan's 調整原則.
  - Write `progress/quarterly/YYYY-Qn.md` and offer to commit.

- [ ] **Step 5: Verify**

Run: `uv run python scripts/progress.py readme --today 2026-11-27; git diff --stat README.md`.
Then `git grep -n -i` all tracked files for each of these:
- the owner's global git email and its domain
- any personal email domain
- the Windows user name
- the owner's real name

Take these values from the local environment at run time. Never write them into a file, including this plan.
Expected: the README block now contains "Starts 2026-11-30"; every grep prints nothing.
Also run `uv run python scripts/new_week.py 1` and expect `Created notebooks/stage1/w01.py`. Keep that file: it is week 1's real notebook.

- [ ] **Step 6: Commit**

```bash
git add README.md CLAUDE.md papers/ progress/ .claude/skills/ notebooks/stage1/w01.py
git commit -m "docs: README, CLAUDE.md, templates and Claude Code commands"
```

---

### Task 7: CI, GitHub repo, Pages deploy

**Files:**
- Create: `.github/workflows/pages.yml`

**Interfaces:**
- Consumes: `uv run pytest`, `uv run python scripts/build_site.py` (writes `_site/`).

- [ ] **Step 1: Write the workflow**

- Triggers:
  - `push` to `main` with `paths: [gallery/**, articles/**, site/**, scripts/**, plans/**, progress/**, pyproject.toml, uv.lock, .github/workflows/pages.yml]`
  - `workflow_dispatch`
- `permissions: {contents: read, pages: write, id-token: write}`
- `concurrency: {group: pages, cancel-in-progress: false}`
- Job `build` (ubuntu-latest) steps:
  1. `actions/checkout@v7`
  2. `astral-sh/setup-uv@v10` with `enable-cache: true`
  3. `uv sync --locked`
  4. `uv run pytest -q`
  5. `uv run python scripts/build_site.py`
  6. `actions/configure-pages@v6`
  7. `actions/upload-pages-artifact@v5` with `path: _site`
- Job `deploy`: `needs: build`, `environment: {name: github-pages, url: ${{ steps.d.outputs.page_url }}}`, step `actions/deploy-pages@v5` with `id: d`.

- [ ] **Step 2: Pre-push safety check**

Run: `git ls-files | grep -i -E "\.pdf$|^private/|^materials/" ; git log --format='%ae' | sort -u`
Expected:
- The first command prints only `materials/README.md`.
- The second command prints only `141123041+Josh-VonNeumann@users.noreply.github.com`.

Stop if either differs.

- [ ] **Step 3: Commit, create the public repo, push**

```bash
git add .github/workflows/pages.yml && git commit -m "ci: build and deploy the gallery to GitHub Pages"
gh repo create Josh-VonNeumann/decision-science-ai-eval --public --source . --remote origin --push \
  --description "Learning log and interactive simulations: decision science × AI evaluation" \
  --homepage https://josh-vonneumann.github.io/decision-science-ai-eval/
gh repo edit Josh-VonNeumann/decision-science-ai-eval --add-topic statistics,causal-inference,simulation,marimo
```

- [ ] **Step 4: Enable Pages (Actions source) and run the workflow**

```bash
gh api -X POST repos/Josh-VonNeumann/decision-science-ai-eval/pages -f build_type=workflow
gh workflow run pages.yml && sleep 5 && gh run watch $(gh run list -w pages.yml -L 1 --json databaseId -q '.[0].databaseId') --exit-status
```
Expected: the run succeeds. The run triggered by the first push may fail at deploy because Pages was not yet enabled; that is expected and the manual run supersedes it.

- [ ] **Step 5: Verify the live site**

Run: `curl -s https://josh-vonneumann.github.io/decision-science-ai-eval/ | grep -c "Statistical Intuition Gallery"; curl -s -o /dev/null -w "%{http_code}" https://josh-vonneumann.github.io/decision-science-ai-eval/gallery/demo.html`
Expected: `1` (or more) and `200`.

- [ ] **Step 6: Check the venv is not syncing to OneDrive**

Run: `(Get-Item "$env:LOCALAPPDATA\venvs\decision-science-ai-eval\pyvenv.cfg").Attributes` and expect `Archive` only (no `ReparsePoint`, no cloud attributes). Then ask the user to glance at the OneDrive tray icon for sync errors about `.venv`. If OneDrive does sync it:
1. Remove the junction with `cmd /c rmdir .venv`.
2. Switch to the `UV_PROJECT_ENVIRONMENT` method: add it to `.claude/settings.local.json` `env`, document it in the README, and commit.
