---
description: Run a stage checkpoint as a book-closed test, record the attempt, and tick the box only on a pass. Use in checkpoint weeks or when the user says "checkpoint N" or "test me".
argument-hint: "<NUMBER>"
---

# Checkpoint

1. Read checkpoint NUMBER of the current stage from `plans/master-plan.md`; the numbering is the order of the `- [ ]` boxes in that stage's checkpoint list.
   - Stage 1, checkpoint 1: power and sample size by simulation.
   - Stage 1, checkpoint 2: the design effect, derived and confirmed by simulation.
   - Stage 1, checkpoint 3: MLE asymptotic normality, Fisher information, and where the delta method fails.
   - Stage 1, checkpoint 4: the sandwich variance, and classical vs robust vs cluster-robust coverage.
   - Stage 1, checkpoint 5: confidence, credible and predictive intervals for one business problem.
   - Stage 1, checkpoint 6: a hierarchical model in PyMC/Stan, with diagnostics and predictive checks.
   - Stage 1, checkpoint 7: a leakage-free evaluation; ranking vs calibration.
   - Stage 1, checkpoint 8: rebuild the gallery from a clean session and explain one failed assumption.
   - Checkpoints that ask to *derive* need the derivation written out, not just described.
2. **Before the user starts**, state:
   - one concrete task. For checkpoint 1, for example: "baseline conversion 5%, smallest effect worth detecting +1 point, α = 0.05; by simulation, find the power at n = 2,000 per arm and the n for 80% power."
   - the pass criteria. Phrase them as what must be **demonstrated** (e.g. "a simulation whose rejection rate you can explain", "states which quantity is random in each interval"), never as the expected result, formula or number. Stating the answer up front would turn the test into copying.
   - the rule: book closed. Notes and the internet are also off-limits unless the checkpoint says otherwise.
3. The user answers in chat, or in a scratch notebook under `private/` or `notebooks/`. Give no hints unless asked; if asked, give the smallest hint and note it in the record.
4. Judge against the stated criteria only. Verdict: **pass** or **not yet**.
5. Write `progress/checkpoints/stage<S>-cp<N>-YYYY-MM-DD.md` with these sections:
   - Task
   - Criteria
   - Summary of the answer
   - Hints used
   - Verdict
   - Gaps, with the schedule weeks to revisit
6. On a pass, run `uv run python scripts/progress.py tick <S> <N>`. On not yet, suggest which weeks to revisit. Remind the user of the plan's rule: don't move to the next stage until every checkpoint passes; extend instead.
7. Offer to commit.
