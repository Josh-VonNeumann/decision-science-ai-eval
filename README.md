# Decision Science × AI Evaluation

A two-year learning log in statistics, causal inference and AI evaluation. Every important result gets a simulation, and the best simulations become interactive pages.

**Site: [Statistical Intuition Gallery](https://josh-vonneumann.github.io/decision-science-ai-eval/)**: interactive simulations that run Python in your browser.

## Progress

<!-- progress:start -->
**Stage 1 · Rebuilding statistical inference** — Starts 2026-11-30.

| Weeks done | Hours | Checkpoints |
| --- | --- | --- |
| 0 / 26 | 0 / 180 | 0 / 4 |

_Updated 2026-11-27_
<!-- progress:end -->

## What's here

| Path | What it holds |
| --- | --- |
| [`plans/`](plans/) | The master plan and the week-by-week Stage 1 schedule (in Traditional Chinese). The schedule's 狀態 column and the plan's checkboxes are the single source of truth for progress. |
| [`notebooks/`](notebooks/) | One [marimo](https://marimo.io) practice notebook per week: simulations, one figure, a 30-second explanation. |
| [`gallery/`](gallery/) | Statistical Intuition Gallery: polished interactive pages, published to the site. |
| [`articles/`](articles/) | Monthly write-ups, published to the site. |
| [`papers/`](papers/) | Reading notes on papers and lectures (three-pass method). |
| [`progress/`](progress/) | Weekly reviews (with hours), checkpoint attempts, quarterly reviews. |
| [`scripts/`](scripts/) | Progress tracking, notebook scaffolding, site builder. |
| [`site/`](site/) | The site's index template and stylesheet. |
| `materials/` | Books and PDFs. Kept local only; [`materials/README.md`](materials/README.md) lists where to get them. |

## How I work

About seven hours a week:

| When | What |
| --- | --- |
| Mon–Thu | Read the textbook; after each concept, write a simulation that checks it |
| Fri | A paper or a lecture video |
| Weekend | Turn the week's best simulation into a gallery page |

Stage 1 (weeks 1–26, from 2026-11-30) rebuilds statistical inference through simulation: *All of Statistics* for frequentist inference, then *Statistical Rethinking* for Bayesian modelling. See the [master plan](plans/統計與量化分析學習計畫.md) and the [Stage 1 schedule](plans/階段一課表.md).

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
