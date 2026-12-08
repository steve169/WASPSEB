# RMSE of all models

RMSE of the challenge target (Max Deviation %) over all pairs of a stock and a forecast day; lower is better.
In brackets: relative difference to the bootstrap baseline (negative = better than the baseline).
Every model is fitted for each year only on data from before 1 January of that year.

* **Challenge data:** 200 stocks of the challenge file, all currencies, 535,815 pairs in 2005–2020.
* **US data:** 500 US stocks (S&P 1500, Yahoo Finance), 487,528 pairs in 2022–2025.

## By period

| Model | Challenge 2005–2017 | Challenge 2018–2019 | Challenge 2020 | Challenge 2005–2020 | US 2022–2025 |
|---|---|---|---|---|---|
| **Bootstrap baseline** | 4.783 | 4.315 | 6.493 | 4.832 | 4.539 |
| VARMA-GARCH | 4.805 (+0.46%) | 4.317 (+0.05%) | 6.464 (−0.45%) | 4.848 (+0.34%) | 4.566 (+0.58%) |
| ARMA-DCC-GARCH | 4.808 (+0.52%) | 4.321 (+0.13%) | 6.469 (−0.38%) | 4.851 (+0.40%) | — |
| ARMA-GARCH | 4.809 (+0.54%) | 4.321 (+0.14%) | 6.470 (−0.36%) | 4.852 (+0.42%) | 4.567 (+0.61%) |
| Markov | 4.830 (+0.98%) | 4.340 (+0.57%) | 6.533 (+0.62%) | 4.876 (+0.91%) | — |
| Average of baseline and VARMA-GARCH | 4.785 (+0.04%) | 4.308 (−0.16%) | 6.465 (−0.43%) | 4.831 (−0.02%) | 4.543 (+0.08%) |
| VARMA-GARCH without drift | — | — | — | — | 4.560 (+0.47%) |
| Always 0 | 7.274 | 6.419 | 8.935 | 7.273 | 6.670 |
| Pairs | 446,338 | 62,563 | 26,914 | 535,815 | 487,528 |

ARMA-DCC-GARCH and Markov were not run on the US data; the model without drift was run only there.

## By year

| Data | Year | Pairs | Baseline | VARMA-GARCH | ARMA-DCC-GARCH | ARMA-GARCH | Markov |
|---|---|---|---|---|---|---|---|
| Challenge | 2005 | 36,143 | 4.478 | 4.506 (+0.63%) | 4.500 (+0.49%) | 4.503 (+0.55%) | 4.485 (+0.16%) |
| Challenge | 2006 | 35,990 | 4.464 | 4.465 (+0.02%) | 4.464 (−0.01%) | 4.466 (+0.04%) | 4.491 (+0.60%) |
| Challenge | 2007 | 35,265 | 5.500 | 5.543 (+0.78%) | 5.549 (+0.88%) | 5.550 (+0.92%) | 5.542 (+0.77%) |
| Challenge | 2008 | 35,269 | 6.060 | 6.106 (+0.77%) | 6.110 (+0.84%) | 6.110 (+0.83%) | 6.083 (+0.38%) |
| Challenge | 2009 | 35,099 | 5.160 | 5.223 (+1.21%) | 5.240 (+1.55%) | 5.239 (+1.53%) | 5.291 (+2.52%) |
| Challenge | 2010 | 34,395 | 4.647 | 4.669 (+0.47%) | 4.666 (+0.41%) | 4.664 (+0.37%) | 4.752 (+2.26%) |
| Challenge | 2011 | 34,704 | 5.209 | 5.194 (−0.30%) | 5.209 (−0.00%) | 5.211 (+0.04%) | 5.233 (+0.46%) |
| Challenge | 2012 | 34,792 | 3.955 | 4.007 (+1.32%) | 4.015 (+1.53%) | 4.015 (+1.52%) | 4.045 (+2.28%) |
| Challenge | 2013 | 34,106 | 4.568 | 4.573 (+0.12%) | 4.570 (+0.05%) | 4.572 (+0.09%) | 4.609 (+0.89%) |
| Challenge | 2014 | 32,683 | 4.369 | 4.381 (+0.29%) | 4.378 (+0.22%) | 4.377 (+0.20%) | 4.401 (+0.74%) |
| Challenge | 2015 | 32,871 | 4.436 | 4.438 (+0.05%) | 4.438 (+0.06%) | 4.440 (+0.10%) | 4.465 (+0.66%) |
| Challenge | 2016 | 32,588 | 4.739 | 4.737 (−0.05%) | 4.741 (+0.04%) | 4.744 (+0.10%) | 4.779 (+0.84%) |
| Challenge | 2017 | 32,433 | 4.041 | 4.052 (+0.29%) | 4.049 (+0.22%) | 4.049 (+0.21%) | 4.064 (+0.59%) |
| Challenge | 2018 | 31,923 | 4.604 | 4.616 (+0.27%) | 4.619 (+0.32%) | 4.619 (+0.32%) | 4.632 (+0.61%) |
| Challenge | 2019 | 30,640 | 3.992 | 3.982 (−0.26%) | 3.986 (−0.13%) | 3.987 (−0.11%) | 4.013 (+0.52%) |
| Challenge | 2020 | 26,914 | 6.493 | 6.464 (−0.45%) | 6.469 (−0.38%) | 6.470 (−0.36%) | 6.533 (+0.62%) |
| **Challenge** | **all** | 535,815 | 4.832 | 4.848 (+0.34%) | 4.851 (+0.40%) | 4.852 (+0.42%) | 4.876 (+0.91%) |
| US | 2022 | 123,253 | 4.959 | 5.015 (+1.14%) | — | 5.022 (+1.28%) | — |
| US | 2023 | 123,977 | 4.143 | 4.154 (+0.25%) | — | 4.174 (+0.74%) | — |
| US | 2024 | 125,798 | 4.225 | 4.214 (−0.26%) | — | 4.217 (−0.18%) | — |
| US | 2025 | 114,500 | 4.802 | 4.847 (+0.93%) | — | 4.821 (+0.39%) | — |
| **US** | **all** | 487,528 | 4.539 | 4.566 (+0.58%) | — | 4.567 (+0.61%) | — |

## Order search for the seasonal ARMA-GARCH model

Orders are (p, q, s, a, b): p AR terms, q MA terms, seasonal lag s (– = none), a ARCH terms, b GARCH terms.
In brackets: relative difference to the reference (1,1,–,1,1).

| Orders | Chosen by | Challenge 2005–2019 | US 2022–2025 |
|---|---|---|---|
| Bootstrap baseline | | 4.7279 | 4.5392 |
| (1,1,–,1,1) | reference, same model as ARMA-GARCH above | 4.7514 | 4.5668 |
| (1,1,–,1,2) | second GARCH term only | 4.7496 (−0.04%) | 4.5675 (+0.02%) |
| (1,1,5,1,2) | BIC choice, challenge data before 2005 | 4.7496 (−0.04%) | 4.5675 (+0.02%) |
| (2,1,5,1,2) | AIC choice, challenge data before 2005 | 4.7498 (−0.03%) | 4.5668 (+0.00%) |
| (2,2,–,1,2) | BIC choice, US data before 2022 | — | 4.5669 (+0.00%) |
| (2,2,5,1,2) | AIC choice, US data before 2022 | — | 4.5670 (+0.00%) |
| (0,0,–,1,1) | no ARMA part | 4.7537 (+0.05%) | 4.5720 (+0.11%) |
| Pairs | | 508,901 | 487,528 |

## Sources

* By period and by year, challenge data: `WARA_SEBx_comparison_with_bootstrap_baseline.ipynb` and
  `WARA_SEBx_correlated_garch_models.ipynb` (Sections 1 to 5).
* US data: `WARA_SEBx_correlated_garch_models.ipynb` (Section 6).
* Order search: `WARA_SEBx_sarima_garch_order_search.ipynb`.
* Average of the two models and VARMA-GARCH without drift: `WARA_SEBx_varma_garch_vs_baseline_review.ipynb`
  (not in the repository yet).

All numbers are computed from the saved predictions of the models, on identical pairs for every model of a column.
