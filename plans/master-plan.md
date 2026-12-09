# Statistics and Quantitative Analysis Learning Plan — Decision Science × AI Evaluation

**Last updated December 9, 2026** · 53 study months · 7 hours a week · 1,484 planned study hours · about four and a half years including review weeks

## Overview

I want to be able to tell a founder whether an intervention worked, whether the evidence is credible, and what to do next. I will build two areas of equal depth on one shared theoretical foundation.

- **Causal inference and experimentation.** Design studies that identify the effect of an action, quantify uncertainty, and support a decision even when traffic is limited.
- **AI evaluation and measurement.** Define what good performance means, sample tasks that represent actual use, assess human and automated judgments, and connect evaluation scores to outcomes after deployment.

The two tracks meet in a recurring question. **If an AI agent wins more offline comparisons, should a company deploy it?** In statistical terms, this asks whether an offline score is a valid surrogate for the business outcome. I will follow a customer-support agent from a small simulated example to a full evaluation and rollout proposal. The same reasoning should transfer to advertising, pricing, product design, and policy.

Pricing stays in the plan as a practical use of this evidence. I will learn enough to separate value created, willingness to pay, delivery cost, and the risks of an outcome-based contract. I can go further if a product requires it.

### What I mean by research level

For a paper in either core track, I can identify the target quantity, reconstruct the argument behind the estimator, reproduce a main result, and explain where the assumptions might fail in my setting. I can derive the property that makes the method work, such as unbiasedness, double robustness, or a coverage guarantee, and check it by simulation. I can change one assumption in a simulation and predict what will happen. I can also explain whether the evidence changes a real decision. Producing original proofs is optional. I will demonstrate this depth through selected problems in each track and continue building it beyond month 53.

| Depth | Where it applies | When to move on |
| --- | --- | --- |
| Research depth | Causal inference, experiments, measurement, and AI evaluation | I can reproduce, challenge, and adapt a method, and derive why it works. |
| Strong foundations | Probability, inference, regression, Bayesian modeling, statistical learning, sampling, missing data, and decision theory | I can derive a key result, solve the main text's exercises, check the result by simulation, and recognize a failure case. |
| Working fluency | Linear algebra, calculus, and optimization | I can follow and redo the derivations in my main texts. |
| Practical breadth | Forecasting, pricing, retention, and supporting tools | I can solve a typical problem, compare with a simple baseline, and name a condition that would change my recommendation. |
| Reference only | Measure-theoretic probability, formal efficiency proofs, large-scale training, and advanced engineering | I can find the right reference when a project needs it. |

### Design principles

- **Start with a decision.** Before opening a dataset, write down the population, action, alternative, outcome, time horizon, and cost of being wrong.
- **Theory first, then application, every month.** Start from the key result in the main text and derive it. The simulation checks the derivation, and the support-agent example shows where it matters for a decision.
- **Design for a startup.** Work with limited traffic, scarce expert labels, delayed outcomes, and the option to keep the current product. Treat an inconclusive result as a possible outcome.
- **Simulate both success and failure.** Generate data with a known answer, then deliberately break one assumption. Keep the two results together.
- **Build one portfolio over time.** Each month adds a figure, test, short article, or analysis to a stage project. Each stage produces one public artifact using data I have permission to share.
- **Apply the 80/20 rule outside the core.** Stop once I can complete the practical task and explain its limits. Reopen the topic when a specific decision demands more.

## Timeline

A study month is four study weeks of seven hours, or 28 hours. After every three study months comes a review week for the quarterly review, a closed-book revisit of an old result, and catch-up. Each stage ends with a checkpoint week. One extra week before Stage 3 is reserved for refreshing that stage's materials. Holidays such as Lunar New Year add buffer weeks; they move the dates, not the work.

That gives 212 study weeks plus about 23 review, checkpoint, and refresh weeks, or about four and a half years before holidays. Reading, exercises, coding, replication, and writing all count toward the 1,484 study hours. Hours in review and checkpoint weeks are logged like any other week, so the tracked total ends a little above each stage's target.

| Stage | Study months | Hours | Focus | Side project | Check at the end |
| --- | --- | ---: | --- | --- | --- |
| 1. Shared statistical foundations | 1–13 | 364 | Mathematical tools, probability, frequentist inference, regression, Bayesian modeling, and statistical learning | Statistical Intuition Gallery | Can derive, simulate, and diagnose the core results of inference |
| 2. Causal inference and experimentation | 14–28 | 420 | Randomized experiments, identification, observational and quasi-experimental designs, surrogates, sequential and adaptive decisions, heterogeneity, and interference | Small-sample experiment decision tool | Can design, monitor, and defend a low-traffic experiment |
| 3. AI evaluation and measurement | 29–43 | 420 | Validity, sampling, uncertainty, raters and judges, efficient benchmarks, agents, and offline-to-online validation | Agent evaluation with error bars | Can defend an offline comparison and design its online validation |
| 4. Practical business applications | 44–46 | 84 | Forecasting, pricing, and retention | Three business decision memos | Can make and qualify a recommendation in each setting |
| 5. Replication and integration | 47–53 | 196 | Four paper replications and a three-month capstone | Measuring the Business Value of AI Agents | Can defend a deployment decision and say what evidence would reverse it |
| **Total** | **53 study months** | **1,484** | | | |
| Continuing study | After month 53 | Ongoing | Frontier reading and product development | One prototype per quarter | Quarterly review with prospective users |

Month numbers in this plan count study months, not calendar months. If I miss a core checkpoint, I will use the next review week to repair the specific gap and try again. If I still cannot do it independently, I will extend that stage. The weekly hours stay at seven; the end date moves instead.

## Learning method and weekly rhythm

| Slot | Hours | Default activity |
| --- | ---: | --- |
| Monday–Thursday | 4 | Read one targeted section, derive the key equation, work one or two exercises, and build a simulation that checks the result. |
| Friday | 1 | Watch the matching lecture, or read a paper or technical essay. Record its main claim, design, assumption, and most informative figure. |
| Saturday–Sunday | 2 | Extend the stage project, run a check, and write up the result. |

About one of the four Monday–Thursday hours goes to pen-and-paper exercises from the main text. Exercises are what turn reading into theory I can use without the book.

### A repeatable four-week month

| Week | Question | Output |
| --- | --- | --- |
| 1 | What is the key result, and what am I trying to estimate or decide? | The derivation in my own notation, two or three textbook exercises, and a one-paragraph problem statement with a simple baseline |
| 2 | Does the method work when its assumptions hold? | A reproducible simulation with a known answer that checks the derivation |
| 3 | What breaks when one assumption fails? | A second simulation and a comparison figure |
| 4 | What would I tell a decision-maker? | A short note, clean code, and the month's key derivation redone from memory |

### Six practices

1. **Simulate first.** Write my expected result before running code. Track bias, interval coverage, or decision loss across repetitions. For continuous, exactly calibrated tests under a simple null, check uniform p-values. Repeat with a discrete test and explain the difference.
2. **Use one figure per idea.** Give a 30-second explanation that includes the unit, comparison, uncertainty, and one caveat. Publish one small piece each month by reusing this work.
3. **Read papers in three passes.** I use an adaptation of Keshav's [How to Read a Paper](https://cs.uwaterloo.ca/~brecht/courses/Perf-Eval-Shared/readings/keshav-paper-reading.pdf). First identify the question and headline result. Then trace the design and assumptions. Finally reproduce one figure or estimate and perturb one choice. Reserve the third pass for selected papers.
4. **Derive the core results.** Reconstruct the derivation that explains why each core method works, then check it by simulation. Keep Casella and Berger's *Statistical Inference* as the reference for any derivation I cannot reconstruct. The derivations I should be able to redo from memory:
   - *Stage 1:* the law of total variance and the design effect, the delta method, Fisher information and the asymptotic normality of maximum likelihood, least squares as a projection, the sandwich variance, a conjugate posterior update, and the bias–variance decomposition.
   - *Stage 2:* Neyman's variance for a difference in means, a randomization test, the unbiasedness of inverse probability weighting, the influence function and double robustness of the augmented estimator, the Wald estimator for the complier effect, difference-in-differences under parallel trends, Ville's inequality for a confidence sequence, and the expected value of sample information.
   - *Stage 3:* the Horvitz–Thompson estimator, the Spearman–Brown formula, a generalizability coefficient, the item response curve and item information, the Bradley–Terry likelihood, prediction-powered inference as an augmented estimator, and the rank argument behind conformal coverage.
5. **Use AI as a teaching assistant, but design the simulations myself.** Ask for hints, explanations of derivations, practice problems, counterexamples, and code review. I choose the data-generating process, write the estimand, and explain the result independently. Verify claims against the original paper or book.
6. **Keep the work reproducible.** Save a README, environment file, data source or generator, seed, and one command to regenerate the main result. For AI evaluations, also save model versions, prompts, decoding settings, scoring rules, and run dates.

**Reading budget.** The first source in each row is the starting point. Read only the relevant sections. A second source provides a worked example or a different explanation. In Stage 1, Friday is for the lecture that matches the week's chapter or the classic paper listed in the month; once a month, read the first pass of one causal or AI evaluation paper to keep both tracks in view. From Stage 2, use Friday for two to four first passes per month. A replication replaces the usual weekend project work. In dense months, implement one method end to end and use the others as comparisons. Return to them in the replication stage if a core checkpoint exposes a gap.

Chapter numbers follow the editions named here. If an edition differs, go by the topic. Check editions, prices, and links when acquiring materials.

## Stage 1 — Shared statistical foundations (months 1–13)

The goal is to rebuild inference on a solid footing: derive the core results, check them through simulation, and learn enough predictive modeling to use causal machine learning responsibly. For the week-by-week schedule, see the [Stage 1 schedule](stage1-schedule.md).

**Main materials.** Wasserman's [All of Statistics](https://www.stat.cmu.edu/~larry/all-of-statistics/) (AoS); Blitzstein and Hwang's *Introduction to Probability*, second edition (B&H, free online); Aronow and Miller's *Foundations of Agnostic Statistics*; McElreath's *Statistical Rethinking*, second edition (SR), with [selected lectures and code](https://github.com/rmcelreath/stat_rethinking_2025); and James et al.'s [An Introduction to Statistical Learning with Applications in Python](https://www.statlearning.com/) (ISLP). Casella and Berger stay as a reference.

| Month | Topic | Materials | Practical output |
| --- | --- | --- | --- |
| 1 | Linear algebra, calculus, and optimization for statistics | 3Blue1Brown, *Essence of Linear Algebra* and selected *Essence of Calculus* videos. Deisenroth, Faisal, and Ong, [Mathematics for Machine Learning](https://mml-book.github.io/), selected sections of chapters 3–5 and 7 (projections, matrix decompositions, vector calculus, optimization) | Apply matrices to a grid and confirm that the determinant scales area. Fit a line by projecting onto the column space and check that the residual is orthogonal to it. Minimize the same loss by gradient descent with a numerically checked gradient. |
| 2 | Probability: joint distributions, conditional expectation, and variance decomposition | B&H, chapters 7 and 9 in depth, chapters 2–6 for rusty topics. Friday: Harvard Stat 110 lectures | Generate support tickets clustered by customer. Derive the design effect from the law of total variance and show why 1,000 tickets can carry less information than 1,000 independent customers. |
| 3 | Inequalities, convergence, the central limit theorem, and the delta method | AoS, chapters 4–6. B&H, chapter 10, as a second explanation | Measure how fast means of skewed outcomes such as handling time become approximately normal. Derive a ratio metric's delta-method standard error and check it against the simulated truth. Compare Chebyshev and Hoeffding bounds with the true tail probability. |
| 4 | Plug-in estimation, the bootstrap, and Monte Carlo methods | AoS, chapters 7–8 and 24 (simulation methods). Friday: Efron, "Bootstrap Methods: Another Look at the Jackknife" (1979), first pass | Compare row and customer bootstraps and estimate their coverage over repeated samples. Estimate a rare failure rate by importance sampling and compare its variance with plain Monte Carlo. |
| 5 | Likelihood, Fisher information, and numerical estimation | AoS, chapter 9. Casella and Berger, as a reference | Write the log-likelihood of a logistic regression and maximize it with Newton's method, working in log space. Compare Fisher-information standard errors with the simulated sampling distribution, and find how small a sample must be before the normal approximation fails. |
| 6 | Tests, p-values, power, and multiple testing | AoS, chapter 10. ISLP, chapter 13. Friday: Greenland et al., "Statistical tests, P values, confidence intervals, and power: a guide to misinterpretations" (2016) | Build power curves for a binary outcome. Compare fixed-horizon testing with repeated unplanned looks. Compare Bonferroni with Benjamini–Hochberg on 20 metrics with no effect. |
| 7 | Regression and estimating equations: least squares, robust and clustered standard errors, and influence | AoS, chapter 13. Aronow and Miller, chapters 3–4. Stefanski and Boos, "The Calculus of M-Estimation" (2002). [M-estimation with applied examples](https://doi.org/10.1093/ije/dyae030) | Derive the sandwich variance for least squares. Simulate heteroskedastic, clustered support data and compare the coverage of classical, robust, and cluster-robust standard errors. Re-derive the ratio metric's standard error as an M-estimator and identify a single observation's influence. |
| 8 | Bayesian inference: posteriors, sampling, and linear models | SR, chapters 1–4. AoS, chapter 11, for the frequentist properties of Bayesian procedures. Friday: matching McElreath lectures | Estimate a resolution rate with a beta-binomial update and check prior sensitivity. Run a prior predictive check and fit a regression for handling time. Compare the repeated-sampling coverage of a credible interval and a confidence interval. |
| 9 | Spurious association, causal graphs, overfitting, and interactions | SR, chapters 5–8 | Generate data from a DAG and watch coefficients change with the adjustment set. Explain a collider example. Compare in-sample fit, cross-validation, and PSIS on polynomial models. Recover an effect that exists only in some customer segments. |
| 10 | MCMC and generalized linear models | SR, chapters 9–12 | Write a Metropolis sampler and compare its diagnostics with PyMC's sampler. Fit a logistic model and a count model, interpret effects on the outcome scale, and simulate predictions. |
| 11 | Multilevel models, measurement error, missing data, and Bayesian workflow | SR, chapters 13–15, plus one example from chapter 16. Gelman et al., [Bayesian Workflow](https://arxiv.org/abs/2011.01808) | Compare pooled, separate, and hierarchical estimates for small customer segments, and check prediction for a new segment. Show how ignoring measurement error in a covariate biases its coefficient. |
| 12 | Prediction: bias and variance, classification, regularization, trees, and ensembles | ISLP, chapters 2–4, 6, and 8. Friday: Breiman, "Statistical Modeling: The Two Cultures" (2001) | Compare logistic regression, a regularized model, and one tree ensemble for ticket escalation. Set an error cost before choosing a threshold. |
| 13 | Resampling, grouped splits, calibration, scoring rules, leakage, and distribution shift | ISLP, chapter 5. Gneiting and Raftery, "Strictly Proper Scoring Rules, Prediction, and Estimation" (2007), first two passes. Revisit SR, chapter 7 | Compare random and customer-level splits. Plot calibration, compare log and Brier scores, and evaluate a frozen model on a later cohort. Save out-of-fold predictions for the cross-fitting month in Stage 2. |

**Side project — Statistical Intuition Gallery.** Publish at least one small piece a month. Six interactive demonstrations are required: clustered observations and the design effect (month 2), bootstrap coverage (month 4), power and peeking (month 6), classical versus robust standard errors (month 7), partial pooling (month 11), and prediction under leakage (month 13). Add an AI example in month 7. Use the same sample of tasks to compare two simulated agents, then show how ignoring the pairing changes the uncertainty estimate. In Stage 2, revisit this comparison with delayed outcomes, repeated users, and a stopping rule. In Stage 3, it becomes the core of the agent evaluation.

**Checkpoints at the end of month 13**

- [ ] Without a template, simulate power and sample size for an A/B test. Report the baseline rate, minimum worthwhile effect, error rates, and independent unit.
- [ ] Derive the design effect for clustered observations from the law of total variance and confirm it by simulation.
- [ ] Explain why the maximum likelihood estimator is approximately normal and what Fisher information measures. Derive a delta-method approximation and show a setting where it is unreliable.
- [ ] Derive the sandwich variance for least squares and show when classical, robust, and cluster-robust standard errors give different coverage.
- [ ] Interpret a confidence interval, a credible interval, and a predictive interval for the same business problem.
- [ ] Fit a hierarchical model in PyMC or Stan, inspect diagnostics, and check predictions against data.
- [ ] Build a leakage-free evaluation and explain why ranking performance and calibration can disagree.
- [ ] Reproduce the gallery from a clean session and explain one failed assumption without consulting my notes.

## Stage 2 — Causal inference and experimentation (months 14–28)

I want to answer "What would happen if we did X?" and decide whether another week of data is worth the wait. I will keep three questions separate. What effect do I want? What features of the design identify it? Which estimator and uncertainty calculation fit that design? Each design gets its theory before its simulation.

**Main materials.** Imbens and Rubin's *Causal Inference for Statistics, Social, and Biomedical Sciences* (I&R) for the theory of randomized experiments, Hernán and Robins' [Causal Inference: What If](https://miguelhernan.org/whatifbook) for identification, Huntington-Klein's [The Effect](https://theeffectbook.net/) for research design, Kohavi, Tang, and Xu's *Trustworthy Online Controlled Experiments* for implementation, and Chernozhukov et al.'s [Applied Causal Inference Powered by ML and AI](https://causalml-book.org/) for machine-learning-based estimation. Use Montgomery's *Design and Analysis of Experiments* for blocked and factorial designs, Aronow and Miller, chapter 7, as a second explanation of identification, and Cunningham's *Causal Inference: The Mixtape* for additional examples.

| Month | Topic | Materials and further reading | Practical output |
| --- | --- | --- | --- |
| 14 | Potential outcomes, estimands, and randomized experiments | I&R, chapters 1 and 3–6. *What If*, chapters 1–2. Friday: Holland, "Statistics and Causal Inference" (1986) | Define the unit, treatment, outcome, and intention-to-treat estimand for offering an AI assistant. For a fixed finite population, compare Fisher's randomization test, Neyman's conservative variance, and the true randomization variance. |
| 15 | Precision by design: regression adjustment, blocking, pairing, factorial designs, and power | I&R, chapters 7 and 9–10. Lin, "Agnostic Notes on Regression Adjustments to Experimental Data" (2013). Montgomery, sections on blocks and two-level factorials | Design a blocked 2 × 2 test of agent access and training. Compare the difference in means, Lin's adjusted estimator, and blocking on precision. Estimate power for a main effect and the interaction, and run a randomization test consistent with the design. |
| 16 | Online experiments: metrics, logging, sample ratio mismatch, ratio metrics, novelty, and variance reduction | Kohavi et al. Deng et al., [CUPED](https://ai.stanford.edu/~ronnyk/2013-02CUPEDImprovingSensitivityOfControlledExperiments.pdf). Deng, Knoblich, and Lu, "Applying the Delta Method in Metric Analytics" (2018) | Run an A/A simulation with a logging bug and detect the sample ratio mismatch. Analyze a per-session ratio metric under user-level randomization. Add a pre-treatment covariate for variance reduction and show that it targets the same effect as month 15's regression adjustment. |
| 17 | Causal graphs, confounding, selection, and target trial emulation | *What If*, chapters 6–8 and 22. Hernán and Robins, "Using Big Data to Emulate a Target Trial When a Randomized Trial Is Not Available" (2016). Pearl, Glymour, and Jewell, *Causal Inference in Statistics: A Primer*, chapters 2–3, as a second explanation | Draft a target trial for AI-assistant adoption from observational data: eligibility, time zero, treatment strategies, follow-up, and the causal contrast. Draw competing DAGs and defend an adjustment set under each. Misalign time zero and measure the resulting immortal-time bias. |
| 18 | Standardization, weighting, matching, and overlap | *What If*, chapters 11–13 and 15. *The Effect*, matching chapter | Compare standardization, inverse probability weighting, and matching on simulated adoption data. Remove overlap and track the weights, the effective sample size, and the bias. |
| 19 | Influence functions, doubly robust estimation, cross-fitting, and sensitivity analysis | Hines et al., "Demystifying Statistical Learning Based on Efficient Influence Functions" (2022). Kennedy, [Semiparametric Doubly Robust Targeted Double Machine Learning: A Review](https://arxiv.org/abs/2203.06469). Chernozhukov et al., [Double/debiased machine learning](https://arxiv.org/abs/1608.00060). Cinelli and Hazlett, "Making Sense of Sensitivity" (2020) | Derive the augmented inverse probability weighted estimator from its influence function. Break the outcome model and the propensity model one at a time. Add cross-fitting with a flexible learner, reusing month 13's out-of-fold code. Omit a confounder and report how strong it would need to be to change the decision. |
| 20 | Noncompliance, instrumental variables, and regression discontinuity | I&R, chapters on one-sided and two-sided noncompliance. *The Effect*, IV and RD chapters. Cattaneo, Idrobo, and Titiunik, *A Practical Introduction to Regression Discontinuity Designs: Foundations* (2020). Friday: Angrist, Imbens, and Rubin (1996) | Offer the assistant at random but let agents choose whether to use it. Estimate the intention-to-treat and complier effects, then weaken the instrument and violate exclusion. Treat a fuzzy eligibility cutoff as an instrument at the threshold and stress-test the bandwidth. State whose effect each design identifies. |
| 21 | Difference-in-differences, staggered adoption, and event studies | *The Effect*, event study and difference-in-differences chapters. Roth et al., [What's Trending in Difference-in-Differences?](https://arxiv.org/abs/2201.01194) | Simulate a staggered rollout across support teams with effects that grow over time. Show how two-way fixed effects can mislead and compare a heterogeneity-robust estimator. Reproduce one published event-study figure and record how the conclusion moves when the comparison group changes. |
| 22 | Synthetic control and panel comparisons | Abadie, "Using Synthetic Controls" (2021). Arkhangelsky et al., "Synthetic Difference-in-Differences" (2021) | Estimate the effect of a launch in one region. Run placebo tests, change the donor pool, and compare synthetic control with synthetic difference-in-differences. |
| 23 | Surrogates, proxy metrics, and long-term effects | Athey et al., [Estimating Treatment Effects Using Multiple Surrogates](https://arxiv.org/abs/1603.09326), which introduces the surrogate index. VanderWeele, "Surrogate Measures and Consistent Surrogates" (2013). Kohavi et al., chapters on metrics and the overall evaluation criterion | Simulate a short-term metric that predicts 90-day retention and build a surrogate index. Add a direct treatment path that breaks surrogacy and produce a case where the treatment improves the surrogate but harms the outcome. Write down what an offline AI evaluation score would need to satisfy to serve as a surrogate. |
| 24 | Decision analysis for experiments: priors, loss functions, and expected regret | AoS, chapter 12. SR, chapters 2–3, as review. Clemen and Reilly, *Making Hard Decisions with DecisionTools*, decision trees and utility | Compare keeping A with shipping B under asymmetric losses. Vary the prior and the cost of a harmful rollout. Fit the prior to a simulated history of past experiments and show how the largest observed lifts shrink. |
| 25 | Sequential monitoring: group sequential designs and anytime-valid inference | Johari et al., [Always Valid Inference](https://pubsonline.informs.org/doi/10.1287/opre.2021.2135). Howard et al., [Confidence sequences](https://arxiv.org/abs/1810.08240). Ramdas et al., "Game-Theoretic Statistics and Safe Anytime-Valid Inference" (2023). Jennison and Turnbull, *Group Sequential Methods with Applications to Clinical Trials*, introductory chapters | Under a null and two alternatives, compare a fixed horizon, naive peeking, an alpha-spending design, and a confidence sequence. Report error rates, power, and time to decision. Derive Ville's inequality for a likelihood-ratio martingale and check it by simulation. |
| 26 | Value of information and adaptive allocation | Heath et al., [expected value of sample information](https://pmc.ncbi.nlm.nih.gov/articles/PMC8183576/). Russo et al., [Thompson sampling](https://arxiv.org/abs/1707.02038). Hadad et al., "Confidence Intervals for Policy Evaluation in Adaptive Experiments" (2021). Lattimore and Szepesvári, *Bandit Algorithms*, as a reference | Simulate one additional week and compare its expected decision benefit with delay and collection costs. Separately compare a bandit with equal allocation on cumulative reward, and show how a naive interval misbehaves after adaptive allocation. |
| 27 | Heterogeneous effects, targeting, and policy learning | *Applied Causal Inference Powered by ML and AI*, heterogeneous-effect chapters. Künzel et al., "Metalearners for Estimating Heterogeneous Treatment Effects" (2019). Wager and Athey, causal forests (2018). Athey and Wager, "Policy Learning with Observational Data" (2021) | Estimate an average effect with cross-fitting, then learn a targeting rule. Assess its value on untouched randomized data against treating everyone or no one, using a rank-weighted average treatment effect curve. |
| 28 | Interference, cluster-randomized designs, marketplaces, and switchbacks | Johari et al., [Experimental Design in Two-Sided Platforms](https://arxiv.org/abs/2002.05670). Bojinov, Simchi-Levi, and Zhao, "Design and Analysis of Switchback Experiments" (2023). Revisit the design effect from month 2 | Simulate support agents sharing a queue. Compare user, team, and time-block assignment. Identify spillovers, precision costs, and a plausible source of residual bias. |

### Side project — Small-sample experiment decision tool

Use a product with 1,000 daily active users as a planning case. Start with eligible new users per week, repeat visits, outcome delay, and the baseline event rate. Those details determine how quickly independent observations accrue. Build the tool in step with the months: design in months 14–16, decision analysis in month 24, monitoring in month 25, and the value of another week in month 26.

1. **Design the test.** Enter the baseline, minimum worthwhile effect, allocation unit, expected traffic, observation window, primary outcome, guardrails, and an optional pre-period covariate. Estimate power and duration under at least two traffic scenarios.
2. **Monitor the experiment.** Include a fixed-horizon option and one explicitly justified sequential option. Check sample ratio mismatch, missing outcomes, and repeated users before interpreting the result.
3. **Make the choice.** Calculate the expected loss of each rollout action. Simulate future data to estimate the value of another week, subtract its costs, and compare keeping A, shipping B, and collecting more data.
4. **Validate the tool.** Test a null effect, a worthwhile effect, harm, and a misspecified prior. Report how often each procedure makes the wrong decision and the average cost. Document the assumptions behind each guarantee.

Keep the Bayesian decision calculation and frequentist error guarantees separate. If I use Thompson sampling to allocate traffic, I must justify inference under that allocation before reporting an ordinary A/B interval.

**Optional extension.** Use the Criteo uplift dataset to practice targeting, or extend the month 21 replication. Pick one only if the core tool works.

**Checkpoints at the end of month 28**

- [ ] For an unfamiliar case, define the estimand, draw a DAG, and explain what would make the effect unidentified.
- [ ] Explain why an attribution report can differ from incremental impact. Give an example where controlling for one more variable increases bias.
- [ ] Derive Neyman's variance for a difference in means and the augmented inverse probability weighted estimator, and show double robustness by simulation.
- [ ] Design an experiment for 1,000 daily active users. Defend duration, allocation, sample-size assumptions, guardrails, and the stopping rule.
- [ ] Demonstrate the repeated-sampling behavior of the monitoring rule and separate it from the expected-loss calculation.
- [ ] Reproduce a quasi-experimental result and explain how a reasonable alternative analysis changes it.
- [ ] Explain when a short-term metric is a valid surrogate for a long-term outcome, and construct an example where it is not.
- [ ] Write a one-page decision memo that includes a credible reason to wait, stop, or decline to draw a conclusion.

## Stage 3 — AI evaluation and measurement (months 29–43)

The goal is to defend what an AI score means, how far it generalizes, and how to test its connection to business value. The months follow the life of an evaluation: understand the system, define what to measure, sample tasks, quantify uncertainty, assess raters and judges, make the benchmark efficient, and connect the score to outcomes. Throughout the stage, I will compare two models, prompts, or agent configurations on the same support tasks. I will keep tasks used to develop the rubric separate from the final evaluation sample.

### Refresh before starting this stage

AI evaluation changes quickly. This stage was planned in December 2026, more than two years before I will start it. **In the refresh week before month 29, review this stage's materials and the arrangement of its months, and update them wherever better materials or important new topics have appeared.**

- **What to check.** New textbooks, surveys, or course notes on AI evaluation methods that could replace a paper-based month. Topics that have become important, such as new kinds of agents, modalities, or evaluation targets. Methods that have become standard practice or have been shown to fail. Whether each cited paper has been superseded, critiqued, or failed to replicate. Whether the tools, benchmarks, and links still exist. New regulatory or documentation requirements for evaluating AI systems.
- **What usually stays.** The statistical core is stable: sampling, missing data, reliability, generalizability theory, item response theory, conformal prediction, and prediction-powered inference. Replace these only for a clearly better text.
- **What usually changes.** Materials marked *Refresh* in the table below: language-model and agent mechanics, judge methods, benchmark papers, and agent reliability. Replace them freely.
- **Rules for changes.** Keep seven hours a week. A new topic replaces a month or adds one; it never squeezes two topics into one month. Keep the side project's five steps and the intent of the checkpoints, and update their wording if the field's terms have changed. Record what changed and why in that quarter's review.
- **Midway check.** In the review week after month 36, check the *Refresh* items for months 37–43 again.

**Main materials (stable).** Lohr's *Sampling: Design and Analysis*, Little and Rubin's *Statistical Analysis with Missing Data*, Furr's *Psychometrics: An Introduction*, de Ayala's *The Theory and Practice of Item Response Theory*, Brennan's [Generalizability Theory](https://link.springer.com/book/10.1007/978-1-4757-3456-0), Angelopoulos and Bates' [A Gentle Introduction to Conformal Prediction](https://arxiv.org/abs/2107.07511), and Angelopoulos et al.'s [Prediction-Powered Inference](https://arxiv.org/abs/2301.09633). Read selected sections against the monthly task. Start with Wallach et al., [Evaluating Generative AI Systems Is a Social Science Measurement Challenge](https://proceedings.mlr.press/v267/wallach25a.html).

| Month | Topic | Materials and further reading | Practical output |
| --- | --- | --- | --- |
| 29 | How language models and agents work, for an evaluator | 3Blue1Brown, neural network and transformer videos. ISLP, chapter 10. *Refresh:* a current walkthrough of the chosen agent framework and one worked trace | Follow a support request through retrieval, generation, tool use, and verification. Record every source of randomness and build a failure taxonomy with a test for each step. Set up a harness that caches requests, outputs, and costs. |
| 30 | Constructs, validity, and rubric design | Wallach et al. Furr, validity chapters. Jacobs and Wallach, "Measurement and Fairness" (2021) | Define correct resolution as a construct. Write an anchored rubric with pass, fail, and ambiguous examples. List threats to validity, such as rewarding length instead of substance. |
| 31 | Sampling tasks: frames, stratification, clustering, weights, and external validity | Lohr, sections on probability samples, stratification, clusters, and unequal selection | Define the production population. Oversample rare, high-cost failures, then estimate both overall and stratum-specific performance with appropriate weights. |
| 32 | Error bars for evaluations: paired differences, clustered tasks, repeated runs, and power | *Refresh:* Miller, [Adding Error Bars to Evals](https://arxiv.org/abs/2411.00640). Review month 7 (cluster-robust errors) and Lohr on cluster sampling | Compare paired and unpaired intervals for two agents. Separate between-task variance from run-to-run variance with repeated runs. Resample task families rather than rows, and compute how many tasks are needed to detect a worthwhile difference. |
| 33 | Reliability and rater agreement | Furr, reliability chapters, including classical test theory and the Spearman–Brown formula | Pilot the rubric with several raters on examples with disagreements. Report raw agreement and an appropriate kappa or Krippendorff's alpha. Show how prevalence changes kappa and project reliability for more raters. |
| 34 | Missing labels, nonresponse, selection, and measurement error | Little and Rubin, missingness mechanisms and sensitivity analysis. Aronow and Miller, chapter 6. Review SR, chapter 15 | Compare voluntary ratings with an audit sample. Show how conclusions change if unobserved cases have systematically worse outcomes. |
| 35 | Variance components and generalizability theory | Brennan, generalizability and decision studies. Review month 11 (multilevel models) | Estimate variance components for tasks, raters, and repeated runs. Use a decision study to allocate a fixed budget across tasks, raters, and runs. |
| 36 | Latent variables: factor analysis and measurement invariance | Furr, dimensionality and scale evaluation. A worked example from a structural equation modeling text | Use simulated ratings to test whether correctness and helpfulness support one score. Examine whether the scale works similarly across languages. |
| 37 | Item response theory, differential item functioning, and efficient benchmarks | de Ayala, one- and two-parameter models. *Refresh:* Polo et al., [tinyBenchmarks](https://proceedings.mlr.press/v235/maia-polo24a.html) | Use a public or simulated model-by-item matrix with many models. Build a shorter evaluation and check score error and ranking error on models excluded from item selection. Flag items that behave differently across task types. |
| 38 | Paired preferences and rankings | *Refresh:* Chiang et al., [Chatbot Arena](https://arxiv.org/abs/2403.04132). Review month 5, since Bradley–Terry is a logistic model | Fit a Bradley–Terry model to multi-system comparisons and document the treatment of ties. Bootstrap rank intervals. Show how a non-random choice of which pairs get compared can bias a ranking. |
| 39 | LLM judges: validation, bias, and contamination | *Refresh:* Zheng et al., [Judging LLM-as-a-Judge](https://arxiv.org/abs/2306.05685), and one recent independent replication or critique | Blind model identity and reverse answer order. Vary verbosity while holding substance fixed. Check disagreements by task type against a held-out human audit. Test whether evaluation tasks leaked into training data. |
| 40 | Prediction-powered inference and human audit design | Angelopoulos et al., PPI. *Refresh:* Angelopoulos, Duchi, and Zrnic, "PPI++" (2023), and Zrnic and Candès, "Active Statistical Inference" (2024) | Estimate an average quality score using machine labels and a probability sample of human labels. Compare bias, interval width, and coverage with a human-only estimate and a naive automated average. Show that PPI has the form of the augmented estimator from month 19 with a known labeling probability, and find the judge quality at which it stops helping. |
| 41 | Conformal prediction, calibration, and distribution shift | Angelopoulos and Bates. Tibshirani et al., "Conformal Prediction Under Covariate Shift" (2019) | Build split-conformal intervals for handling time or prediction sets for routing. Check overall coverage and set size, then subgroups. Test a frozen scoring procedure on a later task mix and try weighted conformal prediction under covariate shift. |
| 42 | Agent reliability: repeated trials, tool failures, cost, and severe errors | *Refresh:* [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) and a recent empirical agent evaluation paper, such as Yao et al., "τ-bench" (2024) | Score final task state, cost, latency, and harmful failures. Compare success on a single attempt, on any of k attempts, and on all k attempts. Evaluate a retry policy. |
| 43 | From offline scores to business outcomes | Review month 23 (surrogates). *Refresh:* recent work comparing offline evaluations with deployment outcomes | Treat the offline score as a candidate surrogate. Simulate an offline win that does not improve resolution. Draft a randomized rollout protocol: unit, eligibility, primary outcome, guardrails, and analysis plan. |

### Side project — Agent evaluation with error bars

Compare two versions of a support agent on an explicitly defined task population. If running an agent is expensive, use saved outputs or public traces and label the resulting scope accurately.

1. **Define success.** Separate factual correctness, resolution, time, and cost. Give concrete pass, fail, and ambiguous examples. Record the cost of a severe error separately, and report rater reliability for the rubric.
2. **Design the sample.** Document task sources, inclusion probabilities, task families, and repeated trials. Reserve a human audit sample before inspecting final model performance.
3. **Estimate the difference.** Report a paired effect and interval, uncertainty by task type, and the number of independent units. Preserve dependence in resampling. Record judge disagreement and the human labeling budget.
4. **Audit shortcuts.** Compare human-only scoring, automated scoring, and a corrected estimate. Check whether the correction improves precision at the same human-label budget. Keep the simpler estimate when it performs better.
5. **Bridge to deployment.** State why an offline win could fail to improve real resolution rates. Specify the online outcome, randomization unit, observation period, and guardrails needed to find out.

**Checkpoints at the end of month 43**

- [ ] Given a leaderboard, identify the population, task mix, scoring rule, and missing uncertainty information.
- [ ] Defend the rubric with evidence about what it measures. Explain how two judges could agree and still reward the wrong behavior.
- [ ] Given a fixed budget, use a decision study to justify spending the next dollar on more tasks, additional raters, or repeated runs.
- [ ] Compute a paired interval that accounts for repeated runs and task families. Explain which sources of variation the interval includes.
- [ ] Explain what an item response model adds to a raw accuracy score and when a shortened benchmark misranks models.
- [ ] State the exchangeability assumption behind ordinary split-conformal marginal coverage and explain why a subgroup or a shifted population may have different coverage.
- [ ] Explain when PPI can help, how the human audit sample was selected, and when a corrected estimate loses precision. Connect it to the augmented estimator from Stage 2.
- [ ] Present an offline result and a separate study design for the agent's incremental business effect.

## Stage 4 — Practical business applications (months 44–46)

One question, one dataset, one baseline, and one short decision memo per month. Use the first two weeks for the minimum theory and a worked example, the third for independent analysis, and the fourth for validation and writing. Stop at the practical checkpoint.

| Month | Topic | Materials | Decision memo |
| --- | --- | --- | --- |
| 44 | Time series, seasonality, autocorrelation, dynamic regression, and rolling evaluation | Hyndman and Athanasopoulos, [Forecasting: Principles and Practice](https://otexts.com/fpp3/), sections on accuracy, time series regression, and ARIMA | **How much support capacity do we need next month?** Compare a seasonal naive forecast with one fitted model in rolling windows. Report forecast intervals and the cost of understaffing. |
| 45 | Price response, elasticity, willingness to pay, and discrete choice | Train, [Discrete Choice Methods with Simulation](https://eml.berkeley.edu/books/choice2.html), logit chapter. Phillips, *Pricing and Revenue Optimization*, price response. Review month 20 (instruments) | **What should we charge?** Fit a simple choice model with a no-purchase option. Compare expected contribution at three prices. Explain which price variation supports the estimate, why prices set in response to demand bias it, and propose a test. |
| 46 | Censoring, retention, survival curves, and customer lifetime value | ISLP, chapter 11. lifelines, [Estimating univariate models](https://lifelines.readthedocs.io/en/latest/Survival%20analysis%20with%20lifelines.html). Fader and Hardie's [customer-base notes](https://www.brucehardie.com/notes/) | **Is the higher-priced plan still attractive after churn?** Estimate a survival curve, calculate discounted contribution over a stated horizon, and vary the retention assumption. |

**Side project — Three business decision memos.** Use one fictional support product across all three analyses. Keep each memo to one page plus a linked notebook. Give a recommendation, its strongest assumption, a baseline comparison, and one observation that would reverse the decision.

**Checkpoints at the end of month 46**

- [ ] Backtest without using future information. Explain whether the fitted model improves the operational decision.
- [ ] Separate savings to the buyer, willingness to pay, and expected supplier profit. Explain why survey preferences may differ from actual purchases.
- [ ] Handle right censoring and distinguish observed subscription cancellation from inactivity in a repeat-purchase business.
- [ ] Recognize when to revisit mixed logit or conjoint design, a Cox model, BG/NBD, or a marketing mix model. Leave advanced extensions for a concrete project.

## Stage 5 — Replication and integration (months 47–53)

I will reproduce one central result from each of four papers, then use twelve study weeks to defend an integrated decision. Select each paper one month ahead. Prefer accessible data, a runnable baseline, modest compute, and a claim that matters to the capstone.

| Month | Topic | Reading or selection rule | Deliverable |
| --- | --- | --- | --- |
| 47 | Causal inference | A recent study using a credible comparison group, with public data and a clear estimand | Reproduce the main estimate. Change a comparison group, covariate set, or time window and explain the difference. |
| 48 | Experimentation | A paper on variance reduction, sequential inference, or interference with a reproducible simulation | Recreate one operating-characteristic curve. Stress-test delayed outcomes, clustering, or a lower baseline rate. |
| 49 | AI measurement | A paper on IRT, generalizability, task selection, or judge validity with item-level data | Recreate a score or ranking. Vary the task mix or rater design and identify which conclusions survive. |
| 50 | AI evaluation | A recent paper on agent reliability, judge bias, paired comparison, or human-assisted inference | Reproduce one comparison and recalculate its uncertainty under an alternative defensible dependence structure. |
| 51 | Capstone design and offline evidence | Use the best methods from Stage 3 and the replication notes | Freeze the rubric and audit sample, estimate the offline difference, and define the loss function before viewing online outcomes. |
| 52 | Capstone online study | Use the experiment tool and the predeclared protocol | Write the online protocol before assignment. Run it on authorized data or as a simulation with known effects, and analyze it with the right unit of inference. |
| 53 | Capstone decision | Use the three business memos | Deliver the analysis, decision memo, reproducibility package, and a short presentation answering the strongest objection. |

### Monthly replication protocol

- **Week 1.** Extract the claim, estimand, assumptions, data, and target figure. Set a tolerance for numerical agreement. Check data access before committing to a paper.
- **Week 2.** Recreate the central result using the authors' code when available. Record environment differences and discrepancies.
- **Week 3.** Implement the most important step independently or test it on known simulated data. Change one assumption or design choice.
- **Week 4.** Publish a concise replication note. Distinguish reproducing the published number, independently implementing the method, and checking robustness. Keep unresolved discrepancies visible.

### Capstone — Measuring the Business Value of AI Agents

**Decision.** A support team is considering an AI assistant. It can keep its current workflow, offer the assistant on selected cases, roll it out broadly, or gather more evidence. Which action has the best expected consequences?

| Workstream | Question | Evidence to produce |
| --- | --- | --- |
| Measurement | What counts as a resolved case? | A rubric with examples, rater reliability, an audit sample, and an analysis of disagreement and severe errors |
| Offline evaluation | Which system performs better on the intended mix of cases? | A paired estimate with uncertainty, robustness to task weights, and cost per successful resolution |
| Surrogacy | Does the offline win predict the business outcome? | The assumptions under which the offline score is a valid surrogate, and evidence for or against them |
| Online experiment | Does offering the assistant change what happens to customers? | A predeclared design and, where data exist, an intention-to-treat analysis with an appropriate unit of inference |
| Decision analysis | Is a plausible improvement worth the risk and cost? | Expected net benefit, a sensitivity analysis, the value of another week, and a rollout recommendation |
| Pricing | How much of the created value can the supplier capture? | Candidate prices, delivery costs, retention scenarios, and a plan to learn willingness to pay |

**Working protocol.** Start with resolution within seven days without reopening as a candidate primary outcome. Define eligibility and the denominator before assignment. Track serious mistakes, escalation, delayed resolution, and cost. If the assistant changes a shared queue or staff behavior, consider team-level assignment and plan power around the number of independent teams. Account for the seven-day outcome window before examining a cohort.

**Evidence boundary.** Use real randomized data only when available and authorized. Otherwise, implement the online study as a simulation with known effects and include a field protocol. Label observed, simulated, and assumed inputs separately. A plausible simulated return supports planning. It cannot establish realized business impact.

**Final deliverables**

- A two-page decision memo with a recommended action, uncertainty, costs, alternatives, and a reversal condition.
- A technical report covering measurement validity, sampling, identification, estimation, diagnostics, and limitations.
- A reproducible repository using shareable data or a synthetic substitute, with a command to regenerate the main tables and figures.
- A ten-minute presentation explaining how an offline win could coexist with a null or harmful business effect.

**Checkpoints at the end of month 53**

- [ ] Deliver the decision memo, technical report, reproducible repository, and presentation.
- [ ] Complete four replication reports, including discrepancies and one stress test per paper.
- [ ] Trace the final recommendation from raw observations to scores, estimates, uncertainty, and the decision rule.
- [ ] Defend one design choice in each specialty and describe a plausible design that would change the conclusion.
- [ ] Identify the largest remaining uncertainty, the most useful next study, and what I would pay to resolve it.

## Frontier reading and productizing methods (after month 53)

Keep the seven-hour week, with three hours for research and four for prototyping, user interviews, or writing. Each month, study one paper closely enough to reproduce its central result or explain a concrete barrier. Every quarter, turn the most useful idea into one small prototype.

| Source | Type | Emphasis |
| --- | --- | --- |
| arXiv stat.ME, stat.ML, econ.EM, and cs.CL | Preprints | New methods, measurement, evaluation, and independent critiques |
| Conference on Digital Experimentation (CODE@MIT) | Conference | Assignment, interference, operational metrics, and experimental infrastructure |
| KDD, WSDM, and ACM EC | Conferences | Applied experimentation, targeting, pricing, and market design |
| NeurIPS Datasets and Benchmarks, ICML, and ACL | Conferences and proceedings | Benchmark construction, agent evaluation, uncertainty, and validity |
| *Psychometrika* and *Journal of Educational Measurement* | Journals | Latent variables, raters, reliability, and adaptive assessment |
| *Marketing Science* and *Management Science* | Journals | Demand, experimentation, and decision-making |
| Engineering blogs from experimentation and AI teams | Field reports | Implementation details and failure reports to check against independent evidence |

### Turning methods into products

1. Interview three to five prospective users about the last decision they struggled to make. Ask how they currently handle uncertainty and what an error costs.
2. Choose one recurring obstacle, such as low traffic, expensive labels, or unreliable comparisons. Build the smallest prototype that changes a decision.
3. Compare it with the simplest existing workflow. Track time saved, cost, uncertainty, and errors. Study tools such as DoWhy, EconML, PyMC-Marketing, or Meridian only when relevant.
4. At the quarterly review, decide whether to continue, revise, or retire the prototype. Keep a brief written record of the evidence behind that decision.

## How much computer science to add

Use one main language. My default is Python with NumPy, pandas, SciPy, statsmodels, scikit-learn, PyMC, and ArviZ, in marimo notebooks. Use R or Stan directly when reproducing an author's example saves time. I will translate one representative model when translation helps me understand it.

| Item | Why it matters | When | Minimum useful exercise |
| --- | --- | --- | --- |
| Reproducible programming, Git, and testing | A result must survive a clean rerun | Month 1 onward | Generate a dataset, fit a model, and rebuild a figure from a fresh environment. |
| Numerical stability and optimization | Likelihoods and posterior computation can fail silently | Months 1 and 5–10 | Compare probabilities with log probabilities. Check one gradient numerically and inspect convergence. |
| SQL, joins, and event logs | Duplicated rows and late outcomes can distort estimates | Months 13–16 | Construct one row per randomized unit and reconcile assignment with outcome logs. |
| Computational complexity and vectorization | Simulations and repeated evaluations can consume the whole budget | As needed | Profile one bootstrap or Monte Carlo loop. Compare its runtime and memory use before and after a change. |
| Model APIs, caching, and agent traces | Repeated runs need versioning and cost controls | Month 29, before the first live AI evaluation | Save request settings, outputs, errors, and costs. Replay a scoring run without calling the model again. |
| Data handling and privacy | Public projects must protect users and respect permissions | Every stage | Publish a synthetic example, keep credentials out of the repository, and document permitted uses. |

I will study algorithms, production infrastructure, or model training in depth once a real bottleneck justifies the time.

## Links to my other studies

| Subject | Topics to read first | Where to use them |
| --- | --- | --- |
| Economics | Econometrics, industrial organization, demand, incentives, contracts, and behavioral economics | Months 14–28 and 45–53. Separate customer value, price response, and contract risk. |
| Social psychology | Experimental validity, construct definition, attitudes, response bias, and persuasion | Months 14–16 and 30–36. Pilot a rubric and challenge its interpretation. |
| Law | Privacy, data permissions, evidence, and applicable AI documentation requirements | Before collecting data or deploying a system, and at the Stage 3 refresh. Verify current requirements for the jurisdiction and use case. |
| Political science | Survey design, weighting, survey experiments, conjoint analysis, and policy evaluation | Months 17–22, 31, 34, and 45. Compare survey-based preferences with observed behavior. |

## Adjustment rules

- **Behind schedule.** Use review weeks first. Drop an optional reading or secondary model before cutting the derivation, exercises, simulation, assumption check, or project write-up.
- **Already comfortable with a topic.** Attempt its checkpoint and its key derivation without notes. If I pass, spend the remaining time on a harder failure case or on the weaker core track.
- **Stuck for more than a week.** Reduce the problem to a small example, find a second explanation, and return to the algebra once I can predict the result.
- **Busy week.** Read one section, run one small check, and leave a note with the next action. Move the unfinished work into a review week.
- **Missing data, expensive APIs, or no live experiment.** Use public examples, cached outputs, or simulation. State exactly which real-world question remains untested.
- **A paper is too large to reproduce.** Choose one figure or table with a clear estimand. If essential inputs are unavailable, record the barrier and select a reproducible paper.
- **A new business direction emerges.** For AdTech, add privacy-aware measurement and incrementality. For SaaS pricing, extend choice modeling and retention. For an evaluation product, extend rater design, drift monitoring, and audit sampling. Trade this against a breadth topic or optional reading.
- **Before Stage 3.** Run the refresh described at the start of Stage 3. Do not start month 29 with materials that have not been reviewed.
- **Every quarter.** Revisit one old result without notes. Review one portfolio artifact and answer the questions below. Reallocate the next quarter's hours based on the weakest answer.

### Quarterly review

- Which decision can I now make that I could not defend three months ago?
- Which derivation from the last quarter can I still reproduce without notes?
- Which assumption failed in a simulation, and how would I detect the problem in real data?
- Can someone else reproduce the result from my instructions?
- How much time went to reading, exercises, building, checking, and explaining? What will I change?
- What should I study more deeply, keep at practical depth, or deliberately postpone?

**First study session.** Create the week's notebook, apply a few 2 × 2 matrices to a grid of points, and plot the result. Before running the code, write down what I expect the determinant to say about area, and what should happen when it is zero.

**First session of month 2.** Simulate repeated support tickets from customers with different baseline resolution rates and plot the variation across customers. Before computing an interval, write down what I believe the independent unit is and why. Save that answer for comparison when I derive the design effect.
