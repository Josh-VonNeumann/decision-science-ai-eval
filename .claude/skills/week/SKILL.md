---
description: Plan this week (or a given week) slot by slot, save the plan to weekly_schedule/, create the week's practice notebook, and mark the week in progress. Use when the user asks "what's this week", "what do I study today", or starts a new week.
argument-hint: "[WEEK]"
---

# This week

1. Decide the week.
   - If an argument was given, use it.
   - Otherwise run `uv run python scripts/progress.py status` and take the current week, the first week that is neither Done nor Skipped.
   - Note the calendar week and how far behind the user is.
2. Read only that week's row in `plans/stage1-schedule.md`: topic, reading, simulation exercise, gallery task.
3. Read the weekly rhythm in `plans/master-plan.md` (Learning method and weekly rhythm):
   - Mon–Thu: textbook, the key derivation, about an hour of pen-and-paper exercises a week, and a simulation per concept
   - Fri: the matching lecture, or the paper listed for the week
   - Weekend: side project
   - Where the week sits in its four-week month: week 1 derive and state the problem, week 2 check by simulation, week 3 break one assumption, week 4 short note and the derivation from memory
4. Run `uv run python scripts/new_week.py WEEK`. It prints `Created …` or `Exists …` and never overwrites.
5. If the week's status is Not started, run `uv run python scripts/progress.py set-status WEEK "In progress"`.
6. Build a table with one row per day (Mon–Sun) and columns Day | Slot | What | Output. Split the reading, derivation, exercises and simulation across Mon–Thu, sensibly by the topic's sub-parts. Name the textbook exercises to work only by section; don't solve them.
7. Below the table, write at most three lines:
   - the notebook path and `uv run marimo edit <path>`
   - this week's gallery task
   - one reminder, if relevant:
     - A checkpoint falls this week: the topic says "checkpoint N" (Stage 1: 2 in week 8, 3 in week 22, 1 in week 26, 4 in week 31, 5 in week 35, 6 in week 48, 7 in week 57; 8 and any not yet passed in week 58). Run `/checkpoint N`.
     - Week 9 is the Lunar New Year buffer. Weeks 14, 27, 40 and 53 are review weeks: run `/quarterly-review`.
     - Week 28 needs statsmodels, week 32 needs PyMC (`uv sync --group bayes`), week 49 needs scikit-learn.
     - The user is more than 2 weeks behind. Then quote the plan's rules: use review weeks first; keep seven hours a week and let the end date move; never cut the derivation, exercises or simulation before an optional reading.
8. Save the plan to `weekly_schedule/stage<S>/wNN.md` (two-digit week, like the notebook). Create the folder if it's missing. Use this layout:

   ```
   # Week N — <topic>

   Stage S · starts <week start date> · planned <today>

   <the table>

   <the lines from step 7, as a bullet list>
   ```

   If the file already exists (the week carried over), don't replace it. Append a `## Re-planned <today>` section with the new table and lines.
9. In chat, show the same table and lines, then the saved path. Don't commit; `/weekly-review` commits it with the rest of the week.

Don't restate the whole plan. If something isn't in the files, say so rather than inventing it. Follow the tutor rule in CLAUDE.md: describe what to simulate, never how.
