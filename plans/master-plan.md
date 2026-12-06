# Statistics and Quantitative Analysis Learning Plan: Decision Science × AI Evaluation

Last updated: 2026-12-07 (months 22–24 readings left to choose later; based on the English translation of the 2026-11-26 version)

## Overview

The main track is decision science (causal inference and experimentation); the secondary track is AI evaluation and measurement. At one hour a day, the core content takes about two years, roughly 700 hours. After that the plan becomes long-term frontier reading and turning methods into products.

What this plan means by "research level": being able to read a frontier methods paper, reproduce its main analyses, and judge whether its assumptions hold in my own setting. Writing proofs is not required.

Design principles:

- **Problem-driven:** not tied to a type of industry, but to three problems that won't go away: does it work, can it be trusted, and how should it be priced.
- **Adjusted for a startup:** emphasis on small-sample experiments, Bayesian decision-making and sequential testing, rather than the big-company approach that relies on millions of users.
- **Intuition first:** see every important result with my own eyes in a simulation, and be able to read the notation in papers.
- **Accumulate work:** build one public side project per stage, serving both as portfolio and as a source of startup ideas.

## Timeline

Two years of foundations; from month 25 the plan moves to frontier reading and productization.

| Stage | Time | Approx. hours | Focus | Side project | Check at the end |
| --- | --- | --- | --- | --- | --- |
| 1: Rebuilding statistical inference | Months 1–6 | ~180 hours | Re-understand estimation, testing and Bayesian inference through simulation | Statistical Intuition Gallery | Can compute power and sample size by simulation |
| 2: Main track — causal inference and experimentation | Months 7–15 | ~270 hours | Quasi-experiments, online experiments, small-sample and sequential decisions | Small-sample experiment decision tool | Can design an experiment for a product with 1,000 daily active users |
| 3: Secondary track — AI evaluation and measurement | Months 16–24 | ~270 hours | Measurement theory, conformal prediction, LLM and agent evaluation | Agent evaluation with error bars | Can measure an agent's incremental effect on a business metric |
| 4: Frontier reading and productizing methods | Month 25 on | Ongoing | Read closely and reproduce one paper a month | One product prototype per quarter, with interviews of potential users | Quarterly review |

Each check corresponds to the checklist at the end of that stage. If a check isn't passed, extend that stage; don't move on.

## Learning method and weekly rhythm

Seven hours a week: about 4 hours of textbook reading plus simulation, 1 hour of papers, 2 hours of side project.

| Slot | Content |
| --- | --- |
| Mon–Thu | Read the textbook; after each concept, write a simulation that checks it |
| Fri | Read a paper or an extended article (Stage 1 may use videos instead) |
| Sat, Sun | Side project |

Six practices:

1. **Simulation first:** for every important result, ask "what happens when I generate fake data?" For example, under the null hypothesis p-values should be uniformly distributed, so write the code and plot it.
2. **One concept, one figure:** sum up each note with one figure and a 30-second spoken explanation. If I can't explain it, I don't understand it yet.
3. **Three-pass reading** (Keshav, "How to Read a Paper"):
   - First pass: only the abstract, figures and conclusion.
   - Second pass: understand the method, skipping derivations.
   - Third pass: reproduce the main result with a simulation or public data.

   Most papers only need the first two passes.
4. **Read formulas without proving them:** understanding means being able to say what each symbol means, where each assumption is used, and what the conclusion means intuitively.
5. **Use AI as a teaching assistant:** ask AI to explain derivations, set exercises and check code, but design the simulations myself.
6. **Publish one piece a month:** turn the month's most striking concept into a short essay or interactive simulation, building up a portfolio.

## Stage 1: Rebuilding statistical inference (months 1–6)

The goal is to re-understand frequentist and Bayesian inference through simulation, filling in the part that was weaker at university. Casella & Berger becomes a reference book rather than something read cover to cover.

For the week-by-week schedule, see the [Stage 1 schedule](stage1-schedule.md).

| Month | Topic | Materials |
| --- | --- | --- |
| Month 1 | Math intuition warm-up: matrices and projections, the geometric meaning of derivatives and integrals, a quick probability review | 3Blue1Brown, *Essence of Linear Algebra* (full series) and selected episodes of *Essence of Calculus*; the Seeing Theory interactive site; Blitzstein & Hwang, *Introduction to Probability*, only the distributions that feel rusty |
| Months 2–3 | Frequentist inference: the empirical distribution, the bootstrap, maximum likelihood, Fisher information, tests and p-values, power, multiple testing | Wasserman, *All of Statistics*, Part II (Statistical Inference), skipping proofs, one simulation per chapter |
| Months 4–6 | Bayes and regression: Bayesian updating, linear and generalized linear models, DAGs, multilevel models, MCMC | McElreath, *Statistical Rethinking*, 2nd edition, the whole book, with the author's free lecture videos on YouTube |

*Statistical Rethinking* discusses causality through DAGs and relies heavily on simulation, so it is the smoothest bridge into Stage 2.

**Side project: Statistical Intuition Gallery.** A set of public interactive simulations: the central limit theorem, the distribution of p-values under the null, power curves, the bootstrap. One of them shows how much false positives explode when you peek at an experiment's results midway, which connects directly to sequential testing in Stage 2.

**Checkpoints (end of month 6):**

- [ ] Without the book, can compute the power and required sample size of an A/B test by simulation
- [ ] Can explain the difference between a confidence interval and a Bayesian credible interval, and the common misreadings of each
- [ ] Can explain why the maximum likelihood estimator is asymptotically normal, and the intuitive meaning of Fisher information
- [ ] Can write a hierarchical model in PyMC or Stan and interpret the posterior distribution

## Stage 2: Main track — causal inference and experimentation (months 7–15)

The goal is to answer "what happens if we do X", and to make reasonable decisions even with a startup's small samples. Months 12–13 are weighted more heavily specifically because of the startup goal.

| Month | Topic | Main materials | Further papers |
| --- | --- | --- | --- |
| Months 7–9 | Causal inference foundations: potential outcomes, DAGs, matching and propensity scores, instrumental variables, difference-in-differences, regression discontinuity, synthetic control | Huntington-Klein, *The Effect* (free online edition) as the backbone; Hernán & Robins, *Causal Inference: What If*, for reference; Cunningham, *Causal Inference: The Mixtape*, for code examples | Roth et al., "What's Trending in Difference-in-Differences?"; Abadie, "Using Synthetic Controls" |
| Months 10–11 | Online experimentation in practice: metric design, sample ratio mismatch (SRM), variance reduction, novelty effects | Kohavi, Tang & Xu, *Trustworthy Online Controlled Experiments* | Deng et al., the paper that introduced CUPED, "Improving the Sensitivity of Online Controlled Experiments by Utilizing Pre-Experiment Data" |
| Months 12–13 | Small-sample and sequential decisions: Bayesian A/B testing and expected loss, sequential testing, Thompson sampling, value of information | Hubbard, *How to Measure Anything*, for the idea that measurement exists to reduce decision uncertainty | Johari et al., "Always Valid Inference"; Russo et al., "A Tutorial on Thompson Sampling" |
| Months 14–15 | Bridging to the frontier: heterogeneous effects and uplift, Double ML, experiments in two-sided marketplaces and under network interference | Chernozhukov et al., *Applied Causal Inference Powered by ML and AI* (free online edition) | Künzel et al., "Metalearners for Estimating Heterogeneous Treatment Effects"; Wager & Athey's causal forest paper; Johari et al., "Experimental Design in Two-Sided Platforms" |

**Side project (pick one or two of these three):**

1. **Small-sample experiment decision tool:** a Bayesian A/B test calculator for low-traffic startups. It outputs the expected loss of choosing B, and whether collecting one more week of data is worth it. This is itself a product prototype.
2. **Uplift modelling for AdTech:** use Criteo's public uplift dataset to compare meta-learners and causal forests, answering "whom should we show ads to?"
3. **Reproduce a quasi-experimental paper:** pick a difference-in-differences or synthetic control paper and reproduce its main results with the authors' public data.

**Checkpoints (end of month 15):**

- [ ] Given any business problem, can draw a DAG and state the assumptions needed to identify the causal effect
- [ ] Can design an experiment for a product with 1,000 daily active users, and explain how long to run it and how to stop early
- [ ] Can read an experimental methods paper and reproduce its main analysis
- [ ] Can explain to a non-technical person why an attribution report is not the same as an incremental effect

## Stage 3: Secondary track — AI evaluation and measurement (months 16–24)

The goal is to design credible evaluations, with error bars, for AI products or agents, and to measure their causal effect on the business. This track ends by returning to the main one: outcome-based pricing needs exactly "evaluation × causality".

| Month | Topic | Main materials |
| --- | --- | --- |
| Months 16–17 | Intuition for machine learning and LLMs: neural networks, Transformers and attention, model evaluation and cross-validation | 3Blue1Brown's neural network series; James et al., *An Introduction to Statistical Learning with Python*, selected model-evaluation chapters |
| Months 18–19 | Measurement theory: reliability, validity, inter-rater agreement (Cohen's kappa, Krippendorff's alpha), an introduction to item response theory | Wallach et al., "Evaluating Generative AI Systems is a Social Science Measurement Challenge"; the measurement chapters of my social psychology studies |
| Months 20–21 | Uncertainty quantification: conformal prediction, using a small amount of human labelling to calibrate a large amount of AI labelling | Angelopoulos & Bates, "A Gentle Introduction to Conformal Prediction"; Angelopoulos et al., "Prediction-Powered Inference" |
| Months 22–24 | LLM and agent evaluation: error bars on evals, biases of LLM judges, pairwise comparison and the Bradley-Terry model, shrinking benchmarks with IRT, the causal effect of an agent after launch | Chosen in month 21, because this field turns over every couple of years. Candidates as of 2026: Miller, "Adding Error Bars to Evals"; Zheng et al., "Judging LLM-as-a-Judge"; Chiang et al., "Chatbot Arena"; Polo et al., "tinyBenchmarks" |

**Side project: agent evaluation with error bars.** Pick a concrete task (for example customer-support replies, or a data-analysis agent) and compare two models or two prompts:

- Use a small amount of human labelling plus LLM scores to estimate win rates and confidence intervals with prediction-powered inference
- Measure agreement between the LLM judge and human ratings, and find the kinds of questions where the judge goes wrong
- Write it up as a technical article; the topic itself may also be a startup direction

**Checkpoints (end of month 24):**

- [ ] Looking at any AI leaderboard, can point out what uncertainty information it is missing
- [ ] Can design an LLM judge and measure its agreement with human ratings
- [ ] Can use conformal prediction to produce prediction intervals with a coverage guarantee for any model
- [ ] Can design an experiment to measure an AI agent's incremental effect on a business metric

## Stage 4: Frontier reading and productizing methods (month 25 onward)

After the core content, read closely and reproduce one paper a month, while turning mature methods into product prototypes. The week becomes 3 hours of papers and 4 hours of prototyping or writing.

| Source | Type | Emphasis |
| --- | --- | --- |
| arXiv stat.ME, econ.EM, stat.ML | Preprints | The latest statistical and econometric methods |
| CODE@MIT (Conference on Digital Experimentation) | Conference | Experimentation methods in tech |
| Applied papers at KDD and WSDM | Conference | Industry experimentation and measurement practice |
| ACM EC | Conference | Pricing, auctions, market design |
| NeurIPS Datasets and Benchmarks | Conference | AI evaluation methods |
| Marketing Science, Management Science | Journals | Quantitative research in marketing and operations |
| Tech blogs of Netflix, Airbnb, Uber, Booking.com | Blogs | How methods are put into practice inside companies |

How to turn methods into startup ideas:

- **Look for methods "only big companies can use":** when a method solves a problem most companies share but needs an expert to apply, that's a product opportunity. Experimentation platforms, marketing mix modelling tools and AI evaluation tools all started this way.
- **One prototype per quarter:** pick a method, build a minimum usable version, and interview 3–5 potential users.
- **Start from open-source tools:** PyMC-Marketing and Google Meridian (marketing mix models), EconML and DoWhy (causal inference). First understand their design, then look for the problems they don't solve.

## How much computer science to add

No dedicated study of data structures and algorithms is needed. This path doesn't use competitive-programming-level knowledge; if a product needs a high-performance system, that's an engineering problem for a technical co-founder. Pick up the four items below when they come up.

| Item | Why it's needed | When | Materials |
| --- | --- | --- | --- |
| Numerical stability | Products of probabilities underflow; you need log-likelihoods and tricks like log-sum-exp | Stage 1, when writing likelihood functions or MCMC | Look it up when needed |
| Optimization and automatic differentiation | Maximum likelihood, Bayesian inference and machine learning all rely on it | Between Stages 1 and 2 | 3Blue1Brown's gradient descent video; PyTorch or JAX docs |
| Intuition for computational complexity | Judging whether a method can run on a million rows | Stage 2, when meeting large data | Bhargava, *Grokking Algorithms*, selected chapters, about two weeks |
| How LLMs and agents work | You need to know how it fails before evaluating it | Start of Stage 3 | 3Blue1Brown's neural network series |

## Links to my other studies

Each of the four other subjects I'm studying maps to part of this plan. Reading related topics in the same period makes each reinforce the other.

| Subject | Topics to read first | Stages |
| --- | --- | --- |
| Economics | Econometrics, industrial organization (pricing, platforms), auctions and market design, behavioral economics | 2, 4 |
| Social psychology | Experimental design and threats to validity, measurement theory, attitudes and persuasion | 2, 3 |
| Law | Privacy law, AI regulation (e.g. the EU AI Act) and what it requires of evaluation and documentation, statistical evidence in court | 3, 4 |
| Political science | Survey methods, survey experiments, conjoint analysis, policy evaluation | 2 |

Conjoint analysis, common in political science, is also the main tool SaaS pricing research uses to measure willingness to pay.

## Adjustment rules

The timeline is an estimate, and falling behind is normal. What matters is not skipping foundations and not breaking the rhythm.

- **Behind:** extend that stage, but don't compress Stage 1. If inference isn't solid, reading papers later will keep getting stuck.
- **Stuck for more than a week:** switch to a book or video that explains it differently, or confirm the conclusion by simulation first and come back to the derivation later.
- **Busy weeks:** do only the minimum unit: read one section, write one simulation. Keeping the rhythm unbroken matters more than any single week's progress.
- **If I decide on AdTech:** after Stage 3, insert a "privacy and measurement" module: differential privacy, synthetic data, and measurement methods for data clean rooms.
- **If I decide on SaaS pricing:** add conjoint analysis, discrete choice models and retention analysis to Stage 2.
- **Quarterly review:** check against each stage's checkpoints and decide whether to continue, extend or adjust.

Books are listed by author and title from memory; check the edition, and whether it is free, when you get it.
