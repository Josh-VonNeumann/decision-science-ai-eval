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
   - hours against the stage target (Stage 1: 364 study hours over 52 study weeks, 58 weeks with buffer, review and checkpoint weeks; about 7 h a week, and review-week hours count too)
   - the plan's rhythm of one public piece a month
3. Framework watch. Ask: is a new framework replacing something already learned, or something in the next two quarters of the plan?
   - Look in this quarter's `papers/` notes and weekly reviews, and ask the user what they have seen.
   - A real replacement looks like the 2018–2021 shift in difference-in-differences: new papers showed the standard method (two-way fixed effects) was biased, and recommended practice changed within a few years. A new notation for the same results is not a replacement.
   - If there is one, name the affected topic and propose a concrete change: swap the materials, or add a short bridge from the old framework to the new one. If not, write "none seen".
   - If the next quarter reaches the start of Stage 3 (month 29) or its midway check (the review week after month 36), say that the plan's Stage 3 refresh is due. Follow the checklist at the start of the plan's Stage 3 section, and list concrete candidate replacements for the user to choose from. Don't edit the plan without their yes.
4. Recommend **continue**, **extend** or **adjust**, quoting the plan's adjustment rules:
   - behind: use review weeks first; drop an optional reading or secondary model before the derivation, exercises, simulation or write-up
   - a missed checkpoint: repair the gap in the next review week and retry; if it still fails, extend the stage. Weekly hours stay at seven; the end date moves
   - stuck for more than a week: reduce to a small example, find a second explanation, and return to the algebra once the result is predictable
   - busy weeks: one section, one small check, and a note with the next action
   - every quarter: answer the plan's quarterly review questions, and reallocate hours based on the weakest answer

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
