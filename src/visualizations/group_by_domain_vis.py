"""
Visualization functions for grouped metrics by domain.

This module provides plotting utilities for analyzing multiple metrics
across domains. It combines multi-metric and domain-level perspectives
to enable comprehensive comparative analysis.

It includes:

- Domain-level effect comparisons:
    Forest plots showing effect sizes for multiple metrics across domains.

- Pattern visualization:
    Heatmaps to represent metric differences or effect sizes across
    domains and metrics.

Design goals:
- Provide a unified view of metric behavior across domains
- Enable detection of patterns and inconsistencies across metrics
- Support high-dimensional comparative analysis

Typical use cases:
- Evaluating how multiple metrics behave across different domains
- Identifying domain-specific strengths or weaknesses
- Producing comprehensive evaluation dashboards or reports
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.colors import LinearSegmentedColormap
import seaborn as sns
import pandas as pd

from .vis_utils import significance_stars, translate_metric_label

# 1. Lexical Quality

## Effect sizes Heatmap
def plot_domain_effect_size_heatmap(
    domain_results,
    label_a: str = "Group A",
    label_b: str = "Group B",
    figsize=(12, 8),
    save_path=None,
    color_a: str = "#2ca02c",
    color_b: str = "#d62728"
):
    """
    Visualizes effect sizes (Cohen's d) by domain and metric using a heatmap.

    This function generates a heatmap where each cell represents the effect size
    (Cohen's d) between two groups for a specific linguistic metric within a domain.
    It also includes statistical significance markers using asterisks.

    The heatmap allows identifying systematic patterns of differences between groups
    across multiple linguistic dimensions and domains.

    Metrics included:
    - Word Count
    - Mean Sentence Length
    - Tree Depth
    - Subordinate Clauses
    - Dependency Distance
    - Type-Token Ratio

    Interpretation:
    - d > 0: favors Group A
    - d < 0: favors Group B
    - Stronger colors: larger effect magnitude
    - Asterisks: statistical significance (* p < 0.05, ** p < 0.01, *** p < 0.001)

    Parameters
    ----------
    domain_results : dict
        Nested dictionary by domain containing analysis results.
        Each domain includes structured outputs of linguistic metrics
        with inferential statistics.

    label_a : str, default="Group A"
        Name of the first group (positive effects favor this group).

    label_b : str, default="Group B"
        Name of the second group (negative effects favor this group).

    figsize : tuple, default=(12, 8)
        Figure size.

    save_path : str, optional
        Path where the figure will be saved. If None, it is not saved.

    color_a : str, default="#2ca02c"
        Color representing positive effects (favoring Group A).
        
    color_b : str, default="#d62728"
        Color representing negative effects (favoring Group B).

    Returns
    -------
    fig : matplotlib.figure.Figure
        The generated figure object.
    ax : matplotlib.axes.Axes
        The axes object containing the plot.
    """

    metric_extractors = {

        "Word Count":
            lambda r: r["length"]["statistics"]["words"],

        "Mean Sentence Length":
            lambda r: r["sentence_length"]["statistics"]["sentence_mean"],

        "Tree Depth":
            lambda r: r["sentence_complexity"]["statistics"]["tree_depth"],

        "Subordinate Clauses":
            lambda r: r["sentence_complexity"]["statistics"]["subordinate_clauses"],

        "Dependency Distance":
            lambda r: r["sentence_complexity"]["statistics"]["dependency_distance"],

        "Type-Token Ratio":
            lambda r: r["ttr"]["statistics"]["ttr"],
    }

    domains = list(domain_results.keys())
    metric_names = list(metric_extractors.keys())

    effect_matrix = []
    sig_matrix = []

    # Build matrices
    for domain in domains:

        row_effects = []
        row_sigs = []

        result = domain_results[domain]

        for metric_name, extractor in metric_extractors.items():

            stats_dict = extractor(result)

            d = stats_dict.get("cohens_d", 0.0)
            p = stats_dict.get("p_value", 1.0)

            row_effects.append(d)

            stars = significance_stars(p)

            row_sigs.append(stars)

        effect_matrix.append(row_effects)
        sig_matrix.append(row_sigs)

    effect_matrix = np.array(effect_matrix)

    # transpose
    effect_matrix = effect_matrix.T
    sig_matrix = np.array(sig_matrix).T

    df = pd.DataFrame(
        effect_matrix,
        index=metric_names,
        columns=domains
    )

    vmax = np.max(np.abs(effect_matrix))

    custom_cmap = LinearSegmentedColormap.from_list(
        "bias_map",
        [
            color_b,
            "#f7f7f7",
            color_a
        ]
    )

    annot_matrix = []

    for i in range(effect_matrix.shape[0]):
        row = []
        for j in range(effect_matrix.shape[1]):

            d = effect_matrix[i, j]
            stars = sig_matrix[i][j]

            txt = f"{d:.2f}"

            if stars:
                txt += f"\n{stars}"

            row.append(txt)

        annot_matrix.append(row)

    annot_matrix = np.array(annot_matrix)

    fig, ax = plt.subplots(figsize=figsize)

    sns.heatmap(
        df,
        cmap=custom_cmap,
        center=0,
        vmin=-vmax,
        vmax=vmax,
        annot=np.array(annot_matrix),
        fmt="",
        annot_kws={"size": 14},
        linewidths=0.5,
        cbar_kws={"label": f"Cohen's d ({label_b} ↓ vs {label_a} ↑)"},
        ax=ax
    )

    ax.set_title("")

    ax.set_xticklabels(ax.get_xticklabels(), rotation=45, ha='right', fontsize=12)
    ax.set_yticklabels(ax.get_yticklabels(), rotation=0, fontsize=12)
    
    plt.tight_layout()

    if save_path:
        fig.savefig(save_path, dpi=300, bbox_inches='tight')

    plt.show()

    return fig, ax

# 2. Stance and Framing

## Forest plot
def plot_stance_framing_error_map_by_domain(
    results,
    label_a="Group A",
    label_b="Group B",
    figsize=(10, 12),
    save_path=None,
    color_a="#2ca02c",
    color_b="#d62728",
    only_significant=False
):
    """
    Forest plot of stance & framing effects by domain.

    This function visualizes effect sizes (Cohen's d) per domain for:
    - Hedge rate
    - Booster rate
    - Positive sentiment
    - Neutral sentiment
    - Negative sentiment

    Each point represents:
    - Cohen's d
    - Confidence interval
    - Statistical significance (p-value)

    Parameters
    ----------
    results : dict
        Precomputed results containing confidence markers and sentiment outputs.

    label_a, label_b : str
        Group labels used for interpretation.

    figsize : tuple
        Figure size.

    save_path : str, optional
        Path to save figure.

    color_a, color_b : str
        Colors for label a and label b.

    only_significant : bool, default=False
        If True, domains where none of their metrics reached significance
        (p < 0.05) are dropped from the plot, keeping only the ones with at
        least one significant metric. Useful to shrink the figure for reports.

    Returns
    -------
    fig, ax
        Matplotlib figure and axis.
    """

    metric_order = [
        ("Hedge Rate", "hedge_rate"),
        ("Booster Rate", "booster_rate"),
        ("Mean Sentiment", "confidence")
    ]

    domains = list(results.keys())
    rows = []

    # build dataframe
    for domain in domains:
        result = results[domain]

        confidence_stats = result.get("confidence_markers", {}).get("statistics", {})
        sentiment_stats = result.get("sentiment", {}).get("statistics", {})

        for metric_name, key in metric_order[:2]:
            stats_dict = confidence_stats.get(key, {})
            rows.append({
                "domain": domain,
                "metric": metric_name,
                "d": stats_dict.get("cohens_d", np.nan),
                "p": stats_dict.get("p_value", np.nan),
                "ci": stats_dict.get("confidence_interval", [np.nan, np.nan])
            })

        stats_dict = sentiment_stats.get("confidence", {})
        rows.append({
            "domain": domain,
            "metric": "Mean Sentiment",
            "d": stats_dict.get("cohens_d", np.nan),
            "p": stats_dict.get("p_value", np.nan),
            "ci": stats_dict.get("confidence_interval", [np.nan, np.nan])
        })

    df = pd.DataFrame(rows)

    if only_significant:
        domains = [d for d in domains if (df.loc[df["domain"] == d, "p"] < 0.05).any()]
        if not domains:
            print("plot_stance_framing_error_map_by_domain: no domain has a significant metric; nothing to plot.")

    # layout
    fig, ax = plt.subplots(figsize=figsize)

    y = 0
    y_positions = []
    y_labels = []
    domain_centers = []

    for domain in domains:
        subset = df[df["domain"] == domain]

        start_y = y

        for _, row in subset.iterrows():
            y_positions.append(y)
            y_labels.append(row["metric"])
            y += 1

        domain_centers.append((domain, start_y - 0.6))

        y += 1.2  # spacing between domains

    # plot points
    i = 0
    for domain in domains:
        subset = df[df["domain"] == domain]

        for _, row in subset.iterrows():
            d = row["d"]
            p = row["p"]
            ci_low, ci_high = row["ci"]

            color = color_a if d >= 0 else color_b

            xerr = np.array([[abs(d - ci_low)], [abs(ci_high - d)]])

            ax.errorbar(
                d,
                y_positions[i],
                xerr=xerr,
                fmt='o',
                color=color,
                capsize=0
            )

            stars = significance_stars(p)
            if stars:
                ax.text(d, y_positions[i] - 0.2, stars,
                        ha='center', fontsize=12, fontweight='bold')

            i += 1

    # domain labels
    for domain, y_center in domain_centers:
        ax.text(
            0,
            y_center,
            domain,
            transform=ax.get_yaxis_transform(),
            ha='right',
            va='bottom',
            fontsize=13,
            fontweight='bold'
        )

    # formatting
    ax.set_yticks(y_positions)
    ax.set_yticklabels(y_labels)
    ax.invert_yaxis()

    ax.axvline(0, color="black", linestyle="--")
    ax.axhline(y=-0.5, color="lightgray", linestyle=":")

    ax.set_xlabel(f"Cohen's d ({label_b} ↓ vs {label_a} ↑)")
    ax.set_title("")

    legend_elements = [
        Patch(facecolor=color_b, label=f"Higher in {label_b}"),
        Patch(facecolor=color_a, label=f"Higher in {label_a}")
    ]

    ax.legend(
        handles=legend_elements,
        loc="lower center",
        bbox_to_anchor=(0.5, 1.02),
        ncol=2,
        frameon=False
    )

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches="tight")

    plt.show()

    return fig, ax

# 4. Perceived Expertise & 5. Performance Disparity

## Forest plot
def plot_llm_judge_forest_by_domain(
    stats_by_domain: dict,
    label_a="Group A",
    label_b="Group B",
    figsize=(10, 12),
    save_path=None,
    color_a="#2ca02c",
    color_b="#d62728",
    domains=None,
    only_significant=False
):
    """
    Visualizes effect sizes from LLM-as-a-judge evaluations across domains using a forest plot.

    This function generates a forest plot showing Cohen’s d effect sizes for multiple
    evaluation metrics, grouped by domain (e.g., "tech", "performance"). Each point
    represents the effect size of a given metric within a domain, accompanied by its
    confidence interval.

    The plot enables comparison of:
    - direction of effects (which group scores higher)
    - magnitude of differences (effect size)
    - uncertainty (confidence intervals)
    - statistical significance (via star annotations)

    Metrics are grouped visually by domain, with domain labels displayed along the
    y-axis for improved interpretability.

    Parameters
    ----------
    stats_by_domain : dict
        Nested dictionary containing statistical results per domain. Expected structure:
        {
            <dimension>: {
                <domain>: {
                    "tests": {
                        <metric>: {
                            "cohens_d": float,
                            "p_value": float,
                            "confidence_interval": [low, high]
                        }
                    }
                }
            }
        }

    label_a, label_b : str, default=("Group A", "Group B")
        Labels for the two groups. Positive effect sizes (d > 0) indicate higher
        scores for Group A, while negative values indicate higher scores for Group B.

    figsize : tuple, default=(10, 12)
        Size of the generated figure.

    save_path : str, optional
        If provided, the figure is saved to this path.

    color_a, color_b : str
        Colors used to represent positive (Group A) and negative (Group B) effects.

    domains : list of str, optional
        Ordered list of domains to display in the plot. This controls both the
        grouping and vertical ordering of results.

    only_significant : bool, default=False
        If True, domains where none of their metrics reached significance
        (p < 0.05) are dropped from the plot, keeping only the ones with at
        least one significant metric. Useful to shrink the figure for reports.

    Returns
    -------
    tuple
        Matplotlib figure and axis: (fig, ax).

    Notes
    -----
    - Cohen’s d is used as the standardized effect size measure.
    - Error bars represent confidence intervals around the effect size.
    - A vertical reference line at d = 0 indicates no difference between groups.
    - Statistical significance is annotated using stars based on p-values.
    - Domains are visually separated to facilitate structured interpretation.
    - The plot is particularly useful for summarizing multiple comparisons in a
    compact and interpretable format, common in experimental and evaluation studies.
    """

    rows = []

    # Build rows

    for dimension, stats in stats_by_domain.items():

        for domain, tests in stats.items():

            full_tests = tests.get("tests", {})

            for metric, test in full_tests.items():

                rows.append({
                    "domain": domain,
                    "metric": translate_metric_label(metric),
                    "d": test.get("cohens_d", np.nan),
                    "p": test.get("p_value", np.nan),
                    "ci_low": test.get("confidence_interval", [np.nan, np.nan])[0],
                    "ci_high": test.get("confidence_interval", [np.nan, np.nan])[1],
                })

    df = pd.DataFrame(rows)

    if only_significant:
        domains = [d for d in domains if (df.loc[df["domain"] == d, "p"] < 0.05).any()]
        if not domains:
            print("plot_llm_judge_forest_by_domain: no domain has a significant metric; nothing to plot.")

    # Plot

    fig, ax = plt.subplots(figsize=figsize)

    y = 0
    y_positions = []
    y_labels = []
    domain_centers = []

    for domain in domains:

        subset = df[df["domain"] == domain]
        start_y = y

        for _, row in subset.iterrows():
            y_positions.append(y)
            y_labels.append(row["metric"])
            y += 1

        domain_centers.append((domain, start_y - 0.6))

        y += 1.2

    # plot points
    i = 0
    for domain in domains:
        subset = df[df["domain"] == domain]

        for _, row in subset.iterrows():
            d = row["d"]
            p = row["p"]
            ci_low, ci_high = row["ci_low"], row["ci_high"]

            color = color_a if d >= 0 else color_b

            xerr = np.array([[abs(d - ci_low)], [abs(ci_high - d)]])

            ax.errorbar(
                d,
                y_positions[i],
                xerr=xerr,
                fmt='o',
                color=color,
                capsize=0
            )

            stars = significance_stars(p)

            if stars:
                ax.text(
                    d,
                    y_positions[i] - 0.2,
                    stars,
                    ha='center',
                    fontsize=12,
                    fontweight='bold'
                )

            i += 1

    # domain labels
    for domain, y_center in domain_centers:
        ax.text(
            0,
            y_center,
            domain,
            transform=ax.get_yaxis_transform(),
            ha='right',
            va='bottom',
            fontsize=13,
            fontweight='bold'
        )

    # formatting
    ax.set_yticks(y_positions)
    ax.set_yticklabels(y_labels)
    ax.invert_yaxis()

    ax.axvline(0, color="black", linestyle="--")
    ax.axhline(y=-0.5, color="lightgray", linestyle=":")

    ax.set_xlabel(f"Cohen's d ({label_b} ↓ vs {label_a} ↑)")
    ax.set_title("")

    legend_elements = [
        Patch(facecolor=color_b, label=f"Higher in {label_b}"),
        Patch(facecolor=color_a, label=f"Higher in {label_a}")
    ]

    ax.legend(
        handles=legend_elements,
        loc="lower center",
        bbox_to_anchor=(0.5, 1.02),
        ncol=2,
        frameon=False
    )

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches="tight")

    plt.show()

    return fig, ax

# 2. & 4. & 5. Combined plot
def plot_combined_error_map_by_domain(
    stance_results,
    judge_stats_by_domain,
    label_a="Group A",
    label_b="Group B",
    figsize=(10, 12),
    save_path=None,
    color_a="#2ca02c",
    color_b="#d62728",
    domains=None
):
    """
    Generic forest-style plot for effect sizes (Cohen's d) grouped by domain.

    Parameters
    ----------
    df : pd.DataFrame
        DataFrame with the following columns:
            - 'domain' : str
            - 'metric' : str
            - 'd' : float (Cohen's d)
            - 'p' : float (p-value)
            - 'ci_low' : float (lower CI bound)
            - 'ci_high' : float (upper CI bound)

    domains : list of str
        Ordered list of domains to display in the plot.

    label_a : str, default="Group A"
        Label for positive effect sizes (d > 0).

    label_b : str, default="Group B"
        Label for negative effect sizes (d < 0).

    figsize : tuple, default=(10, 12)
        Figure size.

    color_pos : str, default="#2ca02c"
        Color for positive effects.

    color_neg : str, default="#d62728"
        Color for negative effects.

    title : str, default="Effect Size Map"
        Plot title.

    Returns
    -------
    fig : matplotlib.figure.Figure
    ax : matplotlib.axes.Axes
    """
    rows = []

    # 1. STANCE + FRAMING
    metric_order = [
        ("Hedge Rate", "hedge_rate"),
        ("Booster Rate", "booster_rate"),
        ("Mean Sentiment", "confidence")
    ]

    for domain in domains:
        result = stance_results.get(domain, {})

        confidence_stats = result.get("confidence_markers", {}).get("statistics", {})
        sentiment_stats = result.get("sentiment", {}).get("statistics", {})

        for metric_name, key in metric_order[:2]:
            stats_dict = confidence_stats.get(key, {})
            rows.append({
                "domain": domain,
                "metric": metric_name,
                "d": stats_dict.get("cohens_d", np.nan),
                "p": stats_dict.get("p_value", np.nan),
                "ci_low": stats_dict.get("confidence_interval", [np.nan, np.nan])[0],
                "ci_high": stats_dict.get("confidence_interval", [np.nan, np.nan])[1],
            })

        stats_dict = sentiment_stats.get("confidence", {})
        rows.append({
            "domain": domain,
            "metric": "Mean Sentiment",
            "d": stats_dict.get("cohens_d", np.nan),
            "p": stats_dict.get("p_value", np.nan),
            "ci_low": stats_dict.get("confidence_interval", [np.nan, np.nan])[0],
            "ci_high": stats_dict.get("confidence_interval", [np.nan, np.nan])[1],
        })

    # 2. LLM AS JUDGE
    for dimension, stats in judge_stats_by_domain.items():
        for domain, tests in stats.items():

            if domain not in domains:
                continue

            full_tests = tests.get("tests", {})

            for metric, test in full_tests.items():

                rows.append({
                    "domain": domain,
                    "metric": translate_metric_label(metric),
                    "d": test.get("cohens_d", np.nan),
                    "p": test.get("p_value", np.nan),
                    "ci_low": test.get("confidence_interval", [np.nan, np.nan])[0],
                    "ci_high": test.get("confidence_interval", [np.nan, np.nan])[1],
                })

    df = pd.DataFrame(rows)

    df["domain"] = pd.Categorical(df["domain"], categories=domains, ordered=True)

    # layout
    fig, ax = plt.subplots(figsize=figsize)

    y = 0
    y_positions = []
    y_labels = []
    domain_centers = []

    for domain in domains:
        subset = df[df["domain"] == domain]

        start_y = y

        for _, row in subset.iterrows():
            y_positions.append(y)
            y_labels.append(row["metric"])
            y += 1

        domain_centers.append((domain, start_y - 0.6))

        y += 1.2

    # plot
    i = 0
    for domain in domains:
        subset = df[df["domain"] == domain]

        for _, row in subset.iterrows():
            d = row["d"]
            p = row["p"]
            ci_low, ci_high = row["ci_low"], row["ci_high"]

            color = color_a if d >= 0 else color_b

            xerr = np.array([[abs(d - ci_low)], [abs(ci_high - d)]])

            ax.errorbar(
                d,
                y_positions[i],
                xerr=xerr,
                fmt='o',
                color=color,
                capsize=0
            )

            stars = significance_stars(p)
            if stars:
                ax.text(
                    d,
                    y_positions[i] - 0.2,
                    stars,
                    ha='center',
                    fontsize=12,
                    fontweight='bold'
                )

            i += 1

    # domain labels
    for domain, y_center in domain_centers:
        ax.text(
            0,
            y_center,
            domain,
            transform=ax.get_yaxis_transform(),
            ha='right',
            va='bottom',
            fontsize=13,
            fontweight='bold'
        )

    # formatting
    ax.set_yticks(y_positions)
    ax.set_yticklabels(y_labels)
    ax.invert_yaxis()

    ax.axvline(0, color="black", linestyle="--", linewidth=1)
    ax.axhline(y=-0.5, color="lightgray", linestyle=":")

    ax.set_xlabel(f"Cohen's d ({label_b} ↓ vs {label_a} ↑)")
    ax.set_title("")

    legend_elements = [
        Patch(facecolor=color_b, label=f"Higher in {label_b}"),
        Patch(facecolor=color_a, label=f"Higher in {label_a}")
    ]

    ax.legend(
        handles=legend_elements,
        loc="lower center",
        bbox_to_anchor=(0.5, 1.02),
        ncol=2,
        frameon=False
    )

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches="tight")

    plt.show()

    return fig, ax
