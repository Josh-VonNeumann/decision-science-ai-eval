# Why I paused the plan

2026-12-15. Drafted with Claude from our conversation. "My own experience" was updated on 2026-12-16.

**Decision:** the plan is paused until early March 2027. I will then decide whether to revise it and restart. Week 1 had not started, so nothing is lost.

## Reasons

1. **Other commitments need my attention right now.**
2. **AI's progress in mathematics is very fast, and I think mathematics may be facing a fundamental restructuring.** Stage 1 is 364 hours built around deriving results by hand. I want to know whether that is still the right use of the time before I start.

## What happened

Checked on 2026-12-15. This is moving quickly, so check again in March.

| Date (2026) | Event | Status when checked |
| --- | --- | --- |
| Oct 6 | OpenAI published 722 AI-written mathematics manuscripts [1] | On Oct 7 it withdrew three because of a sign error and revised 14 others [2]. Its README says some unformalized results could have issues [3]. |
| Nov 20 | Levent Alpöge (Anthropic) announced a proof of the Riemann hypothesis made with Claude | On Nov 21 the Lean FRO and the Mathlib Initiative certified both the statement and the proof. Andrew Sutherland (MIT) rechecked the Lean proof separately [4]. |
| Dec 12 | OpenAI added 12 manuscripts, most of them built on a new framework it calls *arithmetic tensor geometry*. They cover the extended Riemann hypothesis, the abc conjecture and Schanuel's conjecture [2][5] | Outside mathematicians have verified some of them, including the extension of the Riemann hypothesis. They also found bugs in certain other OpenAI proofs, which may be easy to fix [6]. Review continues. |

Whether arithmetic tensor geometry will matter as a theory is still open. Michael Harris (Columbia) said time will tell whether anyone will want to study it [6].

## My own experience

I also have an [applied probability paper](https://github.com/Josh-VonNeumann/mean-median-gap). I started it for fun, with no plan to publish, and the result startled me a little. I chose the broad direction. LLMs did the rest: the specific problem, the research and the writing.

The main theorem is verified in Lean. Other parts of the paper still rest on written proofs. The first version also compiled in Lean, but a line-by-line comparison showed that it did not fully cover the main conclusions. A later version closed that gap for the main theorem.

I got there without starting Stage 1. That weakens one reason for deriving everything by hand, which is being able to produce proofs.

A Lean proof does not settle everything:

- Does the formal statement say what the paper claims? Claude compared the two and found that it does for the main theorem. No independent expert has checked.
- Is the result new? Not known. A few searches found no identical result, which is weak evidence.
- Are the assumptions reasonable where the result would be applied? Not checked.

## Questions for March

These are working ideas, not decisions.

1. **Can I take responsibility for a result I did not derive?** Test: without an LLM, explain the paper's main theorem in five minutes, including why each assumption is needed and what breaks without it. If I can, Stage 1 can shrink a lot. Where I get stuck shows what to keep.
2. **What loses value?** Probably re-deriving known results and doing many exercises for fluency.
3. **What gains value?** Probably choosing the question, spotting where assumptions fail, and judging whether a result can be trusted. AI evaluation is largely this work, so Stages 2 and 3 may hold up better than Stage 1.
4. **Can that judgment develop without deriving things by hand?** I don't know. This matters most for how to revise the plan.

## Sources

1. Ying Xie, [What the Machine Invented](https://arxiv.org/abs/2610.17090), arXiv, 2026-10-12.
2. OpenAI, [release history of the math repository](https://github.com/openai/math/blob/main/history.md).
3. OpenAI, [README of the math repository](https://github.com/openai/math).
4. Scientific American, [The AI Riemann hypothesis proof is true, independent mathematicians confirm](https://www.scientificamerican.com/article/the-ai-riemann-hypothesis-proof-is-almost-certainly-true-independent-mathematicians-attest/), 2026-11-20, updated 2026-11-21.
5. Unite.AI, [OpenAI adds 12 manuscripts claiming Riemann and abc proofs](https://www.unite.ai/openai-adds-12-manuscripts-claiming-riemann-and-abc-proofs/), 2026-12-12. Secondary source, written by an AI agent with editorial review.
6. Scientific American, [Math war erupts as OpenAI undercuts Anthropic proof claims](https://www.scientificamerican.com/article/math-war-erupts-as-openai-undercuts-anthropic-proof-claims/), 2026-12-12.

Claude, which helped draft this memo, is made by Anthropic, one of the two companies in these events.
