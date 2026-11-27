---
description: Show this week's plan (or a given week's) slot by slot, create the week's practice notebook, and mark the week in progress. Use when the user asks "what's this week", "what do I study today", or starts a new week.
argument-hint: "[WEEK]"
---

# This week

1. Decide the week.
   - If an argument was given, use it.
   - Otherwise run `uv run python scripts/progress.py status` and take the current week, the first week that is neither Done nor Skipped.
   - Note the calendar week and how far behind the user is.
2. Read only that week's row in `plans/stage1-schedule.md`: topic, reading, simulation exercise, gallery task.
3. Read the weekly rhythm in `plans/master-plan.md` (Learning method and weekly rhythm):
   - Mon–Thu: textbook, plus a simulation per concept
   - Fri: a paper or video (Stage 1 may use video)
   - Weekend: side project
4. Run `uv run python scripts/new_week.py WEEK`. It prints `Created …` or `Exists …` and never overwrites.
5. If the week's status is Not started, run `uv run python scripts/progress.py set-status WEEK "In progress"`.
6. Output a table with one row per day (Mon–Sun) and columns Slot | What | Output. Split the reading and exercises across Mon–Thu, sensibly by the topic's sub-parts.
7. Below the table, write at most three lines:
   - the notebook path and `uv run marimo edit <path>`
   - this week's gallery task
   - one reminder, if relevant (see below)

   Reminders:
   - A checkpoint falls this week: checkpoint 3 in week 9, 1 in week 10, 2 in week 13, 4 in week 23, all of them in week 26.
   - Week 11 or week 25 is a buffer week.
   - Week 14 needs PyMC: `uv sync --group bayes`.
   - The user is more than 2 weeks behind. Then quote the plan's rule: extend the stage; never compress Stage 1.

Don't restate the whole plan. If something isn't in the files, say so rather than inventing it. Follow the tutor rule in CLAUDE.md: describe what to simulate, never how.
