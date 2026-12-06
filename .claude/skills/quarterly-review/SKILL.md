---
description: Quarterly review. Compare progress, hours and checkpoints with the plan, and recommend continue, extend or adjust using the plan's adjustment rules. Use at the end of each quarter or when the user asks "how am I doing overall".
---

# Quarterly review

1. Gather the facts. Report numbers, not impressions.
   - `uv run python scripts/progress.py status`
   - checkpoint boxes for the current stage in `plans/master-plan.md`
   - `progress/weekly/*.md` from this quarter: hours per week, and the weeks with missing hours
   - gallery pages and articles published (`draft = false`) this quarter
2. Compare with the plan:
   - weeks done against the calendar
   - hours against the stage target (Stage 1: 180 h over 26 weeks, about 7 h a week)
   - the plan's rhythm of one public piece a month
3. Framework watch. Ask: is a new framework replacing something already learned, or something in the next two quarters of the plan?
   - Look in this quarter's `papers/` notes and weekly reviews, and ask the user what they have seen.
   - A real replacement looks like the 2018–2021 shift in difference-in-differences: new papers showed the standard method (two-way fixed effects) was biased, and recommended practice changed within a few years. A new notation for the same results is not a replacement.
   - If there is one, name the affected topic and propose a concrete change: swap the materials, or add a short bridge from the old framework to the new one. If not, write "none seen".
   - If the next quarter includes readings the plan leaves to be chosen later (Stage 3, months 22–24), list current candidates for the user to pick from.
4. Recommend **continue**, **extend** or **adjust**, quoting the plan's adjustment rules:
   - behind: extend the stage, never compress Stage 1
   - stuck for more than a week: switch to a book or video that explains it differently
   - busy weeks: do the minimum unit
   - quarterly check against checkpoints

   Give one concrete change and the decision it affects.
5. Write `progress/quarterly/YYYY-Qn.md`:
   - facts (a table)
   - what worked
   - what didn't
   - framework watch
   - recommendation
   - the one change

   Keep it under a page.
6. Offer to commit. Plan changes beyond status and checkboxes need the user's explicit yes before you edit `plans/`.
