"""Stand-in for experiments/S_seb/src/label.py of the team repository WARA_AI_TRICS.

The bootstrap baseline imports its target functions from that file, which is not part of the branch
jens/seb_baseline. This module offers the same names (band, label_from_bounds, repo_label, TRAIN, TEST, CLIP).
WARA_SEBx_comparison_with_bootstrap_baseline.ipynb checks that the baseline's published scores come out again.

The target follows the challenge code (amgm/data/linear_trend.py): least-squares line through the 252 prices,
band = line +- 1.96 * std(residuals), extended 21 days; daily deviation in percent of the bound that is broken,
limited to +-20; the target is the daily deviation with the largest absolute value (the first one on ties).
"""
import numpy as np

TRAIN, TEST, CLIP = 252, 21, 20.0


def band(ytr):
    """ytr (..., 252) -> lower (..., 21), upper (..., 21), slope, intercept (at x = 0), half-width."""
    ytr = np.asarray(ytr, dtype=np.float64)
    x = np.arange(ytr.shape[-1]); xc = x - x.mean()
    slope = (ytr * xc).sum(-1) / (xc ** 2).sum()
    icpt = ytr.mean(-1) - slope * x.mean()
    resid = ytr - (icpt[..., None] + slope[..., None] * x)
    half = 1.96 * resid.std(-1)
    line = icpt[..., None] + slope[..., None] * np.arange(ytr.shape[-1], ytr.shape[-1] + TEST)
    return line - half[..., None], line + half[..., None], slope, icpt, half


def label_from_bounds(yte, lo, up):
    """yte (..., 21) future prices, lo/up (21,) or broadcastable -> target (...)."""
    yte = np.asarray(yte, dtype=np.float64)
    with np.errstate(divide="ignore", invalid="ignore"):
        dev = np.where(yte >= up, 100 * (yte - up) / up, 0.0)
        dev = np.where(yte <= lo, 100 * (yte - lo) / lo, dev)
    dev = np.clip(dev, -CLIP, CLIP)
    j = np.abs(dev).argmax(-1)
    return np.take_along_axis(dev, j[..., None], -1)[..., 0]


def repo_label(vals, last_train_index):
    """Target of one series vals = 252 window prices followed by 21 future prices."""
    vals = np.asarray(vals, dtype=np.float64)
    tr, te = vals[: last_train_index + 1], vals[last_train_index + 1: last_train_index + 1 + TEST]
    lo, up, *_ = band(tr)
    return float(label_from_bounds(te, lo, up))
