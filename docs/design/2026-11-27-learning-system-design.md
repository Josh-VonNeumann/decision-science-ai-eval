# Decision Science × AI Evaluation Learning System: Design

Date: 2026-11-27
Status: approved by the learner on 2026-11-27

> **Translation note.** This document was written and approved in Traditional Chinese and translated to English the same day. Later that day the learner decided to move the *whole* repo, including the two plans, to English. File names and status values below therefore follow the English versions (`plans/master-plan.md`, `plans/stage1-schedule.md`, `Not started / In progress / Done / Skipped`). Where a decision was later superseded, it is marked **(updated)**.

Labels: **(decided)** means the learner decided it in the discussion; **(design call)** means it was decided while designing and can be overturned.

## 1. Purpose and rationale

Turn this folder into the working base for the two-year, four-stage *Statistics and Quantitative Analysis Learning Plan*. It has to do four things:

1. Store study materials: textbooks, papers, notes
2. Track progress: the 26-week schedule, each stage's checkpoints, hours spent
3. Support weekly practice: "after each concept, write a simulation that checks it"
4. Showcase publicly on GitHub: the Statistical Intuition Gallery and one article a month

Why: two of the plan's design principles.

- "Accumulate work" asks for one public side project per stage, serving as both portfolio and a source of startup ideas.
- "Intuition first" asks that every important result be seen with one's own eyes in a simulation.

So the most important property of the system is the shortest possible path from practice to published work.

Timeline: week 1 starts on 2026-11-30 (Monday); the system must be usable before then.

## 2. Goals, non-goals, anti-goals

**Goals**

- When a week starts, one command shows what to do this week and creates a practice notebook with its structure already in place.
- Once a practice simulation is polished, one command turns it into a gallery page, which goes live automatically after a push to GitHub.
- Progress is visible at a glance: the README and the site's home page show the current week, weeks done, cumulative hours (against the 180-hour estimate) and checkpoint status.
- Stages 2–4 can reuse the same system without rebuilding it.

**Non-goals**

- No integration with `learning-system`. The two are independent; this one only borrows its structure and style. **(decided)**
- Weekly practice notebooks are not published on the site; they are visible only in the repo. **(design call)**
- No connection to the Personal-Website repo.
- No week-by-week schedules for Stage 2 onward yet; only room for them.
- No daily clock-in time tracking; record an approximate number of hours in each weekly review. **(design call)**

**Anti-goals** (failure even if technically working)

- Claude designing the simulations for the learner. Practice 5 of the plan says: "Use AI as a teaching assistant: ask AI to explain derivations, set exercises and check code, but design the simulations myself." CLAUDE.md and every command must hold to this.
- Weekly system upkeep taking more than 10 minutes and crowding out study time.
- Copyrighted books or PDFs appearing in the public repo.
- Personal data (school email, private notes) appearing in the public repo.

## 3. Constraints

- The folder lives in OneDrive, and its path contains non-ASCII characters and spaces. git works fine inside OneDrive (`learning-system` already does this), but a Python virtual environment has tens of thousands of small files and must not be inside OneDrive's sync scope.
- Environment: Windows 11, with Python 3.12, uv 0.12, git, gh (logged in as Josh-VonNeumann) and node already installed.
- The repo is public: every file in git, including CLAUDE.md, can be read by anyone.
- Gallery pages run in the browser via Pyodide. NumPy, SciPy, pandas, matplotlib and Altair work; PyMC does not.
- Language: the site, gallery, articles and README are in English, and future notes will be in English too. **(decided)** **(updated:** the plans were also translated; originally the two Chinese plan files were to stay as they were.)
- The 7-hours-a-week rhythm must not be eaten by system upkeep.

## 4. Approaches

| Approach | How | Trade-offs |
| --- | --- | --- |
| **1: marimo + GitHub Pages (chosen)** | Practice notebooks and gallery pages are both marimo files (plain `.py`); gallery pages are exported to pages that run in the browser and published automatically by GitHub Actions | Practice and published work are the same kind of file; git shows clear diffs; free, no server. Costs: about 10 seconds to load the first time, and PyMC can't run in the browser |
| 2: Jupyter + Quarto | Practice in Jupyter, build the site with Quarto | Best article typography; but `.ipynb` diffs are hard to read, and interactivity means learning Observable JS or Shinylive |
| 3: Streamlit | One multipage app on Community Cloud | Can run PyMC; but needs a server that sleeps when idle, and practice and published work become two separate things |

Why approach 1: "polish a practice simulation and it can go straight on the shelf" fits the "accumulate work" principle best.

**Decided**

- The whole folder lives in one public repo (option A). Books and private notes go in folders that git ignores.
- Independent of `learning-system`, borrowing its structure and style: CLAUDE.md, `.claude/skills/` commands, a folder-map table, short replies that lead with the conclusion.
- Tool: marimo + GitHub Pages.
- Language: all public output and future notes in English. **(updated:** everything, including the plans.)

## 5. Design

### 5.1 Folder structure

```
Decision Science and AI Evaluation/      ← repo root
├── README.md                  Public front page: what this is, progress summary, site link, how to use it
├── CLAUDE.md                  Claude's role and rules (public; no personal data)
├── LICENSE                    Code: MIT
├── LICENSE-CONTENT            Writing and notes: CC BY 4.0
├── pyproject.toml, uv.lock    Environment (managed by uv)
├── plans/
│   ├── master-plan.md         Master plan; its checkpoint boxes are the single source of truth for checkpoints
│   └── stage1-schedule.md     Stage 1 schedule; its Status column is the single source of truth for week progress
├── notebooks/
│   ├── _template.py           Template for weekly practice notebooks
│   └── stage1/w01.py …        One marimo practice notebook per week
├── gallery/                   Statistical Intuition Gallery: one marimo app per page, published to the site
├── articles/                  Monthly articles: marimo notebooks, published to the site
├── papers/
│   └── _template.md           Template for paper and video notes (three-pass reading)
├── progress/
│   ├── weekly/2026-W49.md …   Weekly reviews (front matter records hours)
│   ├── checkpoints/           Checkpoint attempts
│   └── quarterly/             Quarterly reviews
├── site/                      The site's home-page template and CSS
├── scripts/
│   ├── progress.py            Compute progress, update the README progress block
│   ├── new_week.py            Create this week's notebook from the schedule
│   └── build_site.py          Export gallery pages and articles, build the home page into _site/
├── tests/                     Tests for the scripts
├── .claude/skills/            Claude Code commands (see 5.6)
├── .github/workflows/pages.yml
├── materials/                 Books, PDFs, slides: ignored by git, except README.md, which lists where to get each item
├── private/                   Private notes: ignored by git
└── docs/design/               This document
```

**File naming (design call):**
- All new files have English names.
- Gallery pages and articles use English slugs (e.g. `gallery/clt.py`), so URLs don't contain percent-encoded characters.
- Practice notebooks are named `wNN.py`, with the title inside the file.
- **(updated:** the plans were renamed to `master-plan.md` and `stage1-schedule.md`.)

**Language (design call):** every new file written into the repo is in English, including the README, CLAUDE.md, `.claude/skills/`, templates and weekly reviews. In conversation, Claude replies in the language the learner uses.

### 5.2 Progress tracking

Three kinds of information each have one single source of truth, with no duplication:

| Information | Single source of truth | Who changes it |
| --- | --- | --- |
| Week status: Not started, In progress, Done, Skipped | The Status column of `plans/stage1-schedule.md` | `/week` sets "In progress" when a week starts; `/weekly-review` sets "Done" when it ends; the learner can also edit it by hand |
| Whether a checkpoint has passed | The `- [ ]` boxes under each stage's checkpoints in the master plan | `/checkpoint` ticks the box after a confirmed pass; attempts are recorded in `progress/checkpoints/` |
| Weekly hours and reflections | Front matter (`week`, `hours`) and body of `progress/weekly/YYYY-Www.md` | Drafted by `/weekly-review`, edited by the learner |

**(updated:** status values were originally the Chinese 未開始, 進行中, 完成, 略過; the scripts still accept these, and also accept the English values in any case.)

What the statuses mean:
- A week that isn't finished stays "In progress" and is continued the next week.
- "Skipped" is for a week deliberately not done, e.g. a buffer week used for rest when there is nothing to catch up on. It counts as finished in progress calculations.

`scripts/progress.py` has three subcommands:

- `status` prints:
  - the current progress week (the first week that is not "Done" or "Skipped")
  - which week the calendar says it should be, and how many weeks behind
  - weeks done out of 26
  - cumulative hours out of 180
  - checkpoints passed out of 4
- `readme` writes the summary above into README.md between `<!-- progress:start -->` and `<!-- progress:end -->`.
- `json` outputs `progress.json` for the site's home page.

The "current progress week" is the first unfinished week, not the calendar week. This matches the plan's "if I start late, everything shifts back". The calendar week is shown too, so it is obvious how far behind things are. When more than two weeks behind, `/week` quotes the plan's adjustment rule: extend the stage, never compress Stage 1.

Commands change only the Status column and the checkpoint boxes automatically. For anything else in the plans, Claude may only make a proposal, and changes it only once the learner agrees (the same rule as in `learning-system`).

**Implementation notes:**

- The schedule is a markdown table. Parsing must handle an escaped `\|` inside a cell (week 4 contains `E[Y\|X]`).
- The three sections use slightly different column headers ("Reading and videos" vs "Reading"), so parse columns by position or accept both headers.
- ISO week: 2026-11-30 is 2026-W49.
- The scripts take the schedule file path as a parameter. A future Stage 2 schedule works as long as it uses the same table format.

### 5.3 Weekly practice notebooks

`scripts/new_week.py <week>` reads that week's topic, reading, simulation exercise and side-project columns from the schedule, and creates `notebooks/stage1/wNN.py` from `notebooks/_template.py`. It never overwrites an existing file.

The template is in English. Its structure follows the plan's "one notebook a week: simulation code, one figure, a three-sentence explanation" and "one concept, one figure":

1. **This week:** topic, materials and the schedule's simulation exercise (filled in automatically from the schedule)
2. **Concept 1…n:** one section per concept, in the order "What I expect to see", simulation (an empty code cell), "What I actually saw"
3. **One figure:** the figure that best sums up the week
4. **30-second explanation:** three sentences
5. **Still unclear**
6. **Gallery candidate:** which simulation deserves a gallery page

The template has headings and prompts only, with no simulation code.

### 5.4 Gallery and articles

- **Gallery pages.** Each gallery page is a marimo app in `gallery/`.
  - The file starts with a metadata comment block (title, one-line summary, week, tags, draft flag). `build_site.py` reads it to build the home-page cards.
  - The implementer chooses the format; it must be a comment that marimo opens without trouble.
  - Exported with `marimo export html-wasm --mode run`: runs in the browser, with code hidden by default but expandable. **(updated:** marimo's run mode turned out to have no code toggle, so each gallery card on the home page links to the page's source on GitHub instead.)
- **Articles** are exported with `marimo export html`. The notebook runs once at build time, producing a static page that loads quickly. An article that needs interactivity sets `interactive: true` in its metadata and is exported to WASM instead.
- **From practice to published work.** `/publish <notebook>` does the following:
  - moves the simulation the learner chooses into a new file in `gallery/`;
  - adds interactive controls (sliders, dropdowns) and a skeleton for the explanatory text;
  - previews the page locally with `marimo run`.

  The core simulation logic is copied from the learner's notebook as-is; Claude does not rewrite it.
- **Bayesian pages from week 14.** PyMC stays in the practice notebooks. The gallery version uses a NumPy implementation (grid approximation, a hand-written Metropolis), or loads results computed in advance and saved as a small data file.

### 5.5 Site

- URL: `https://josh-vonneumann.github.io/decision-science-ai-eval/`
- The home page is static HTML generated by `build_site.py`. It doesn't need Pyodide, so it opens instantly:

```
┌──────────────────────────────────────────────────────┐
│ Statistical Intuition Gallery                          │
│ Seeing statistics through simulation.                  │
│ A learning log on decision science × AI evaluation.    │
├──────────────────────────────────────────────────────┤
│ Progress  Stage 1 ▓▓▓░░░░░░░░  Week 3/26 · Checks 0/4  │
├──────────────────────────────────────────────────────┤
│ Gallery                                                │
│ ┌──────────────┐ ┌──────────────┐ ┌──────────────┐     │
│ │Central Limit │ │p-values under│ │Power curves  │     │
│ │Theorem       │ │the null      │ │& sample size │     │
│ │Week 3        │ │Week 10       │ │Week 10       │     │
│ └──────────────┘ └──────────────┘ └──────────────┘     │
├──────────────────────────────────────────────────────┤
│ Writing                                                │
│ 2026-12  Why sample means look normal                  │
├──────────────────────────────────────────────────────┤
│ GitHub repo · Learning plan                            │
└──────────────────────────────────────────────────────┘
```

- **Site language:** English. **(decided)**
- **Styling:** one CSS file, system fonts, light and dark mode, no front-end framework. **(design call)**
- **Empty sections:** when there are no gallery pages or articles yet, that section shows "Coming soon" rather than staying blank.
- **Publishing:** on a push to main, GitHub Actions installs the environment with uv, runs `build_site.py` and deploys to Pages. It builds only when gallery/, articles/, site/, scripts/, plans/ or progress/ change.
- **Local preview:** run `uv run python scripts/build_site.py`, then open it with `uv run python -m http.server -d _site`.
- **Pipeline check:** the implementer adds a minimal demo page marked as a draft in its metadata. It is built and deployed but not listed on the home page, to prove that the WASM export and deployment both work. It is deleted once the learner's first real page is live.

### 5.6 Claude Code commands

Modelled on `learning-system`: each command is `.claude/skills/<name>/SKILL.md`, written in English. Replies are short and lead with the conclusion.

| Command | When | What it does |
| --- | --- | --- |
| `/week [week]` | Monday, starting the week | Shows the current progress week and the calendar week. Lists what to do Monday to Sunday following the plan's weekly rhythm (Mon–Thu textbook plus simulation, Fri video or paper, weekend side project). Creates the notebook with `new_week.py` if missing, and sets the week to "In progress" |
| `/weekly-review` | Sunday | Reads the week's notebook and git log and drafts `progress/weekly/YYYY-Www.md`: what was done, hours (asks the learner), what's still unclear, next week's adjustments. Updates the schedule status and runs `progress.py readme` |
| `/checkpoint <number>` | In checkpoint weeks (weeks 9, 10, 13, 23, 26) | Sets a task from the master plan's checkpoint, e.g. "without the book, compute the power and sample size of an A/B test by simulation". Evaluates the learner's answer and ticks the box only on a pass. Attempts are recorded in `progress/checkpoints/` |
| `/publish <notebook>` | Weekend side-project time | See 5.4 |
| `/quarterly-review` | Each quarter | Compares checkpoints and progress, and recommends continue, extend or adjust following the plan's adjustment rules. Saved in `progress/quarterly/` |

Every command follows the tutor rule in CLAUDE.md. Because a commit and push publish content, a command finishes by showing the changes and asking; it commits and pushes only after the learner says yes.

### 5.7 CLAUDE.md

Modelled on the structure of `learning-system`'s CLAUDE.md, but without any personal background, because the repo is public. It covers:

- **Role:** statistics tutor and maintainer of the system.
- **Tutor rule** (from practice 5 of the plan):
  - Claude may explain derivations, set exercises, review code and point out holes in a simulation's design.
  - Claude does not design or write the simulations in the practice notebooks. **(updated:** this was widened to `gallery/` and `articles/` too.)
  - When the learner asks for an answer, give a hint first, and the answer only if asked again.
- **Language and replies:** CLAUDE.md itself is in English, and files written into the repo are in English. In conversation, reply in the language the learner uses. Keep replies short and concrete, and lead with the conclusion.
- **Other content:** folder map (who changes what), the single sources of truth for progress, the command list, and the current stage and week.
- **Public-repo reminder:** never write personal data; books go only in materials/.

### 5.8 Environment

- Managed by uv. `pyproject.toml` pins Python 3.12 and depends on marimo, numpy, scipy, pandas, matplotlib and altair, with pytest as a dev dependency. PyMC and ArviZ go in an optional `bayes` group, installed before week 14.
- The virtual environment lives outside OneDrive, in `%LOCALAPPDATA%\venvs\decision-science-ai-eval`, linked into the project's `.venv` with a junction. **(design call)** During implementation, confirm that OneDrive does not sync the junction's contents. If it does, switch to the `UV_PROJECT_ENVIRONMENT` environment variable and document how in the README.
- `.gitignore` covers:
  - `.venv/`, `_site/`, `__pycache__/`, `__marimo__/`
  - `materials/*`, while keeping `!materials/README.md`
  - `private/`
  - `.claude/settings.local.json`
  - Office temp files

### 5.9 Git and GitHub

- Run `git init` in this folder, on branch main.
- This repo's commits use GitHub's noreply address (`141123041+Josh-VonNeumann@users.noreply.github.com`), set only for this repo with `git config --local`; the global setting is untouched. This keeps the school email out of a public repo's commits. **(design call)**
- Create the public repo `Josh-VonNeumann/decision-science-ai-eval` and enable GitHub Pages (source: GitHub Actions). **(design call: repo name)**
- Before the first commit, check that there are no PDFs and nothing from materials/ or private/.

## 6. Left to the implementer

- The details of the site's CSS and colours.
- The details of `progress.py`'s output format.
- The format of the gallery metadata comment.
- Testing: `progress.py`'s table parsing and `new_week.py` get pytest tests; the site build counts as verified when it passes in CI.
- Whether to add a `.claude/settings.json` that pre-approves common read-only commands.
