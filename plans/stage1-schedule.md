# Stage 1 Schedule: Shared Statistical Foundations (Weeks 1–58)

Week 1 starts on 2026-12-14 (Monday); if I start late, everything shifts back. About 7 hours a week:

- Monday to Thursday: read the textbook, derive the key result, work one or two exercises (about an hour a week), and do the simulation exercises.
- Friday: the matching lecture, or the paper listed for the week.
- Weekend: work on the side project.

Stage 1 is 13 study months of four weeks each (52 study weeks), plus:

- a buffer week over Lunar New Year (week 9);
- a review week after every three study months (weeks 14, 27, 40 and 53): run `/quarterly-review`, redo one old result without notes, and catch up;
- a checkpoint week at the end (week 58).

Each month follows the plan's four-week pattern: derive the key result and state the problem, check it by simulation, break one assumption, then write a short note and redo the derivation from memory. Checkpoint numbers refer to the Stage 1 checklist in the [master plan](master-plan.md); each is first attempted in the week marked, and any not yet passed are retaken in week 58.

## Before starting

Before week 1, spend an hour or two getting the materials and environment ready, so that each week is just reading and writing.

| Item | Content | How to get it |
| --- | --- | --- |
| Textbook | Deisenroth, Faisal & Ong, *Mathematics for Machine Learning*, selected sections in weeks 2–4 | Free online edition |
| Textbook | Blitzstein & Hwang, *Introduction to Probability*, 2nd edition, weeks 5–8 and 10 | Free online edition |
| Textbook | Wasserman, *All of Statistics*, weeks 10–31 and 34–35 | Buy or borrow from a library |
| Textbook | Aronow & Miller, *Foundations of Agnostic Statistics*, from week 28 (used again in Stages 2 and 3) | Buy or borrow |
| Textbook | McElreath, *Statistical Rethinking*, 2nd edition, from week 32 | Buy |
| Textbook | James et al., *An Introduction to Statistical Learning with Applications in Python*, week 25 and from week 49 | Free online edition |
| Reference | Casella & Berger, *Statistical Inference*, for derivations I cannot reconstruct | Library |
| Videos and sites | 3Blue1Brown, Harvard Stat 110 lectures, StatQuest, McElreath's lectures | Free |
| Programming environment | Python with NumPy, SciPy, pandas and matplotlib; PyMC and ArviZ before week 32 (`uv sync --group bayes`); statsmodels before week 28; scikit-learn before week 49 | uv |
| Rethinking code | The book's examples are in R; the community has PyMC and NumPyro ports | GitHub |
| Notes | One notebook a week: derivation, simulation code, one figure, a three-sentence explanation | marimo |

Chapter numbers follow the 2004 edition of *All of Statistics*, the 2nd editions of *Introduction to Probability* and *Statistical Rethinking*, and the first edition of *ISLP*; if your edition differs, go by the topic listed in the table.

## Month 1 (weeks 1–4): Linear algebra, calculus, and optimization

This month is mostly videos and short readings. The aim is to rebuild geometric intuition, see least squares as a projection, and form the habit of writing a simulation for every concept learned.

| Week (start) | Topic | Reading and videos | Simulation exercise | Side project | Status |
| --- | --- | --- | --- | --- | --- |
| 1 (12/14) | Linear algebra intuition (I) | 3Blue1Brown, *Essence of Linear Algebra*, first half: vectors, linear transformations, matrix multiplication, determinants, inverse matrices and null space, dot products | Use NumPy to apply a few 2×2 matrices to a grid and plot the result; confirm that the determinant is the factor by which area scales | Open the repo; choose the tool for interactive pages | Not started |
| 2 (12/21) | Linear algebra intuition (II) and projections | *Essence of Linear Algebra*, second half: change of basis, eigenvectors; *Mathematics for Machine Learning* ch. 3: inner products, orthogonality, orthogonal projections | Multiply a vector by the same matrix again and again and watch it turn toward the dominant eigenvector; project a vector onto a line and onto a plane and check that the residual is orthogonal | First page: how matrices transform space (warm-up) | Not started |
| 3 (12/28) | Calculus and gradients | *Essence of Calculus*, selected: derivatives, chain rule, integrals, Taylor series; *Mathematics for Machine Learning* ch. 5, selected: partial derivatives, gradients, gradients of vectors and matrices | Compare the error of Taylor expansions of different orders; check an analytic gradient of a squared-error loss against finite differences | Draft a page: least squares as a projection | Not started |
| 4 (1/4) | Least squares and optimization | *Mathematics for Machine Learning* ch. 7, gradient descent; ch. 4, eigendecomposition and SVD, skimmed; derive the normal equations | Fit a line by projecting onto the column space and confirm that the residual is orthogonal to it; minimize the same loss by gradient descent and see how the step size matters; redo the normal-equation derivation from memory | Page: least squares as a projection | Not started |

## Month 2 (weeks 5–8): Probability

The backbone is *Introduction to Probability*: chapters 7 and 9 in depth, chapters 2–6 only for rusty topics. On Fridays, watch the matching Stat 110 lecture. Week 9 falls over Lunar New Year and is a buffer.

| Week (start) | Topic | Reading and videos | Simulation exercise | Side project | Status |
| --- | --- | --- | --- | --- | --- |
| 5 (1/11) | Probability refresh | B&H ch. 2–4, for rusty topics: conditional probability, random variables, expectation; Friday: Stat 110 lecture | Simulate support tickets from customers with different baseline resolution rates and plot the variation across customers; before computing anything, write down what the independent unit is and why | Set up the gallery home page | Not started |
| 6 (1/18) | Joint distributions and covariance | B&H ch. 5–6 skimmed; ch. 7: joint distributions, covariance and correlation | Generate correlated variables and check the formula for the variance of a sum; construct a pair with zero correlation that is not independent | Page: covariance and the variance of a sum | Not started |
| 7 (1/25) | Conditional expectation | B&H ch. 9: conditional expectation, Adam's law, Eve's law; Friday: Stat 110 lecture on conditional expectation | Approximate E[Y\|X] with group means; on the ticket data, check that total variance equals the mean within-customer variance plus the variance of customer means | Draft a page: clustered observations | Not started |
| 8 (2/1) | Clustered data and the design effect, checkpoint 2 | B&H ch. 9 exercises; derive the design effect from the law of total variance | Compare the simulated variance of the mean resolution rate with the design-effect formula as tickets per customer and the within-customer correlation change; revisit week 5's answer about the independent unit | Page: clustered observations and the design effect | Not started |
| 9 (2/8) | Buffer (Lunar New Year) | Catch up on chapters that fell behind, or just watch videos | Finish any exercises not yet done | Rest | Not started |

## Month 3 (weeks 10–13): Inequalities, convergence, the CLT, and the delta method

The backbone is *All of Statistics* ch. 4–6, with *Introduction to Probability* ch. 10 as a second explanation. Week 14 is the first review week.

| Week (start) | Topic | Reading and videos | Simulation exercise | Side project | Status |
| --- | --- | --- | --- | --- | --- |
| 10 (2/15) | Inequalities and the law of large numbers | AoS ch. 4: Markov, Chebyshev, Hoeffding; ch. 5, first half: types of convergence, law of large numbers; B&H ch. 10 | Compare Chebyshev and Hoeffding bounds with the true tail probability of a sample mean; watch running means converge for light- and heavy-tailed distributions, and fail for a Cauchy | Page: when the law of large numbers fails | Not started |
| 11 (2/22) | The central limit theorem | AoS ch. 5, second half: central limit theorem, Slutsky's theorem; Friday: 3Blue1Brown on the central limit theorem | How large a sample a skewed outcome such as handling time (exponential, log-normal) needs before its mean is approximately normal; compare with a binary outcome | Page: central limit theorem (choose the population and sample size) | Not started |
| 12 (3/1) | The delta method and estimation basics | AoS ch. 5, delta method; ch. 6: statistical models, bias, standard error, mean squared error, confidence intervals | Derive the delta-method standard error of a ratio metric (resolved tickets per contact, per customer) and check it against the simulated sampling distribution | Draft an article: why sample means look normal | Not started |
| 13 (3/8) | When the approximations fail | AoS ch. 5–6 exercises; redo the delta-method derivation from memory | Find a setting where the delta-method approximation is unreliable: a denominator near zero, a small sample, or heavy tails | Article: why sample means look normal, and when they don't | Not started |
| 14 (3/15) | Review week | `/quarterly-review`; redo one old result without notes | Finish any exercises not yet done | Tidy the earlier pages | Not started |

## Month 4 (weeks 15–18): Plug-in estimation, the bootstrap, and Monte Carlo

The backbone is *All of Statistics* ch. 7, 8 and 24.

| Week (start) | Topic | Reading and videos | Simulation exercise | Side project | Status |
| --- | --- | --- | --- | --- | --- |
| 15 (3/22) | Empirical distribution and plug-in estimation | AoS ch. 7: the empirical distribution function, plug-in estimators, statistical functionals | Simulate the actual coverage of the confidence band for the empirical distribution function; estimate the 90th percentile of handling time by plug-in | Page: empirical distribution function and confidence band | Not started |
| 16 (3/29) | The bootstrap | AoS ch. 8; Friday: StatQuest on the bootstrap | Bootstrap the standard error of the median; check the actual coverage of bootstrap confidence intervals in small samples | Draft a page: bootstrap coverage | Not started |
| 17 (4/5) | Bootstrapping clustered data | AoS ch. 8 exercises; Friday: Efron, "Bootstrap Methods: Another Look at the Jackknife" (1979), first pass | Compare row and customer bootstraps on the clustered ticket data; estimate their coverage over repeated samples | Page: bootstrap coverage | Not started |
| 18 (4/12) | Monte Carlo and importance sampling | AoS ch. 24: Monte Carlo integration, importance sampling | Estimate a rare failure rate by importance sampling and compare its variance with plain Monte Carlo; find a proposal distribution that makes things worse | Write the month's note | Not started |

## Month 5 (weeks 19–22): Likelihood and Fisher information

The backbone is *All of Statistics* ch. 9, with Casella & Berger as a reference.

| Week (start) | Topic | Reading and videos | Simulation exercise | Side project | Status |
| --- | --- | --- | --- | --- | --- |
| 19 (4/19) | Maximum likelihood (I) | AoS ch. 9, first part: method of moments, maximum likelihood, consistency, equivariance; Friday: StatQuest on maximum likelihood | Plot Poisson and Bernoulli log-likelihoods and watch them sharpen as the sample grows; compare the method of moments with maximum likelihood | Page: the likelihood function | Not started |
| 20 (4/26) | Fisher information and asymptotic normality | AoS ch. 9: Fisher information, asymptotic normality, efficiency; derive the Fisher information for Bernoulli and Poisson by hand | Simulate the sampling distribution of the maximum likelihood estimator and compare its variance with 1/(n·I(θ)) | Draft an article: the intuition behind Fisher information | Not started |
| 21 (5/3) | Numerical maximum likelihood | AoS ch. 9: the multiparameter case, parametric bootstrap; read about log-sum-exp | Write the log-likelihood of a logistic regression, maximize it with Newton's method in log space, and compare the standard errors from Fisher information with the simulated sampling distribution | Page: Newton's method on a likelihood | Not started |
| 22 (5/10) | When asymptotics fail, checkpoint 3 | AoS ch. 9 exercises; redo the asymptotic-normality argument from memory | Find how small a sample must be before Wald intervals for a logistic regression lose coverage; compare with the parametric bootstrap | Article: the intuition behind Fisher information | Not started |

## Month 6 (weeks 23–26): Tests, p-values, power, and multiple testing

The backbone is *All of Statistics* ch. 10 and *ISLP* ch. 13. Week 27 is a review week.

| Week (start) | Topic | Reading and videos | Simulation exercise | Side project | Status |
| --- | --- | --- | --- | --- | --- |
| 23 (5/17) | Tests and p-values | AoS ch. 10, first half: Wald test, power function, p-values; Friday: StatQuest on p-values and power | The distribution of p-values under the null for a continuous test and for a discrete test; explain why they differ | Page: p-values under the null | Not started |
| 24 (5/24) | Power and sample size | AoS ch. 10, power; Friday: Greenland et al., "Statistical tests, P values, confidence intervals, and power: a guide to misinterpretations" (2016) | Plot the power curve of an A/B test with a binary outcome by simulation and find the required sample size; repeat when users contribute several sessions | Draft a page: power and peeking | Not started |
| 25 (5/31) | Likelihood ratio, permutation, and multiple testing | AoS ch. 10, second half: likelihood ratio test, permutation test, chi-squared test, multiple testing; ISLP ch. 13 | Test 20 metrics that have no effect at the same time and count the false positives; compare Bonferroni and Benjamini–Hochberg | Page: multiple testing | Not started |
| 26 (6/7) | Peeking, checkpoint 1 | AoS ch. 10 exercises | Compare fixed-horizon testing with repeated unplanned looks at the same experiment; measure how much false positives grow | Page: power and peeking | Not started |
| 27 (6/14) | Review week | `/quarterly-review`; redo one old result without notes | Finish any exercises not yet done | Tidy the earlier pages | Not started |

## Month 7 (weeks 28–31): Regression and estimating equations

The backbone is *All of Statistics* ch. 13 and *Foundations of Agnostic Statistics* ch. 3–4.

| Week (start) | Topic | Reading and videos | Simulation exercise | Side project | Status |
| --- | --- | --- | --- | --- | --- |
| 28 (6/21) | Least squares | AoS ch. 13: simple and multiple regression, least squares; Aronow & Miller ch. 4: regression as the best linear predictor | Check that least-squares coefficients are unbiased across simulations; show that least squares estimates the best linear predictor even when the truth is nonlinear | Draft a page: classical versus robust standard errors | Not started |
| 29 (6/28) | Robust standard errors | Aronow & Miller ch. 3–4: inference, robust standard errors; derive the sandwich variance for least squares | On heteroskedastic handling-time data, compare the coverage of classical and robust standard errors | Page: classical versus robust standard errors | Not started |
| 30 (7/5) | Clustered errors and paired comparisons | Aronow & Miller ch. 4, clustering; Friday: Stefanski & Boos, "The Calculus of M-Estimation" (2002) | On clustered support data, compare the coverage of classical, robust and cluster-robust standard errors; compare two simulated agents on the same tasks and see how ignoring the pairing changes the uncertainty | Draft a page: comparing two agents on the same tasks | Not started |
| 31 (7/12) | M-estimation and influence, checkpoint 4 | "M-estimation for common epidemiological measures" (Ross et al., 2024); AoS ch. 13, logistic regression | Re-derive the ratio metric's standard error as an M-estimator and compare it with the delta method (week 12) and the bootstrap (week 16); find the single most influential observation | Page: comparing two agents on the same tasks | Not started |

## Month 8 (weeks 32–35): Bayesian inference

The backbone is *Statistical Rethinking* ch. 1–4 and *All of Statistics* ch. 11. On Fridays, watch the author's lecture for the matching chapter. Install PyMC and ArviZ before week 32.

| Week (start) | Topic | Reading and videos | Simulation exercise | Side project | Status |
| --- | --- | --- | --- | --- | --- |
| 32 (7/19) | Bayesian thinking | SR ch. 1–3 | Compute the posterior of a resolution rate by grid approximation, then sample from it to answer questions; check it against the beta-binomial conjugate update | Page: Bayesian updating | Not started |
| 33 (7/26) | Linear models (I) | SR ch. 4, first half | Prior predictive simulation for a handling-time regression: what predictions look like when the priors are absurd; check how sensitive the resolution-rate posterior is to the prior | Draft an article: prior predictive simulation | Not started |
| 34 (8/2) | Linear models (II) | SR ch. 4, second half; AoS ch. 11: Bayesian inference and its frequentist properties | Fit a Bayesian regression for handling time and compare posterior predictions with the data | Article: prior predictive simulation | Not started |
| 35 (8/9) | Three kinds of interval, checkpoint 5 | AoS ch. 11 exercises | Compare the repeated-sampling coverage of a credible interval and a confidence interval; add a predictive interval for the same question and explain what each one is about | Page: three intervals for one question | Not started |

## Month 9 (weeks 36–39): Spurious association, causal graphs, overfitting, and interactions

The backbone is *Statistical Rethinking* ch. 5–8; chapter 6 (DAGs) is the first bridge to Stage 2. Week 40 is a review week.

| Week (start) | Topic | Reading and videos | Simulation exercise | Side project | Status |
| --- | --- | --- | --- | --- | --- |
| 36 (8/16) | Multiple regression and spurious association | SR ch. 5 | Generate data from a DAG and watch how the coefficients change as you control for different variables | Page: spurious association | Not started |
| 37 (8/23) | DAGs and causal traps | SR ch. 6 | Collider bias: analyzing only escalated tickets creates a false correlation between two causes of escalation | Page: collider bias | Not started |
| 38 (8/30) | Overfitting and model comparison | SR ch. 7 | In-sample vs out-of-sample error of polynomial regression; compare cross-validation and PSIS | Page: overfitting | Not started |
| 39 (9/6) | Interactions | SR ch. 8 | Simulate an effect that appears only in some customer segments and see how an interaction term catches it | Write the month's note | Not started |
| 40 (9/13) | Review week | `/quarterly-review`; redo one old result without notes | Finish any exercises not yet done | Tidy the earlier pages | Not started |

## Month 10 (weeks 41–44): MCMC and generalized linear models

The backbone is *Statistical Rethinking* ch. 9–12.

| Week (start) | Topic | Reading and videos | Simulation exercise | Side project | Status |
| --- | --- | --- | --- | --- | --- |
| 41 (9/20) | MCMC | SR ch. 9 | Write a Metropolis sampler yourself and compare its trace plots and R-hat with PyMC's sampler | Page: MCMC animation | Not started |
| 42 (9/27) | Logistic regression | SR ch. 10–11, binomial models | Prior predictive simulation for logistic regression; convert coefficients back to the probability scale to interpret them | Draft an article: read coefficients on the outcome scale | Not started |
| 43 (10/4) | Count models | SR ch. 11, Poisson models | Fit a Poisson model for tickets per day, simulate predictions, and check for overdispersion | Article: why coefficients should be read on the outcome scale | Not started |
| 44 (10/11) | Mixtures and ordered data | SR ch. 12 (can skim) | Zero-inflated Poisson: simulate data in which most customers never contact support | Catch up | Not started |

## Month 11 (weeks 45–48): Multilevel models, measurement error, missing data, and Bayesian workflow

The backbone is *Statistical Rethinking* ch. 13–15 and Gelman et al., *Bayesian Workflow*.

| Week (start) | Topic | Reading and videos | Simulation exercise | Side project | Status |
| --- | --- | --- | --- | --- | --- |
| 45 (10/18) | Multilevel models | SR ch. 13 | Estimate the resolution rates of 30 small customer segments; compare complete pooling, no pooling and partial pooling | Draft a page: partial pooling | Not started |
| 46 (10/25) | Varying slopes | SR ch. 14 | Fit varying intercepts and slopes; check the prediction for a new segment | Page: partial pooling | Not started |
| 47 (11/1) | Measurement error and missing data | SR ch. 15 | Show how ignoring measurement error in a covariate biases its coefficient, and compare with a measurement-error model | Write the month's note | Not started |
| 48 (11/8) | Bayesian workflow, checkpoint 6 | Gelman et al., *Bayesian Workflow*, selected sections; one example from SR ch. 16 | Run the full workflow on the hierarchical model: prior predictive check, fit, diagnostics, posterior predictive check | Article: a Bayesian workflow on one small problem | Not started |

## Month 12 (weeks 49–52): Prediction

The backbone is *ISLP* ch. 2–4, 6 and 8. Week 53 is a review week.

| Week (start) | Topic | Reading and videos | Simulation exercise | Side project | Status |
| --- | --- | --- | --- | --- | --- |
| 49 (11/15) | Statistical learning and the bias–variance trade-off | ISLP ch. 2–3; Friday: Breiman, "Statistical Modeling: The Two Cultures" (2001) | Show the bias–variance trade-off by varying model flexibility; derive the decomposition | Page: bias and variance | Not started |
| 50 (11/22) | Classification | ISLP ch. 4 | Predict ticket escalation with logistic regression; set an error cost before choosing a threshold | Draft an article: choosing a threshold from error costs | Not started |
| 51 (11/29) | Regularization | ISLP ch. 6 | Compare ridge and lasso paths with an unregularized model when there are many weak predictors | Page: shrinkage | Not started |
| 52 (12/6) | Trees and ensembles | ISLP ch. 8 | Compare logistic regression, a regularized model and one tree ensemble for escalation at the chosen error cost | Article: choosing a threshold from error costs | Not started |
| 53 (12/13) | Review week | `/quarterly-review`; redo one old result without notes | Finish any exercises not yet done | Tidy the earlier pages | Not started |

## Month 13 (weeks 54–57): Resampling, calibration, leakage, and distribution shift

The backbone is *ISLP* ch. 5 and Gneiting & Raftery on scoring rules. Week 58 is the checkpoint week.

| Week (start) | Topic | Reading and videos | Simulation exercise | Side project | Status |
| --- | --- | --- | --- | --- | --- |
| 54 (12/20) | Resampling and grouped splits | ISLP ch. 5 | Compare random and customer-level cross-validation splits on clustered tickets; measure how optimistic the random split is | Draft a page: prediction under leakage | Not started |
| 55 (12/27) | Calibration and scoring rules | Gneiting & Raftery, "Strictly Proper Scoring Rules, Prediction, and Estimation" (2007), first two passes; revisit SR ch. 7 | Plot calibration; compare log and Brier scores; build a model that ranks well but is poorly calibrated | Page: ranking versus calibration | Not started |
| 56 (1/3) | Leakage and distribution shift | ISLP ch. 5 exercises | Add a leaking feature and watch the validation score mislead; evaluate a frozen model on a later cohort; save out-of-fold predictions for Stage 2 | Page: prediction under leakage | Not started |
| 57 (1/10) | Wrap-up, checkpoint 7 | Redo the bias–variance derivation from memory | Build a leakage-free evaluation end to end | Launch the tidied-up gallery | Not started |
| 58 (1/17) | Checkpoint week | Without the book, complete checkpoint 8 and any Stage 1 checkpoints not yet passed | Rerun this stage's simulations from a clean session and find what you still can't explain clearly | Article: Stage 1 retrospective | Not started |
