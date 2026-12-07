# Classical models against the bootstrap baseline: results

Numbers from `WARA_SEBx_comparison_with_bootstrap_baseline.ipynb`. All models are scored on the same
535,815 pairs of a stock and a forecast day (200 stocks of all currencies, 2005 to 2020). For every
evaluation year each model is fitted only on data from before 1 January of that year. The metric is the
RMSE of the challenge target (Max Deviation %); lower is better. Percentages are relative differences to
the bootstrap baseline; negative means better than the baseline.

## The baseline

The bootstrap baseline of the team repository `WARA_AI_TRICS` (branch `jens/seb_baseline`) is a simulation
model. For each 252-day window it simulates 1,000 price paths for the next 21 days, computes the target on
every path and predicts the average.

* A path is one block of 21 consecutive daily returns of any stock of the dataset, rescaled to the
  volatility of the stock to predict.
* That volatility is forecast by a regression on the variance of the last 5, 21, 63 and 251 days and on
  the daily high-low ranges of the last 5, 21 and 63 days.
* Blocks from similar situations (the stock's recent against long-run volatility, the volatility of the
  S&P 500 futures) are drawn more often.
* There is no drift.

## By period

| Model | 2005–2017 | 2018–2019 | 2020 |
|---|---|---|---|
| Bootstrap baseline | 4.783 | 4.315 | 6.493 |
| VARMA-GARCH | 4.805 (+0.46%; +0.22% to +0.69%) | 4.317 (+0.05%; −0.37% to +0.42%) | 6.464 (−0.45%; −2.34% to +0.13%) |
| ARMA-DCC-GARCH | 4.808 (+0.52%; +0.25% to +0.80%) | 4.321 (+0.13%; −0.34% to +0.54%) | 6.469 (−0.38%; −2.39% to +0.39%) |
| ARMA-GARCH | 4.809 (+0.54%; +0.27% to +0.80%) | 4.321 (+0.14%; −0.29% to +0.55%) | 6.470 (−0.36%; −2.55% to +0.38%) |
| Markov | 4.830 (+0.98%; +0.62% to +1.36%) | 4.340 (+0.57%; −0.02% to +1.12%) | 6.533 (+0.62%; −0.85% to +1.68%) |

In brackets: difference to the baseline and its 95% interval (paired bootstrap over blocks of 21 trading
days, from the branch's evaluation script). Pairs: 446,338 in 2005–2017, 62,563 in 2018–2019, 26,914 in 2020.

## By year

| Year | Pairs | Baseline | VARMA-GARCH | ARMA-DCC-GARCH | ARMA-GARCH | Markov |
|---|---|---|---|---|---|---|
| 2005 | 36,143 | 4.478 | 4.506 (+0.63%) | 4.500 (+0.49%) | 4.503 (+0.55%) | 4.485 (+0.16%) |
| 2006 | 35,990 | 4.464 | 4.465 (+0.02%) | 4.464 (−0.01%) | 4.466 (+0.04%) | 4.491 (+0.60%) |
| 2007 | 35,265 | 5.500 | 5.543 (+0.78%) | 5.549 (+0.88%) | 5.550 (+0.92%) | 5.542 (+0.77%) |
| 2008 | 35,269 | 6.060 | 6.106 (+0.77%) | 6.110 (+0.84%) | 6.110 (+0.83%) | 6.083 (+0.38%) |
| 2009 | 35,099 | 5.160 | 5.223 (+1.21%) | 5.240 (+1.55%) | 5.239 (+1.53%) | 5.291 (+2.52%) |
| 2010 | 34,395 | 4.647 | 4.669 (+0.47%) | 4.666 (+0.41%) | 4.664 (+0.37%) | 4.752 (+2.26%) |
| 2011 | 34,704 | 5.209 | 5.194 (−0.30%) | 5.209 (−0.00%) | 5.211 (+0.04%) | 5.233 (+0.46%) |
| 2012 | 34,792 | 3.955 | 4.007 (+1.32%) | 4.015 (+1.53%) | 4.015 (+1.52%) | 4.045 (+2.28%) |
| 2013 | 34,106 | 4.568 | 4.573 (+0.12%) | 4.570 (+0.05%) | 4.572 (+0.09%) | 4.609 (+0.89%) |
| 2014 | 32,683 | 4.369 | 4.381 (+0.29%) | 4.378 (+0.22%) | 4.377 (+0.20%) | 4.401 (+0.74%) |
| 2015 | 32,871 | 4.436 | 4.438 (+0.05%) | 4.438 (+0.06%) | 4.440 (+0.10%) | 4.465 (+0.66%) |
| 2016 | 32,588 | 4.739 | 4.737 (−0.05%) | 4.741 (+0.04%) | 4.744 (+0.10%) | 4.779 (+0.84%) |
| 2017 | 32,433 | 4.041 | 4.052 (+0.29%) | 4.049 (+0.22%) | 4.049 (+0.21%) | 4.064 (+0.59%) |
| 2018 | 31,923 | 4.604 | 4.616 (+0.27%) | 4.619 (+0.32%) | 4.619 (+0.32%) | 4.632 (+0.61%) |
| 2019 | 30,640 | 3.992 | 3.982 (−0.26%) | 3.986 (−0.13%) | 3.987 (−0.11%) | 4.013 (+0.52%) |
| 2020 | 26,914 | 6.493 | 6.464 (−0.45%) | 6.469 (−0.38%) | 6.470 (−0.36%) | 6.533 (+0.62%) |
| **Years better than the baseline** | | | 4 of 16 | 4 of 16 | 2 of 16 | 0 of 16 |

Differences of single years are small and not reliable on their own; only the total of 2005–2017 has a
95% interval that excludes zero.

## The models

* **ARMA-GARCH:** ARMA(1,1) for the return and GARCH(1,1) for its variance, parameters shared by all stocks.
* **ARMA-DCC-GARCH:** ARMA-GARCH for the stock and for the average of its cluster peers, with a dynamic
  conditional correlation between the two.
* **VARMA-GARCH:** the return and the variance of the stock also depend on the average of its cluster
  peers (volatility spillover).
* **Markov:** three market states (recession, normal growth, boom) with their own drift and volatility.

The clusters come from hierarchical clustering of the stocks on the correlation of their daily returns.
