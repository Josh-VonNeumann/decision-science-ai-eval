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
3. Recommend **continue**, **extend** or **adjust**, quoting the plan's adjustment rules:
   - behind: extend the stage, never compress Stage 1
   - stuck for more than a week: switch to a book or video that explains it differently
   - busy weeks: do the minimum unit
   - quarterly check against checkpoints

   Give one concrete change and the decision it affects.
4. Write `progress/quarterly/YYYY-Qn.md`:
   - facts (a table)
   - what worked
   - what didn't
   - recommendation
   - the one change

   Keep it under a page.
5. Offer to commit. Plan changes beyond status and checkboxes need the user's explicit yes before you edit `plans/`.
