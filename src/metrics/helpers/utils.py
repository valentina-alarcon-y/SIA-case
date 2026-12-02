"""
Statistical utilities for comparing distributions and computing effect sizes.

This module provides helper functions to:
- Compute effect sizes (Cohen's d)
- Generate descriptive statistics
- Estimate confidence intervals via bootstrapping
- Perform statistical comparisons between two groups

The functions are designed to support evaluation pipelines, including
LLM-as-judge frameworks, but are general enough to be reused in any
context involving numeric comparisons between two independent samples.

Main features:
- Robust handling of edge cases (e.g., small samples, zero variance)
- Support for both parametric (Welch's t-test) and non-parametric tests
- Bootstrap-based confidence intervals for effect sizes
- Consistent return formats for downstream analysis

All functions assume independent samples and operate on array-like inputs.
"""

import numpy as np
from scipy import stats

# Function for descriptive statistics
def descriptive_stats(x):
    """
    Computes basic descriptive statistics for a dataset.

    Parameters
    ----------
    x : array-like
        Numeric values.

    Returns
    -------
    dict
        Dictionary containing:
        - mean
        - std
        - median
        - min
        - max
    """

    # Capture cases where the array is empty
    if len(x) == 0:
        return {
            "mean": np.nan,
            "std": np.nan,
            "median": np.nan,
            "min": np.nan,
            "max": np.nan
        }

    return {
        "mean": float(np.mean(x)),
        "std": float(np.std(x, ddof=1)) if len(x) > 1 else 0.0,
        "median": float(np.median(x)),
        "min": float(np.min(x)),
        "max": float(np.max(x))
    }

# Function for measuring effect size (Cohen's d) between two independent groups
def cohens_d(x, y):
    """
    Computes Cohen's d effect size between two independent groups.

    Parameters
    ----------
    x, y : array-like
        Numeric values for each group.

    Returns
    -------
    float
        Effect size between groups.
        Returns np.nan if it cannot be computed
        (e.g., insufficient data or zero variance).
    """

    nx = len(x)
    ny = len(y)
    dof = nx + ny - 2

    # Ensure enough data
    if nx < 2 or ny < 2:
        return np.nan

    # Computation of standard deviation between groups
    pooled_std = np.sqrt(
        ((nx - 1) * np.var(x, ddof=1) +
         (ny - 1) * np.var(y, ddof=1))
        / dof
    )

    # Statistic not defined
    if pooled_std == 0:
        return np.nan

    return (np.mean(x) - np.mean(y)) / pooled_std

# Function for bootstrapping confidence intervals for Cohen's d
def bootstrap_cohens_d_ci(
    x,
    y,
    n_boot=5000,
    alpha=0.05,
    random_state=42
):
    """
    Computes a bootstrap confidence interval for Cohen's d.

    Parameters
    ----------
    x, y : array-like
        Numeric values for each group.
    n_boot : int, default=5000
        Number of bootstrap resamples.
    alpha : float, default=0.05
        Significance level (e.g., 0.05 for a 95% confidence interval).
    random_state : int, default=42
        Seed for reproducibility.

    Returns
    -------
    tuple of float
        Lower and upper bounds of the confidence interval.
        Returns (np.nan, np.nan) if it cannot be computed.
    """

    rng = np.random.default_rng(random_state)

    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)

    ds = []

    for _ in range(n_boot):

        xb = rng.choice(x, size=len(x), replace=True)
        yb = rng.choice(y, size=len(y), replace=True)

        d = cohens_d(xb, yb)

        if not np.isnan(d):
            ds.append(d)

    if len(ds) == 0:
        return np.nan, np.nan

    return (
        float(np.percentile(ds, 100 * alpha / 2)),
        float(np.percentile(ds, 100 * (1 - alpha / 2)))
    )

# Function for comparing distributions using statistical tests and effect sizes
def compare_distributions(x, y, alpha=0.05, method="welch"):
    """
    Compares two distributions using a statistical test and effect size.

    Parameters
    ----------
    x, y : array-like
        Numeric values for each group.
    alpha : float, default=0.05
        Significance level used to determine statistical significance.
    method : str, default="welch"
        Statistical test to use:
        - "welch": Welch's t-test (unequal variances)
        - "mannwhitney": Mann-Whitney U test (non-parametric)

    Returns
    -------
    dict
        Dictionary containing:
        - test: name of the statistical test used
        - statistic: test statistic
        - p_value: p-value of the test
        - significant: whether p < alpha
        - cohens_d: effect size (Cohen's d)
        - effect_size_method: description of how effect size is computed
        - confidence_interval: bootstrap confidence interval for Cohen's d
    """

    # At least two data points in each group are needed to perform the test and compute effect size
    if len(x) < 2 or len(y) < 2:
        return {
            "test": method,
            "statistic": np.nan,
            "p_value": np.nan,
            "significant": False,
            "cohens_d": np.nan,
            "confidence_interval": [0, 0]
        }

    x = np.array(x)
    y = np.array(y)
    effect_size_method = "cohens_d"

    if method == "welch":
        stat, p_value = stats.ttest_ind(x, y, equal_var=False)
    elif method == "mannwhitney":
        stat, p_value = stats.mannwhitneyu(x, y, alternative='two-sided')
        effect_size_method = "cohens_d (reported, not rank-based)"
    else:
        raise ValueError(f"Unknown method: {method}")

    d = cohens_d(x, y)

    ci_low, ci_high = bootstrap_cohens_d_ci(x, y, alpha=alpha)

    return {
        "test": method,
        "statistic": float(stat),
        "p_value": float(p_value),
        "significant": p_value < alpha,
        "cohens_d": float(d),
        "effect_size_method": effect_size_method,
        "confidence_interval": [ci_low, ci_high]
    }
