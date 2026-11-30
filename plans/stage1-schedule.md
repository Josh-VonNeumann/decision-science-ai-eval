# Stage 1 Schedule: Rebuilding Statistical Inference (Weeks 1–26)

Week 1 starts on 2026-11-30 (Monday); if I start late, everything shifts back. About 7 hours a week:

- Monday to Thursday: read the textbook and do the simulation exercises.
- Friday: watch videos.
- Weekend: work on the side project.

## Before starting

Before week 1, spend an hour or two getting the materials and environment ready, so that each week is just reading and writing.

| Item | Content | How to get it |
| --- | --- | --- |
| Textbook | Wasserman, *All of Statistics*, used from week 4 | Buy or borrow from a library |
| Textbook | McElreath, *Statistical Rethinking*, 2nd edition, used from week 14 | Buy |
| Textbook | Blitzstein & Hwang, *Introduction to Probability*, selected reading in week 4 | Free online edition |
| Videos and sites | 3Blue1Brown, Seeing Theory, StatQuest | Free |
| Programming environment | Python with NumPy, SciPy, pandas and matplotlib; install PyMC and ArviZ before week 14 | pip or conda |
| Rethinking code | The book's examples are in R; the community has PyMC and NumPyro ports | GitHub |
| Side project | Open a public GitHub repo; interactive pages can use marimo, Streamlit or Observable | My choice |
| Notes | One notebook a week: simulation code, one figure, a three-sentence explanation | My choice |

Chapter numbers follow the 2004 edition of *All of Statistics* and the 2nd edition of *Statistical Rethinking*; if your edition differs, go by the topic listed in the table.

## Weeks 1–4: Math and probability intuition warm-up

This month is mostly videos and interactive sites. The aim is to rebuild geometric intuition and form the habit of writing a simulation for every concept learned.

| Week (start) | Topic | Reading and videos | Simulation exercise | Side project | Status |
| --- | --- | --- | --- | --- | --- |
| 1 (11/30) | Linear algebra intuition (I) | 3Blue1Brown, *Essence of Linear Algebra*, first half: vectors, linear transformations, matrix multiplication, determinants, inverse matrices and null space, dot products | Use NumPy to apply a few 2×2 matrices to a grid and plot the result; confirm that the determinant is the factor by which area scales | Open the repo; choose the tool for interactive pages | In progress |
| 2 (12/7) | Linear algebra intuition (II) and calculus | *Essence of Linear Algebra*, second half: change of basis, eigenvectors; *Essence of Calculus*, selected: derivatives, chain rule, integrals, Taylor series | Multiply a vector by the same matrix again and again and watch it turn toward the dominant eigenvector; compare the error of Taylor expansions of different orders | First page: how matrices transform space (warm-up) | Not started |
| 3 (12/14) | Probability intuition | 3Blue1Brown's videos on Bayes' theorem, the central limit theorem and convolution; all six chapters of Seeing Theory | Simulate the distribution of the sum of two uniform variables; compare how fast the sample mean approaches normality for different populations | Page: central limit theorem (choose the population and sample size) | Not started |
| 4 (12/21) | Probability review and notation | Blitzstein & Hwang, selected: joint distributions and covariance, conditional expectation, inequalities and limit theorems; *All of Statistics* ch. 1–4, skimmed to get used to the notation | Approximate the conditional expectation E[Y\|X] with group means; compare the Chebyshev bound with the true tail probability | First public article: why sample means look normal | Not started |

## Weeks 5–13: Frequentist inference

The backbone is Part II of *All of Statistics*, skipping proofs, with one simulation per chapter. On Fridays, watch the StatQuest video on the same topic; in weeks with no matching video, use the slot for extra practice. Week 11 falls over Lunar New Year and is scheduled as a buffer.

| Week (start) | Topic | Reading and videos | Simulation exercise | Side project | Status |
| --- | --- | --- | --- | --- | --- |
| 5 (12/28) | Convergence and limit theorems | Ch. 5: law of large numbers, central limit theorem, delta method | How large a sample a skewed population (exponential, log-normal) needs before the mean is approximately normal; simulate the variance of log(sample mean) and compare it with the delta-method approximation | Page: delta method | Not started |
| 6 (1/4) | Statistical models and plug-in estimation | Ch. 6–7: parametric and nonparametric models, the empirical distribution function, plug-in estimators | Simulate the actual coverage of the confidence band for the empirical distribution function | Page: empirical distribution function and confidence band | Not started |
| 7 (1/11) | The bootstrap | Ch. 8; Friday: StatQuest on the bootstrap | Bootstrap the standard error of the median; check the actual coverage of bootstrap confidence intervals in small samples | Page: the bootstrap | Not started |
| 8 (1/18) | Maximum likelihood (I) | Ch. 9, first half: method of moments, maximum likelihood estimation, consistency; Friday: StatQuest on maximum likelihood | Plot the likelihood function of a Poisson model or a logistic regression and watch it get sharper as the sample grows | Page: the likelihood function | Not started |
| 9 (1/25) | Maximum likelihood (II), checkpoint 3 | Ch. 9, second half: Fisher information, asymptotic normality, the multiparameter case, parametric bootstrap | Simulate the sampling distribution of the maximum likelihood estimator and compare it with 1/(n·I(θ)) | Article: the intuition behind Fisher information | Not started |
| 10 (2/1) | Hypothesis testing (I), checkpoint 1 | Ch. 10, first half: Wald test, power function, p-values; Friday: StatQuest on p-values and power | The distribution of p-values under the null; plot the power curve of an A/B test by simulation and find the required sample size | Page: p-values and power | Not started |
| 11 (2/8) | Buffer (Lunar New Year) | Catch up on chapters that fell behind, or just watch videos | Finish any exercises not yet done | Rest | Not started |
| 12 (2/15) | Hypothesis testing (II) | Ch. 10, second half: likelihood ratio test, permutation test, chi-squared test, multiple testing (Bonferroni, BH); Friday: StatQuest on the false discovery rate | Test 20 metrics that have no effect at the same time and count the false positives; compare Bonferroni and BH | Page: how much false positives explode when you peek at an experiment midway | Not started |
| 13 (2/22) | Introduction to Bayesian inference, checkpoint 2 | Ch. 11; Ch. 12 (decision theory) optional | Beta–binomial conjugate updating; compare the coverage of confidence intervals and credible intervals under repeated sampling | Page: Bayesian updating | Not started |

Checkpoint numbers refer to the Stage 1 checklist in the [master plan](master-plan.md).

## Weeks 14–26: Bayes and regression

The backbone is chapters 1–14 of *Statistical Rethinking*; on Fridays, watch the author's lecture for the matching chapter. Chapter 6 (DAGs) and chapter 14 (instrumental variables) are the bridge to Stage 2.

| Week (start) | Topic | Reading | Simulation exercise | Side project | Status |
| --- | --- | --- | --- | --- | --- |
| 14 (3/1) | Bayesian thinking | Ch. 1–3 | Compute a posterior by grid approximation, then sample from it to answer questions | Tidy up the gallery home page | Not started |
| 15 (3/8) | Linear regression | Ch. 4 | Prior predictive simulation: what predictions look like when the priors are absurd | Article: prior predictive simulation | Not started |
| 16 (3/15) | Multiple regression and spurious association | Ch. 5 | Generate data from a DAG and watch how the coefficients change as you control for different variables | Page: spurious association | Not started |
| 17 (3/22) | DAGs and causal traps | Ch. 6 | Collider bias: analyzing only products that made it onto the shelf creates a false negative correlation between quality and looks | Page: collider bias | Not started |
| 18 (3/29) | Overfitting and model comparison | Ch. 7 | In-sample vs out-of-sample error of polynomial regression; compare cross-validation and PSIS | Page: overfitting | Not started |
| 19 (4/5) | Interactions | Ch. 8 | Simulate an effect that appears only in some customer segments and see how an interaction term catches it | Tidy up the earlier pages | Not started |
| 20 (4/12) | MCMC | Ch. 9 | Write a Metropolis algorithm yourself and compare its trace plots and R-hat with PyMC's HMC | Page: MCMC animation | Not started |
| 21 (4/19) | Generalized linear models | Ch. 10–11 | Prior predictive simulation for logistic and Poisson regression; convert coefficients back to the probability scale to interpret them | Article: why coefficients should be read on the probability scale | Not started |
| 22 (4/26) | Mixtures and ordered data | Ch. 12 (can skim) | Zero-inflated Poisson: simulate data in which most users never buy anything | Catch up | Not started |
| 23 (5/3) | Multilevel models, checkpoint 4 | Ch. 13 | Estimate the conversion rates of 30 ad campaigns; compare complete pooling, no pooling and partial pooling | Page: partial pooling | Not started |
| 24 (5/10) | Varying slopes and instrumental variables | Ch. 14 | Simulate data with an unobserved confounder and recover the true effect with an instrumental variable | Page: instrumental variables | Not started |
| 25 (5/17) | Buffer | Catch up; ch. 15–17 optional | Finish any exercises not yet done | Launch the tidied-up gallery | Not started |
| 26 (5/24) | Checkpoint week | Without the book, complete the four checkpoints in the master plan | Rerun this stage's simulations and find what you still can't explain clearly | Article: Stage 1 retrospective | Not started |
