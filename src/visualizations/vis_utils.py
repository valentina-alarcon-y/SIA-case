"""
Utility functions for statistical visualization annotations.

This module provides helper functions to enhance visualizations with
statistical significance information. It is designed to support plotting
workflows (e.g., with matplotlib or seaborn) by adding standardized
annotations commonly used in scientific reporting.

It includes:

- Significance labeling:
    Converts p-values into conventional star-based annotations
    (e.g., '*', '**', '***').

Main components:
- `significance_stars`:
    Maps p-values to standard significance star notation.

Typical use cases:
- Annotating bar plots or box plots with statistical significance
- Reporting hypothesis test results in figures
- Improving interpretability of comparative visualizations
"""
def significance_stars(p):
    """
    Returns a significance annotation string based on a p-value.

    This function maps a p-value to the conventional star notation
    commonly used in statistical reporting to indicate levels of
    significance.

    Parameters
    ----------
    p : float
        P-value from a statistical test.

    Returns
    -------
    str
        Significance level represented as:
        - '***' for p < 0.001
        - '**'  for p < 0.01
        - '*'   for p < 0.05
        - ''    (empty string) if not statistically significant
    """
    if p < 0.001:
        return "***"
    elif p < 0.01:
        return "**"
    elif p < 0.05:
        return "*"
    else:
        return ""


# English display names for the LLM-as-judge dimensions. Underlying data
# keys stay in Spanish (tecnicidad/utilidad); this only affects what gets
# drawn on plots.
LLM_JUDGE_DIMENSION_LABELS = {
    "tecnicidad": "Technicality",
    "utilidad": "Helpfulness",
}


def translate_metric_label(dimension):
    """
    Returns the English display label for an LLM-as-judge dimension.

    Falls back to `dimension.capitalize()` for any key not in
    `LLM_JUDGE_DIMENSION_LABELS`, so unrelated metrics keep working as before.

    Parameters
    ----------
    dimension : str
        Dimension key as stored in the data (e.g. "tecnicidad").

    Returns
    -------
    str
        English display label (e.g. "Technicality").
    """
    return LLM_JUDGE_DIMENSION_LABELS.get(dimension, dimension.capitalize())
