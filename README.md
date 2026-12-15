# Decision Science × AI Evaluation

A long-term learning log (about four and a half years at seven hours a week) in statistics, causal inference and AI evaluation. Every important result gets a simulation, and the best simulations become interactive pages.

**Site: [Statistical Intuition Gallery](https://josh-vonneumann.github.io/decision-science-ai-eval/)**: interactive simulations that run Python in your browser.

## Progress

> **Paused since 2026-12-15.** Week 1 has not started. In early March 2027 I will decide whether to revise the plan and restart. Until then, the dates below and in the schedule do not apply. [Why I paused](docs/2026-12-15-pause-memo.md).

<!-- progress:start -->
**Stage 1 · Shared statistical foundations** — Starts 2026-12-14.

| Weeks done | Hours | Checkpoints |
| --- | --- | --- |
| 0 / 58 | 0 / 364 | 0 / 8 |

_Updated 2026-12-09_
<!-- progress:end -->

## What's here

| Path | What it holds |
| --- | --- |
| [`plans/`](plans/) | The master plan and the week-by-week Stage 1 schedule. The schedule's Status column and the plan's checkboxes are the single source of truth for progress. |
| [`weekly_schedule/`](weekly_schedule/) | The day-by-day plan for each week, written at the start of the week. |
| [`notebooks/`](notebooks/) | One [marimo](https://marimo.io) practice notebook per week: simulations, one figure, a 30-second explanation. |
| [`gallery/`](gallery/) | Statistical Intuition Gallery: polished interactive pages, published to the site. |
| [`articles/`](articles/) | Monthly write-ups, published to the site. |
| [`papers/`](papers/) | Reading notes on papers and lectures (three-pass method). |
| [`progress/`](progress/) | Weekly reviews (with hours), checkpoint attempts, quarterly reviews. |
| [`scripts/`](scripts/) | Progress tracking, notebook scaffolding, site builder. |
| [`site/`](site/) | The site's index template and stylesheet. |
| `materials/` | Books and PDFs. Kept local only; [`materials/README.md`](materials/README.md) lists where to get them. |

## How I work

About seven hours a week. Each week starts with `/week` and ends with `/weekly-review` (Claude Code commands in [`.claude/skills/`](.claude/skills/)). Nothing is in the repo until the review commits it.

### Weekly routine

| When | What I do | How | Recorded in |
| --- | --- | --- | --- |
| Mon, start | Get the week's plan | `/week`: day-by-day plan, creates the notebook, marks the week In progress | `weekly_schedule/stage1/wNN.md`, Status column |
| Mon–Thu (~4 h) | Read the textbook, derive the key result, and work a few exercises (about an hour a week). Per concept: write "What I expect to see", design the simulation myself, then write "What I actually saw" | `uv run marimo edit notebooks/stage1/wNN.py`; Claude explains and reviews, hints first | `notebooks/stage1/wNN.py` |
| Fri (~1 h) | A paper or a lecture video | Copy `papers/_template.md` to `papers/<slug>.md` | `papers/` |
| Sat–Sun (~2 h) | Turn the week's best simulation into a gallery page | `/publish notebooks/stage1/wNN.py` | `gallery/<slug>.py` |
| Sun, end | Fill "One figure", "30-second explanation", "Still unclear"; then review | `/weekly-review`: asks hours, what's unclear, done or not; asks before commit and push | `progress/weekly/YYYY-Www.md`, Status, this README |

### Less often

- **Checkpoint weeks (8, 22, 26, 31, 35, 48, 57, and all remaining in 58):** `/checkpoint N`, book closed. The box is ticked only on a pass.
- **Monthly:** at least one public piece, a gallery page or an article in `articles/`, on the month's most striking concept.
- **Review weeks (14, 27, 40, 53):** `/quarterly-review`, redo one old result without notes, catch up. Week 9 is a Lunar New Year buffer.

### Rules

- Keep a rough tally of hours during the week. The review's front matter is the only place hours are stored.
- Mention the Friday reading in the review. It drafts from the notebook and commits, so an uncommitted paper note is easy to miss.
- A week isn't over because the calendar moved on. Unfinished means it stays In progress, and the next `/week` picks it up. Behind: use the review weeks first, then let the end date move. Weekly hours stay at seven.
- Pushing to `main` publishes the site.

The plan has five stages over 53 study months: shared statistical foundations, causal inference and experimentation, AI evaluation and measurement (equal weight with causal inference), practical business applications, and replication with a capstone. Stage 1 (weeks 1–58, from 2026-12-14) rebuilds the foundations by derivation and simulation: linear algebra and probability, *All of Statistics* for frequentist inference and regression, *Statistical Rethinking* for Bayesian modelling, and *ISLP* for prediction. See the [master plan](plans/master-plan.md) and the [Stage 1 schedule](plans/stage1-schedule.md).

## Running it locally

Requires [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run marimo edit notebooks/stage1/w01.py     # open a week's notebook
uv run python scripts/progress.py status       # where am I?
uv run python scripts/new_week.py              # create the current week's notebook
uv run python scripts/build_site.py            # build the site into _site/
uv run python -m http.server -d _site 8000     # preview at http://localhost:8000/
uv run pytest                                  # tests
```

**If the repo lives in OneDrive** (or another synced folder), keep the virtual environment outside it so thousands of package files don't sync. On Windows:

```powershell
$venv = "$env:LOCALAPPDATA\venvs\decision-science-ai-eval"
uv venv $venv --python 3.12
New-Item -ItemType Junction -Path .venv -Target $venv
uv sync
```

Create the environment before the junction; uv rejects an empty `.venv`.

## Licence

Code: [MIT](LICENSE). Writing (articles, notebook prose, notes, gallery text): [CC BY 4.0](LICENSE-CONTENT).
