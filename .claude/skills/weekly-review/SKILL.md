---
description: End-of-week review. Read the week's notebook and commits, draft progress/weekly/YYYY-Www.md with hours, update the week's status and the README progress block, then offer to commit and push. Use on Sundays or when the user says "weekly review".
---

# Weekly review

1. Find the schedule week: `uv run python scripts/progress.py status` gives the current week.
2. Read `notebooks/stage1/wNN.py`. Then run `git log --since=<date of the previous review file, or the week's start date if there is none> --stat`.
3. Ask the user, in one message:
   - Roughly how many hours did you spend this week?
   - What is still unclear? Mention what you noticed: an empty derivation or exercises section, empty concept cells, a missing 30-second explanation, a simulation with an obvious gap.
   - Is the week done? Or should it stay in progress, or be skipped?
4. Draft `progress/weekly/<ISO year>-W<ww>.md` from `progress/weekly/_template.md`. Use the ISO week of **today's date (the review date)**, not the schedule week's start date. A schedule week that carries over then gets one file per calendar week, and the files never overwrite each other.
   - Fill the front matter: `stage`, `week` (the schedule week number), `hours` (this calendar week only).
   - If the file already exists, this is a second review in the same calendar week. Update it; don't replace it.
   - Keep it short and in English.
   - The "One line" is the user's words, not yours. Ask if they haven't given it.
5. Update the status as the user answered:
   - done: `uv run python scripts/progress.py set-status WEEK Done`
   - skipped: `set-status WEEK Skipped`
   - in progress: leave it In progress
6. Run `uv run python scripts/progress.py readme`.
7. Show `git status --short` and a one-line summary. Ask: "Commit and push?" Commit and push only on a yes; pushing publishes the site.

Tutor rule: you may point out gaps in the week's simulations, but don't fix them.
