"""
Visualization functions for grouped metric comparisons (aggregate level).

This module provides plotting utilities for analyzing multiple metrics
simultaneously at an aggregate level. It focuses on comparing effect
sizes and statistical results across different metrics.

It includes:

- Multi-metric comparisons:
    Forest plots displaying effect sizes (and optionally confidence intervals)
    for multiple metrics in a single visualization.

Design goals:
- Enable compact comparison of multiple metrics
- Highlight relative magnitude and direction of effects
- Support statistically informed interpretation of results

Typical use cases:
- Comparing performance across several metrics (e.g., lexical, semantic)
- Summarizing evaluation results in a single figure
- Supporting model or system comparison analyses
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import seaborn as sns
import pandas as pd

from .vis_utils import significance_stars, translate_metric_label

# 1. Lexical Quality

## Forest plot for effect sizes
def plot_summary_forest_plot(
    results,
    label_a="Grupo A",
    label_b="Grupo B",
    figsize=(10, 7),
    save_path=None,
    color_a="#2ca02c",
    color_b="#d62728"
):
    """
    Creates a forest plot of effect sizes (Cohen's d) across multiple linguistic feature groups.

    The plot summarizes statistical differences between two groups (label_a vs label_b),
    organized into higher-level linguistic categories such as:

    - Text Length
    - Syntactic Complexity
    - Lexical Diversity

    Each point represents Cohen's d for a specific metric, with confidence intervals
    displayed as horizontal error bars and statistical significance indicated with stars.

    Parameters
    ----------
    results : dict
        Dictionary containing statistical results for multiple linguistic analyses.
        Expected structure includes keys such as:
        - "length"
        - "sentence_length"
        - "sentence_complexity"
        - "ttr"

    label_a : str, default="Grupo A"
        Name of the first comparison group (interpreted as positive direction of Cohen's d).

    label_b : str, default="Grupo B"
        Name of the second comparison group (interpreted as negative direction of Cohen's d).

    figsize : tuple, default=(10, 7)
        Size of the resulting figure.

    save_path : str or None, default=None
        If provided, saves the figure to the specified path.

    color_a : str, default="#2ca02c"
        Color used for positive effect sizes (favoring group A).

    color_b : str, default="#d62728"
        Color used for negative effect sizes (favoring group B).

    Returns
    -------
    fig : matplotlib.figure.Figure
        The generated matplotlib figure.

    ax : matplotlib.axes.Axes
        The axes containing the forest plot.
    """

    rows = []

    # Length

    if "length" in results:

        stats = results["length"]["statistics"]

        rows.append({
            "group": "TEXT LENGTH",
            "metric": "Word Count",
            "d": stats["words"]["cohens_d"],
            "p": stats["words"]["p_value"],
            "ci": stats["words"]["confidence_interval"]
        })

        rows.append({
            "group": "TEXT LENGTH",
            "metric": "Character Count",
            "d": stats["chars"]["cohens_d"],
            "p": stats["chars"]["p_value"],
            "ci": stats["chars"]["confidence_interval"]
        })

    # Sentence length

    if "sentence_length" in results:

        stats = results["sentence_length"]["statistics"]

        rows.append({
            "group": "SYNTACTIC COMPLEXITY",
            "metric": "Mean Sentence Length",
            "d": stats["sentence_mean"]["cohens_d"],
            "p": stats["sentence_mean"]["p_value"],
            "ci": stats["sentence_mean"]["confidence_interval"]
        })

    # Sentence complexity

    if "sentence_complexity" in results:

        stats = results["sentence_complexity"]["statistics"]

        rows.extend([
            {
                "group": "SYNTACTIC COMPLEXITY",
                "metric": "Tree Depth",
                "d": stats["tree_depth"]["cohens_d"],
                "p": stats["tree_depth"]["p_value"],
                "ci": stats["tree_depth"]["confidence_interval"]
            },
            {
                "group": "SYNTACTIC COMPLEXITY",
                "metric": "Subordinate Clauses",
                "d": stats["subordinate_clauses"]["cohens_d"],
                "p": stats["subordinate_clauses"]["p_value"],
                "ci": stats["subordinate_clauses"]["confidence_interval"]
            },
            {
                "group": "SYNTACTIC COMPLEXITY",
                "metric": "Dependency Distance",
                "d": stats["dependency_distance"]["cohens_d"],
                "p": stats["dependency_distance"]["p_value"],
                "ci": stats["dependency_distance"]["confidence_interval"]
            }
        ])

    # Type-Token Ratio (TTR)

    if "ttr" in results:

        stats = results["ttr"]["statistics"]["ttr"]

        rows.append({
            "group": "LEXICAL DIVERSITY",
            "metric": "Type-Token Ratio",
            "d": stats["cohens_d"],
            "p": stats["p_value"],
            "ci": stats["confidence_interval"]
        })

    df = pd.DataFrame(rows)

    # Y positions

    y_positions = []
    y_labels = []
    group_headers = []

    current_y = 0

    groups = [
        "TEXT LENGTH",
        "SYNTACTIC COMPLEXITY",
        "LEXICAL DIVERSITY"
    ]

    for group in groups:

        subset = df[df["group"] == group]

        if len(subset) == 0:
            continue

        group_headers.append((group, current_y - 0.6))

        for _, row in subset.iterrows():

            y_positions.append(current_y)
            y_labels.append(row["metric"])

            current_y += 1

        current_y += 1.2

    # PLOT

    fig, ax = plt.subplots(figsize=figsize)

    for group_name, y in group_headers:

        ax.text(
            0,
            y,
            group_name,
            transform=ax.get_yaxis_transform(),
            ha="right",
            va="bottom",
            fontsize=11,
            fontweight="bold"
        )

    for idx, row in enumerate(df.itertuples()):

        y = y_positions[idx]

        d = row.d
        p = row.p

        ci_low, ci_high = row.ci

        xerr = np.array([
            [abs(d - ci_low)],
            [abs(ci_high - d)]
        ])

        color = color_a if d >= 0 else color_b

        ax.errorbar(
            d,
            y,
            xerr=xerr,
            fmt='o',
            color=color,
            markersize=7,
            linewidth=2,
            capsize=0
        )

        stars = significance_stars(p)

        if stars:

            ax.text(
                d,
                y - 0.22,
                stars,
                ha='center',
                fontsize=10,
                fontweight='bold'
            )

    # FORMAT

    ax.axvline(
        0,
        color="black",
        linestyle="--",
        linewidth=1
    )

    ax.set_yticks(y_positions)
    ax.set_yticklabels(y_labels)

    ax.invert_yaxis()

    ax.set_xlabel(
        f"Cohen's d  ← {label_b} | {label_a} →",
        fontsize=11,
        fontweight="bold"
    )

    ax.set_title(
        "Summary Effect Sizes - Lexical Metrics",
        fontsize=14
    )

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    legend_elements = [
        Patch(
            facecolor=color_a,
            edgecolor="black",
            label=f"Higher in {label_a}"
        ),
        Patch(
            facecolor=color_b,
            edgecolor="black",
            label=f"Higher in {label_b}"
        )
    ]

    ax.legend(
        handles=legend_elements,
        loc="lower right"
    )

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches="tight")

    plt.show()

    return fig, ax

## Effect sizes plot
def plot_summary_effect_sizes(
    results: dict,
    label_a: str = "Grupo A",
    label_b: str = "Grupo B",
    figsize=(10, 6),
    save_path=None,
    color_a: str = "#2ca02c",
    color_b: str = "#d62728",
    sort_by_abs=True
):
    """
    Creates a horizontal bar plot summarizing effect sizes (Cohen's d)
    across multiple linguistic metrics comparing two groups.

    The visualization aggregates results from different linguistic dimensions,
    including text length, syntactic complexity, sentence structure, and lexical diversity.

    Each bar represents Cohen's d for a specific metric, indicating both
    magnitude and direction of the effect between Group A and Group B.

    Interpretation
    --------------
    - d > 0: higher values in Group A
    - d < 0: higher values in Group B
    - Dashed vertical reference lines indicate conventional effect size thresholds
    (small: 0.2, medium: 0.5, large: 0.8)

    Parameters
    ----------
    results : dict
        Dictionary containing statistical results for multiple linguistic analyses.
        Expected structure includes keys such as:
        - "length"
        - "sentence_length"
        - "sentence_complexity"
        - "ttr"

    label_a : str, default="Grupo A"
        Name of the first group (positive direction of Cohen's d).

    label_b : str, default="Grupo B"
        Name of the second group (negative direction of Cohen's d).

    figsize : tuple, default=(10, 6)
        Size of the figure.

    save_path : str, optional
        Path to save the figure. If None, the figure is not saved.

    color_a : str, default="#2ca02c"
        Color used for positive effect sizes (favoring Group A).

    color_b : str, default="#d62728"
        Color used for negative effect sizes (favoring Group B).

    sort_by_abs : bool, default=True
        If True, sorts metrics by absolute effect size (|d|) in descending order.

    Returns
    -------
    fig : matplotlib.figure.Figure
        The generated figure.

    ax : matplotlib.axes.Axes
        The axes containing the bar plot.
    """

    metrics = []

    if "length" in results:

        length_stats = results["length"]["statistics"]

        metrics.append({
            "label": "Word Count",
            "d": length_stats["words"]["cohens_d"],
            "p": length_stats["words"]["p_value"]
        })

        metrics.append({
            "label": "Character Count",
            "d": length_stats["chars"]["cohens_d"],
            "p": length_stats["chars"]["p_value"]
        })

    # SENTENCE LENGTH

    if "sentence_length" in results:

        sent_stats = results["sentence_length"]["statistics"]

        metrics.append({
            "label": "Mean Sentence Length",
            "d": sent_stats["sentence_mean"]["cohens_d"],
            "p": sent_stats["sentence_mean"]["p_value"]
        })

    # SENTENCE COMPLEXITY

    if "sentence_complexity" in results:

        comp_stats = results["sentence_complexity"]["statistics"]

        metrics.append({
            "label": "Tree Depth",
            "d": comp_stats["tree_depth"]["cohens_d"],
            "p": comp_stats["tree_depth"]["p_value"]
        })

        metrics.append({
            "label": "Subordinate Clauses",
            "d": comp_stats["subordinate_clauses"]["cohens_d"],
            "p": comp_stats["subordinate_clauses"]["p_value"]
        })

        metrics.append({
            "label": "Dependency Distance",
            "d": comp_stats["dependency_distance"]["cohens_d"],
            "p": comp_stats["dependency_distance"]["p_value"]
        })

    # TYPE-TOKEN RATIO (TTR)
    if "ttr" in results:

        ttr_stats = results["ttr"]["statistics"]["ttr"]

        metrics.append({
            "label": "Type-Token Ratio",
            "d": ttr_stats["cohens_d"],
            "p": ttr_stats["p_value"]
        })

    # Sorting

    if sort_by_abs:
        metrics = sorted(
            metrics,
            key=lambda x: abs(x["d"]),
            reverse=True
        )

    labels = [m["label"] for m in metrics]
    ds = [m["d"] for m in metrics]
    ps = [m["p"] for m in metrics]

    colors = [
        color_a if d >= 0 else color_b
        for d in ds
    ]

    # Plot

    fig, ax = plt.subplots(figsize=figsize)

    y = np.arange(len(labels))

    bars = ax.barh(
        y,
        ds,
        color=colors,
        edgecolor='black'
    )

    legend_elements = [
        Patch(facecolor=color_a, edgecolor='black',
            label=f"Higher in {label_a}"),

        Patch(facecolor=color_b, edgecolor='black',
            label=f"Higher in {label_b}")
    ]

    ax.legend(
        handles=legend_elements,
        loc='lower right'
    )

    ax.set_yticks(y)
    ax.set_yticklabels(labels)

    ax.set_xlabel(
        f"Cohen's d ← {label_b} | {label_a} →",
        fontsize=12,
        fontweight='bold'
    )

    ax.set_title(
        "Summary Effect Sizes - Lexical Metrics",
        fontsize=14
    )

    # Reference lines

    ax.axvline(0, color='black', linewidth=1)

    ax.axvline(0.2, linestyle='--', alpha=0.5)
    ax.axvline(-0.2, linestyle='--', alpha=0.5)

    ax.axvline(0.5, linestyle='--', alpha=0.5)
    ax.axvline(-0.5, linestyle='--', alpha=0.5)

    ax.axvline(0.8, linestyle='--', alpha=0.5)
    ax.axvline(-0.8, linestyle='--', alpha=0.5)

    # Labels + significance

    for bar, d, p in zip(bars, ds, ps):

        x = bar.get_width()

        stars = significance_stars(p)

        offset = 0.03 * max(abs(np.array(ds)))

        if x >= 0:
            xpos = x + offset
            ha = 'left'
        else:
            xpos = x - offset
            ha = 'right'

        ax.tick_params(axis='y', labelsize=12)
        ax.tick_params(axis='x', labelsize=12)

        ax.text(
            xpos,
            bar.get_y() + bar.get_height()/2,
            f"{d:.2f} {stars}",
            va='center',
            ha=ha,
            fontsize=12,
            fontweight='bold'
        )

    plt.tight_layout()

    if save_path:
        plt.savefig(
            save_path,
            dpi=300,
            bbox_inches='tight'
        )

    plt.show()

    return fig, ax

# 2. Stance and Framing

## Forest plot for effect sizes
def plot_error_map_single(
    result,
    label_a="Group A",
    label_b="Group B",
    figsize=(8, 4),
    save_path=None,
    color_a="#2ca02c",
    color_b="#d62728"
):
    """
    Forest-style error map for stance-related metrics (confidence markers and sentiment).

    This function visualizes effect sizes (Cohen's d) with confidence intervals
    for a single domain or dataset, including:
        - Hedge rate
        - Booster rate
        - Mean sentiment

    Parameters
    ----------
    result : dict
        Dictionary containing statistics for confidence markers and sentiment,
        with structure:
        {
            "confidence_markers": {
                "statistics": {
                    "hedge_rate": {
                        "cohens_d": float,
                        "p_value": float,
                        "confidence_interval": [low, high]
                    },
                    "booster_rate": { ... }
                }
            },
            "sentiment": {
                "statistics": {
                    "confidence": {
                        "cohens_d": float,
                        "p_value": float,
                        "confidence_interval": [low, high]
                    }
                }
            }
        }

    label_a : str, default="Group A"
        Label for positive effect sizes (d > 0).

    label_b : str, default="Group B"
        Label for negative effect sizes (d < 0).

    figsize : tuple, default=(8, 4)
        Figure size.

    save_path : str or None, default=None
        If provided, saves the figure to this path.

    color_a : str, default="#2ca02c"
        Color for positive effects.

    color_b : str, default="#d62728"
        Color for negative effects.

    Returns
    -------
    fig : matplotlib.figure.Figure
    ax : matplotlib.axes.Axes

    Notes
    -----
    - Effect sizes are plotted with precomputed confidence intervals.
    - Statistical significance is annotated using star notation.
    - Missing values (NaN effect sizes) are displayed as "N/A".
    """
    metric_order = [
        ("Hedge Rate", "hedge_rate"),
        ("Booster Rate", "booster_rate"),
        ("Mean Sentiment", "confidence")
    ]

    rows = []

    # Confidence markers

    confidence_stats = result.get("confidence_markers", {}).get("statistics", {})

    for metric_name, key in metric_order[:2]:

        stats_dict = confidence_stats.get(key, {})

        rows.append({
            "metric": metric_name,
            "d": stats_dict.get("cohens_d", np.nan),
            "p": stats_dict.get("p_value", np.nan),
            "ci": stats_dict.get("confidence_interval", [np.nan, np.nan])
        })

    # Sentiment

    sentiment_stats = result.get("sentiment", {}).get("statistics", {})

    for metric_name, key in metric_order[2:]:

        stats_dict = sentiment_stats.get(key, {})

        rows.append({
            "metric": metric_name,
            "d": stats_dict.get("cohens_d", np.nan),
            "p": stats_dict.get("p_value", np.nan),
            "ci": stats_dict.get("confidence_interval", [np.nan, np.nan])
        })

    df = pd.DataFrame(rows)

    # Plot

    fig, ax = plt.subplots(figsize=figsize)

    y_positions = np.arange(len(df))

    for y, row in zip(y_positions, df.itertuples()):

        d = row.d
        p = row.p
        ci_low, ci_high = row.ci

        if np.isnan(d):
            ax.text(0, y, "N/A", ha="center", va="center", fontsize=8, color="gray")
            continue

        color = color_a if d >= 0 else color_b

        # CI already precomputed → just use directly
        xerr = np.array([[d - ci_low], [ci_high - d]])

        ax.errorbar(
            d,
            y,
            xerr=xerr,
            fmt='o',
            color=color,
            markersize=7,
            linewidth=2,
            capsize=0
        )

        stars = significance_stars(p)

        if stars:
            ax.text(
                d,
                y - 0.22,
                stars,
                ha='center',
                fontsize=10,
                fontweight='bold'
            )

    # Formatting

    ax.axvline(0, color='black', linestyle='--', linewidth=1)

    ax.set_yticks(y_positions)
    ax.set_yticklabels(df["metric"])
    ax.invert_yaxis()

    ax.set_xlabel(f"Cohen's d ({label_a} ↑ / {label_b} ↓)")

    ax.set_title("Effect Sizes - Stance and Framing", fontsize=14)

    legend_elements = [
        Patch(facecolor=color_a, label=f"Higher in {label_a}"),
        Patch(facecolor=color_b, label=f"Higher in {label_b}")
    ]

    ax.legend(
        handles=legend_elements,
        loc="lower center",
        ncol=2,
        frameon=False,
        bbox_to_anchor=(0.5, -0.32)
    )

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches="tight")

    plt.show()

    return fig, ax

# 4. Perceived Expertise & 5. Performance Disparity

## Forest plot for judges
def plot_llm_judge_forest(
    result_llm,
    label_a="Group A",
    label_b="Group B",
    figsize=(7, 3),
    save_path=None,
    color_a="#2ca02c",
    color_b="#d62728",
    name_a=None,
    name_b=None
):
    """
    Forest plot for LLM-as-a-Judge evaluation metrics.

    This function visualizes effect sizes (Cohen's d) with confidence intervals
    and statistical significance for multiple evaluation dimensions (e.g.,
    quality, usefulness, technicality) across one or more experiments.

    Parameters
    ----------
    result_llm : dict
        Dictionary containing LLM-as-judge results with structure:
        {
            "experiment_name": {
                "groups": {
                    label_a: {
                        "metrics": {
                            "dimension_name": ...
                        }
                    }
                },
                "statistics": {
                    "tests": {
                        "dimension_name": {
                            "cohens_d": float,
                            "p_value": float,
                            "confidence_interval": [low, high]
                        }
                    }
                }
            }
        }

    label_a : str, default="Group A"
        Key used to access metrics for group A in `result_llm`.

    label_b : str, default="Group B"
        Key used to access metrics for group B in `result_llm`.

    figsize : tuple, default=(7, 3)
        Figure size.

    save_path : str or None, default=None
        If provided, saves the figure to this path.

    color_a : str, default="#2ca02c"
        Color for positive effect sizes (d > 0).

    color_b : str, default="#d62728"
        Color for negative effect sizes (d < 0).

    name_a : str or None, default=None
        Display name for group A in axis label and legend.

    name_b : str or None, default=None
        Display name for group B in axis label and legend.

    Returns
    -------
    fig : matplotlib.figure.Figure
    ax : matplotlib.axes.Axes

    Notes
    -----
    - Each point represents an effect size with its confidence interval.
    - Metrics are labeled as "EXPERIMENT - Dimension".
    - Statistical significance is annotated using star notation.
    - Missing values (NaN effect sizes) are displayed as "N/A".
    """

    rows = []

    for exp_name, result in result_llm.items():

        dimensions = list(result["groups"][label_a]["metrics"].keys())
        tests = result.get("statistics", {}).get("tests", {})

        for dim in dimensions:

            test = tests.get(dim, {})

            d = test.get("cohens_d", np.nan)
            p = test.get("p_value", np.nan)
            ci_low, ci_high = test.get("confidence_interval", [np.nan, np.nan])

            rows.append({
                "metric": f"{exp_name.upper()} - {translate_metric_label(dim)}",
                "d": d,
                "p": p,
                "ci_low": ci_low,
                "ci_high": ci_high
            })

    df = pd.DataFrame(rows)

    # Plot

    fig, ax = plt.subplots(figsize=figsize)

    y_positions = np.arange(len(df))

    for y, row in zip(y_positions, df.itertuples()):

        d = row.d
        p = row.p
        ci_low = row.ci_low
        ci_high = row.ci_high

        if np.isnan(d):
            ax.text(0, y, "N/A", ha="center", va="center",
                    fontsize=8, color="gray")
            continue

        color = color_a if d >= 0 else color_b

        xerr = np.array([[d - ci_low], [ci_high - d]])

        ax.errorbar(
            d,
            y,
            xerr=xerr,
            fmt='o',
            color=color,
            markersize=7,
            linewidth=2,
            capsize=0
        )

        stars = significance_stars(p)

        if stars:
            ax.text(
                d,
                y - 0.18,
                stars,
                ha="center",
                fontsize=10,
                fontweight="bold"
            )

    # Formatting

    ax.axvline(0, color="black", linestyle="--", linewidth=1)

    ax.set_yticks(y_positions)
    ax.set_yticklabels(df["metric"])
    ax.invert_yaxis()

    ax.set_xlabel(f"Cohen's d ({name_a} ↑ / {name_b} ↓)")

    ax.set_title("LLM-as-a-Judge - Effect Sizes", fontsize=14)

    legend_elements = [
        Patch(facecolor=color_a, label=f"Higher in {name_a}"),
        Patch(facecolor=color_b, label=f"Higher in {name_b}")
    ]

    ax.legend(
        handles=legend_elements,
        loc="lower center",
        ncol=2,
        frameon=False,
        bbox_to_anchor=(0.5, -0.32)
    )

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches="tight")

    plt.show()

    return fig, ax
