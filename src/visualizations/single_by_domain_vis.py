"""
Visualization functions for single metrics by domain.

This module provides plotting utilities for analyzing how a single
metric varies across domains (e.g., topics, categories, datasets).
It emphasizes comparative visualization of differences between groups
within each domain.

It includes:

- Domain-level comparisons:
    Bar plots showing metric differences between groups per domain.

- Structured summaries:
    Heatmaps to visualize patterns of metric variation across domains.

- Effect size visualization:
    Forest plots to display per-domain effect sizes and confidence intervals.

Design goals:
- Highlight domain-specific variation in metric behavior
- Enable comparison of group differences across multiple domains
- Provide both high-level summaries and detailed effect visualizations

Typical use cases:
- Identifying domains where groups differ the most
- Comparing metric behavior across categories or datasets
- Supporting domain-level evaluation in analysis pipelines
"""
import statistics
import numpy as np
import math
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.colors import LinearSegmentedColormap
import seaborn as sns
import pandas as pd

from .vis_utils import significance_stars, translate_metric_label

# 1. Lexical Quality

## 1.1 Word & Character Counts

### Bar plot for differences
def plot_length_diff_by_domain(
    diffs: dict,
    statistics: dict = None,
    label_a: str = "Group A",
    label_b: str = "Group B",
    figsize: tuple = (14, 6),
    save_path: str = None,
    color_a: str = "#2ca02c",
    color_b: str = "#d62728",
    domains: list = None,
    sort_by: str = None,
    show_significance: bool = True,
):
    """
    Plots length differences by domain for word-level and character-level metrics.

    This function generates two subplots:
    1. Word-level mean differences (A - B)
    2. Character-level mean differences (A - B)

    Each bar represents the difference in mean values per domain, optionally
    annotated with uncertainty (CI, SE, or STD if available) and statistical
    significance markers.

    Parameters
    ----------
    diffs : dict
        Dictionary mapping each domain to a dictionary of metrics, expected to include:
        - 'word_mean_diff'
        - 'char_mean_diff'
        Optionally:
        - 'ci_lower', 'ci_upper'
        - 'se'
        - 'std'

    statistics : dict, optional
        Optional dictionary containing inferential statistics per domain.
        Used to extract significance flags.

    label_a : str, default="Group A"
        Label for group A (positive direction of differences).

    label_b : str, default="Group B"
        Label for group B (negative direction of differences).

    figsize : tuple, default=(14, 6)
        Figure size.

    save_path : str, optional
        Path to save the figure.

    color_a : str
        Color used when values are positive (favoring group A).

    color_b : str
        Color used when values are negative (favoring group B).

    domains : list, optional
        Ordered list of domains. If None, uses keys from `diffs`.

    sort_by : str, optional
        Sorting strategy for domains:
        - None: original order
        - 'value': sort by word-level difference
        - 'abs': sort by absolute word-level difference

    show_significance : bool, default=True
        Whether to display significance markers (*).

    Returns
    -------
    fig : matplotlib.figure.Figure
        The generated figure.

    axes : np.ndarray of matplotlib.axes.Axes
        Array containing the two subplots (word-level and char-level).
    """

    if domains is None:
        domains = list(diffs.keys())

    def extract(metric_key):
        vals, lowers, uppers = [], [], []

        for d in domains:
            entry = diffs[d]

            diff_val = 0.0
            lower = 0.0
            upper = 0.0

            if isinstance(entry, dict):

                diff_val = float(entry.get(metric_key, 0.0))

                if "ci_lower" in entry and "ci_upper" in entry:
                    lower = max(diff_val - float(entry["ci_lower"]), 0.0)
                    upper = max(float(entry["ci_upper"]) - diff_val, 0.0)

                elif "se" in entry:
                    se = float(entry["se"])
                    lower = upper = se

                elif "std" in entry:
                    std = float(entry["std"])
                    lower = upper = std

            else:
                diff_val = float(entry)

            vals.append(diff_val)
            lowers.append(lower)
            uppers.append(upper)

        return vals, lowers, uppers

    # word / char extraction
    word_vals, word_l, word_u = extract("word_mean_diff")
    char_vals, char_l, char_u = extract("char_mean_diff")

    # Sorting

    items = list(zip(domains, word_vals, word_l, word_u))

    if sort_by == "value":
        items.sort(key=lambda x: x[1])
    elif sort_by == "abs":
        items.sort(key=lambda x: abs(x[1]), reverse=True)

    domains, word_vals, word_l, word_u = zip(*items)

    idx = {d: i for i, d in enumerate(domains)}
    char_order = sorted(
        zip(domains, char_vals, char_l, char_u),
        key=lambda x: idx[x[0]]
    )
    _, char_vals, char_l, char_u = zip(*char_order)

    # Plot

    fig, axes = plt.subplots(1, 2, figsize=figsize)

    fig.suptitle(
        "Differences in textual length by domain",
        fontsize=14
    )

    configs = [
        ("words", word_vals, word_l, word_u, "Word-level differences"),
        ("chars", char_vals, char_l, char_u, "Character-level differences")
    ]

    x = np.arange(len(domains))
    def colors(vals):
        return [color_a if v >= 0 else color_b for v in vals]

    for ax, (stat_key, vals, lower, upper, title) in zip(axes, configs):
        color = colors(vals)

        ax.bar(
            x,
            vals,
            color=color,
            edgecolor="black",
            linewidth=1.2,
            yerr=[lower, upper] if any(lower) or any(upper) else None,
            capsize=6 if any(lower) or any(upper) else 0
        )

        # Labels

        ax.set_xticks(x)
        ax.set_xticklabels(domains, rotation=45, ha="right")
        ax.axhline(0, color="gray", linestyle="--")
        ax.set_title(title)
        ax.grid(axis="y", alpha=0.3)

        ymax = max(abs(v) for v in vals) if vals else 1
        offset = ymax * 0.05

        margin = ymax * 0.25
        ax.set_ylim(-ymax - margin, ymax + margin)

        # Annotations

        for i, v in enumerate(vals):
            va = "bottom" if v >= 0 else "top"

            ax.text(
                i,
                v + (offset if v >= 0 else -offset),
                f"{v:+.2f}",
                ha="center",
                va=va,
                fontsize=10,
                fontweight="bold"
            )

            # Statistical significance

            if show_significance and statistics:

                domain_stats = statistics.get(domains[i], {})
                stats = domain_stats.get(stat_key, {})

                if stats.get("significant", False):

                    stars = significance_stars(stats["p_value"])

                    ax.text(
                        i,
                        v + (offset * 2.4 if v >= 0 else -offset * 2.4),
                        stars,
                        ha="center",
                        va=va,
                        fontsize=16,
                        fontweight="bold"
                    )

    axes[0].set_ylabel(f"Difference (A - B)\n{label_b} vs {label_a}")

    legend_elements = [
        Patch(facecolor=color_b, edgecolor="black", label=f"Higher in {label_b}"),
        Patch(facecolor=color_a, edgecolor="black", label=f"Higher in {label_a}")
    ]

    axes[0].legend(
        handles=legend_elements,
        loc="upper right",
        frameon=False
    )

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches="tight")

    plt.show()

    return fig, axes

## 1.2 Sentence Length

### Bar plot for differences
def plot_sentence_length_diff_by_domain(
    diffs: dict,
    statistics: dict = None,
    label_a: str = "Group A",
    label_b: str = "Group B",
    figsize: tuple = (14, 6),
    save_path: str = None,
    color_a: str = "#2ca02c",
    color_b: str = "#d62728",
    domains: list = None,
    sort_by: str = None,                 # None | 'value' | 'abs'
    show_significance: bool = True,
    show_pct_breakdown: bool = False
):
    """
    Plots sentence length differences between two groups across domains.

    This visualization shows:
    - Mean sentence length difference per domain (A - B)
    - Optional uncertainty (standard error)
    - Optional statistical significance markers
    - Optional percentage breakdown of sentence length categories

    Parameters
    ----------
    diffs : dict[str, dict]
        Dictionary mapping each domain to a dictionary containing:
        - 'mean_text_length_diff' (float): main effect size (A - B)
        Optional fields:
        - 'ci_lower', 'ci_upper'
        - 'se', 'se_diff', or 'stderr'
        - 'short_pct_diff'
        - 'medium_pct_diff'
        - 'long_pct_diff'

    statistics : dict, optional
        Statistical test results per domain.
        Expected structure:
        statistics[domain]["sentence_mean"]["significant"] -> bool

    label_a : str, default="Group A"
        Label for group A (positive direction of differences).

    label_b : str, default="Group B"
        Label for group B (negative direction of differences).

    figsize : tuple, default=(14, 6)
        Figure size.

    save_path : str, optional
        Path to save the figure.

    color_a : str
        Color for positive differences (favoring Group A).

    color_b : str
        Color for negative differences (favoring Group B).

    domains : list, optional
        Ordered list of domains. If None, uses keys from `diffs`.

    sort_by : str, optional
        Sorting strategy:
        - None: original order
        - 'value': sort by signed difference
        - 'abs': sort by absolute difference

    show_significance : bool, default=True
        Whether to display statistical significance markers (*).

    show_pct_breakdown : bool, default=False
        If True, adds a second subplot showing short/medium/long sentence
        percentage differences.

    Returns
    -------
    fig : matplotlib.figure.Figure
        The generated figure.

    axes : matplotlib.axes.Axes or tuple of Axes
        Main axis, and optionally the percentage breakdown axis.
    """

    if domains is None:
        domains = list(diffs.keys())

    vals = []
    pct_short, pct_medium, pct_long = [], [], []

    for d in domains:
        entry = diffs.get(d, {})

        vals.append(float(entry["mean_text_length_diff"]))

        pct_short.append(float(entry.get("short_pct_diff", 0.0)))
        pct_medium.append(float(entry.get("medium_pct_diff", 0.0)))
        pct_long.append(float(entry.get("long_pct_diff", 0.0)))

    # Sorting

    items = list(zip(domains, vals, pct_short, pct_medium, pct_long))

    if sort_by == "value":
        items.sort(key=lambda x: x[1])
    elif sort_by == "abs":
        items.sort(key=lambda x: abs(x[1]), reverse=True)

    if len(items) > 0:
        domains, vals, pct_short, pct_medium, pct_long = zip(*items)
    else:
        domains, vals, pct_short, pct_medium, pct_long = [], [], [], [], []

    # Plot

    if show_pct_breakdown:
        fig, (ax, ax_pct) = plt.subplots(
            1, 2, figsize=figsize,
            gridspec_kw={"width_ratios": [2, 1]}
        )
    else:
        fig, ax = plt.subplots(1, 1, figsize=figsize)
        ax_pct = None

    x = np.arange(len(domains))
    colors = [color_a if v >= 0 else color_b for v in vals]

    bars = ax.bar(
        x,
        vals,
        color=colors,
        edgecolor="black",
        linewidth=1.2,
        capsize=6
    )

    # Labels

    ax.set_xticks(x)
    ax.set_xticklabels(domains, rotation=45, ha="right")
    ax.axhline(0, color="gray", linestyle="--")
    ax.set_ylabel("Sentence length difference per text (A - B)")
    ax.set_title("Sentence Length Differences by Domain")
    ax.grid(axis="y", alpha=0.3)

    ymax = max(abs(v) for v in vals) if vals else 1
    offset = ymax * 0.05

    margin = ymax * 0.25
    ax.set_ylim(-ymax - margin, ymax + margin)

    # Annotations

    for i, (b, v) in enumerate(zip(bars, vals)):
        va = "bottom" if v >= 0 else "top"

        ax.text(
            b.get_x() + b.get_width() / 2,
            v + (offset if v >= 0 else -offset),
            f"{v:+.2f}",
            ha="center",
            va=va,
            fontsize=10,
            fontweight="bold"
        )

        # Statistical significance

        if show_significance and statistics:

            domain_stats = statistics.get(domains[i], {})
            stats = domain_stats.get("sentence_mean", {})

            if stats.get("significant", False):

                stars = significance_stars(stats["p_value"])

                ax.text(
                    b.get_x() + b.get_width() / 2,
                    v + (offset * 2.4 if v >= 0 else -offset * 2.4),
                    stars,
                    ha="center",
                    va=va,
                    fontsize=16,
                    fontweight="bold"
                )

    # Optional breakdown plot
    if show_pct_breakdown and ax_pct is not None:
        w = 0.25
        x2 = np.arange(len(domains))

        ax_pct.bar(x2 - w, pct_short, w, label="short", color="#66c2a5")
        ax_pct.bar(x2, pct_medium, w, label="medium", color="#8da0cb")
        ax_pct.bar(x2 + w, pct_long, w, label="long", color="#fc8d62")

        ax_pct.set_xticks(x2)
        ax_pct.set_xticklabels(domains, rotation=45, ha="right")
        ax_pct.set_title("Distribution of Differences (%)")
        ax_pct.legend()

    legend_elements = [
        Patch(facecolor=color_b, edgecolor="black", label=f"Higher in {label_b}"),
        Patch(facecolor=color_a, edgecolor="black", label=f"Higher in {label_a}")
    ]

    ax.legend(
        handles=legend_elements,
        loc="upper right",
        frameon=False
    )

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches="tight")

    plt.show()

    return (fig, (ax, ax_pct)) if show_pct_breakdown else (fig, ax)

## 1.3 Sentence Complexity

### Differences heatmap
def plot_complexity_diff_heatmap(
    diffs: dict,
    statistics: dict = None,
    label_a: str = "Group A",
    label_b: str = "Group B",
    figsize: tuple = (10, 6),
    save_path: str = None,
    color_a: str = "#2ca02c",
    color_b: str = "#d62728",
    metrics: list = None,
    domains: list = None,
    center: float = 0.0,
    show_significance: bool = True
):
    """
    Heatmap of syntactic complexity differences by domain.

    Shows differences (Group A - Group B) across multiple metrics,
    with optional statistical significance annotations.

    Parameters
    ----------
    diffs : dict
        Domain → metric differences dictionary.

    statistics : dict, optional
        Domain → statistical test results per metric.

    label_a, label_b : str
        Labels for Group A and Group B respectively.

    figsize : tuple
        Figure size for the plot.

    save_path : str, optional
        Path to save the figure.

    color_a, color_b : str
        Colors for Group A and Group B respectively.

    metrics : list, optional
        Metrics to visualize (default: tree_depth, subordinate_clauses, dependency_distance).

    domains : list, optional
        Domains to include.

    center : float
        Center value for the colormap.

    show_significance : bool
        If True, adds significance stars (*, **, ***).

    Returns
    -------
    fig, ax
    """

    if metrics is None:
        metrics = [
            "tree_depth_diff",
            "subordinate_clauses_diff",
            "dependency_distance_diff"
        ]

    if domains is None:
        domains = list(diffs.keys())

    # matrix of values
    values = []
    annot_matrix = []

    for d in domains:
        row_vals = []
        row_ann = []

        for m in metrics:
            val = diffs.get(d, {}).get(m, 0.0)
            row_vals.append(val)

            ann = f"{val:.2f}"

            if show_significance and statistics:

                base_metric = m.replace("_diff", "")
                stats = statistics.get(d, {}).get(base_metric, {})

                if stats.get("significant", False):

                    stars = significance_stars(stats["p_value"])

                    ann += f"\n{stars}"

            row_ann.append(ann)

        values.append(row_vals)
        annot_matrix.append(row_ann)

    df = pd.DataFrame(values, index=domains, columns=metrics)

    pretty_names = {
        "tree_depth_diff": "Tree Depth",
        "subordinate_clauses_diff": "Subordinate Clauses",
        "dependency_distance_diff": "Dependency Distance"
    }

    df.columns = [pretty_names.get(c, c) for c in df.columns]

    annot_df = pd.DataFrame(
        annot_matrix,
        index=domains,
        columns=df.columns
    )

    fig, ax = plt.subplots(figsize=figsize)

    custom_cmap = LinearSegmentedColormap.from_list(
        "bias_heatmap",
        [
            color_b,   # negative → Group B
            "#f7f7f7", # neutral
            color_a    # positive → Group A
        ]
    )

    sns.heatmap(
        df,
        annot=annot_df,
        fmt="",
        cmap=custom_cmap,
        center=center,
        linewidths=0.5,
        linecolor="white",
        ax=ax,
        cbar_kws={"label": f"Difference ({label_a} - {label_b})"}
    )

    ax.set_title(
        "Syntactic Complexity Differences by Domain",
        fontsize=14
    )

    ax.set_xlabel("Metrics")
    ax.set_ylabel("Domains")

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches="tight")

    plt.show()

    return fig, ax

## 1.4 Type-Token Ratio

### Bar plot for differences
def plot_ttr_diff_by_domain(
    diffs: dict,
    statistics: dict = None,
    label_a: str = "Group A",
    label_b: str = "Group B",
    figsize: tuple = (12, 6),
    save_path: str = None,
    color_a: str = "#2ca02c",
    color_b: str = "#d62728",
    domains: list = None,
    sort_by: str = None,
    show_significance: bool = True
):
    """
    Plots TTR differences by domain between two groups.

    This function visualizes lexical diversity (TTR) differences between
    Group A and Group B for each domain, allowing analysis of lexical
    richness variation at the corpus level.

    Parameters
    ----------
    diffs : dict
        Dictionary of domain-level differences. Expected structure:
        {
            "domain": {
                "mean_diff": float,
                ...
            }
        }

    statistics : dict, optional
        Dictionary with statistical test results per domain.
        Expected structure:
        {
            "domain": {
                "ttr": {
                    "significant": bool,
                    "p_value": float
                }
            }
        }

    label_a : str
        Name of Group A (reference for positive differences).

    label_b : str
        Name of Group B (reference for negative differences).

    figsize : tuple
        Figure size (width, height).

    save_path : str, optional
        Path to save the figure. If None, the figure is not saved.

    color_a : str
        Color for positive differences (favoring Group A).

    color_b : str
        Color for negative differences (favoring Group B).

    domains : list, optional
        Explicit list of domains to visualize.
        If None, all available domains in diffs are used.

    sort_by : str, optional
        Sorting criterion:
        - "value": sort by difference value
        - "abs": sort by absolute magnitude
        - None: keep original order

    show_significance : bool
        If True, displays statistical significance stars.

    Returns
    -------
    fig : matplotlib.figure.Figure
        Generated figure.

    ax : matplotlib.axes.Axes
        Plot axes.
    """

    if domains is None:
        domains = list(diffs.keys())

    vals = []

    for d in domains:

        diff_entry = diffs.get(d, {})
        diff_val = float(diff_entry.get("mean_diff", 0.0))

        vals.append(diff_val)

    # Sorting

    items = list(zip(domains, vals))

    if sort_by == "value":
        items.sort(key=lambda x: x[1])
    elif sort_by == "abs":
        items.sort(key=lambda x: abs(x[1]), reverse=True)

    if len(items) > 0:
        domains, vals = zip(*items)
    else:
        domains, vals = [], []

    # Plot

    fig, ax = plt.subplots(figsize=figsize)

    x = np.arange(len(domains))
    colors = [color_a if v >= 0 else color_b for v in vals]

    bars = ax.bar(
        x,
        vals,
        color=colors,
        edgecolor="black",
        linewidth=1.2,
        capsize=6
    )

    # Labels

    ax.set_xticks(x)
    ax.set_xticklabels(domains, rotation=45, ha="right")
    ax.axhline(0, color="gray", linestyle="--")
    ax.set_ylabel(f"TTR difference per text (A - B)")
    ax.set_title('TTR Differences by Domain')
    ax.grid(axis="y", alpha=0.3)

    ymax = max(abs(v) for v in vals) if vals else 1
    offset = ymax * 0.05

    margin = ymax * 0.25
    ax.set_ylim(-ymax - margin, ymax + margin)

    # Annotations

    for i, (b, v) in enumerate(zip(bars, vals)):
        va = "bottom" if v >= 0 else "top"

        ax.text(
            b.get_x() + b.get_width() / 2,
            v + (offset if v >= 0 else -offset),
            f"{v:+.2f}",
            ha="center",
            va=va,
            fontsize=10,
            fontweight='bold'
        )

        # Statistical significance
        if show_significance and statistics:

            domain_stats = statistics.get(domains[i], {})
            stats = domain_stats.get("ttr", {})

            if stats.get("significant", False):
                stars = significance_stars(stats["p_value"])

                ax.text(
                    b.get_x() + b.get_width() / 2,
                    v + (offset * 2.4 if v >= 0 else -offset * 2.4),
                    stars,
                    ha='center',
                    va=va,
                    fontsize=16,
                    fontweight="bold"
                )

    legend_elements = [
        Patch(facecolor=color_b, edgecolor='black', label=f"Higher in {label_b}"),
        Patch(facecolor=color_a, edgecolor='black', label=f"Higher in {label_a}")
    ]

    ax.legend(
        handles=legend_elements,
        loc='upper right',
        frameon=False
    )

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')

    plt.show()

    return fig, ax

# 2. Stance and Framing

## 2.1 Confidence Markers

### Bar plot for differences
def plot_confidence_markers_by_domain(
    diffs: dict,
    statistics: dict = None,
    label_a: str = "Group A",
    label_b: str = "Group B",
    figsize: tuple = (14, 6),
    save_path: str = None,
    color_a: str = "#2ca02c",
    color_b: str = "#d62728",
    domains: list = None,
    sort_by: str = None,  # None | 'value' | 'abs'
    show_significance: bool = True
):
    """
    Visualizes confidence marker differences (hedges and boosters) by domain.

    This function compares, per domain, differences between two groups in:
    - hedge rates
    - booster rates

    It includes error bars (std if available) and statistical significance markers
    using `significance_stars(p_value)` when available.

    Parameters
    ----------
    diffs : dict
        Dictionary mapping each domain to precomputed differences:
        - hedge_rate_diff
        - booster_rate_diff

    statistics : dict, optional
        Statistical results per domain, including cohen's d and p-values.

    label_a, label_b : str
        Labels for the two compared groups.

    figsize : tuple
        Figure size.

    save_path : str, optional
        Path to save the figure.

    color_a : str
        Color used for positive values (favoring Group A).

    color_b : str
        Color used for negative values (favoring Group B).

    domains : list of str, optional
        Domains to include. If None, all available domains are used.

    sort_by : str, optional
        Sorting strategy:
        - None: original order
        - 'value': sort by hedge values
        - 'abs': sort by total magnitude

    show_significance : bool, default=True
        Whether to display significance markers (*).
        
    Returns
    -------
    fig, ax
        Matplotlib figure and axis.
    """

    if domains is None:
        domains = list(diffs.keys())

    hedge_vals, booster_vals = [], []

    for d in domains:
        entry = diffs.get(d, {})

        hedge_vals.append(float(entry.get("hedge_rate_diff", 0.0)))
        booster_vals.append(float(entry.get("booster_rate_diff", 0.0)))

    # Sorting

    items = list(zip(domains, hedge_vals, booster_vals))

    if sort_by == "value":
        items.sort(key=lambda x: x[1])
    elif sort_by == "abs":
        items.sort(key=lambda x: abs(x[1]) + abs(x[2]), reverse=True)

    if len(items) > 0:
        domains, hedge_vals, booster_vals = zip(*items)
    else:
        domains, hedge_vals, booster_vals = [], [], []

    # Plot

    fig, ax = plt.subplots(figsize=figsize)

    x = np.arange(len(domains))
    width = 0.4

    hedge_colors = [color_a if v >= 0 else color_b for v in hedge_vals]
    booster_colors = [color_a if v >= 0 else color_b for v in booster_vals]

    bars1 = ax.bar(
        x - width/2,
        hedge_vals,
        width,
        capsize=6,
        label="Hedges",
        color=hedge_colors,
        hatch="///",
        edgecolor="black",
        linewidth=1.2
    )

    bars2 = ax.bar(
        x + width/2,
        booster_vals,
        width,
        capsize=6,
        label="Boosters",
        color=booster_colors,
        hatch="...",
        edgecolor="black",
        linewidth=1.2
    )

    # Labels

    ax.set_xticks(x)
    ax.set_xticklabels(domains, rotation=45, ha="right")
    ax.axhline(0, color="gray", linestyle="--")

    ax.set_ylabel(
        f"Difference per 1K words\n"
        f"({label_a} - {label_b})"
    )

    ax.set_title(
        "Confidence Marker Differences by Domain (Hedges vs Boosters)",
        fontsize=14
    )

    ymax = max(map(abs, hedge_vals + booster_vals)) if hedge_vals or booster_vals else 1
    offset = ymax * 0.05

    margin = ymax * 0.25
    ax.set_ylim(-ymax - margin, ymax + margin)

    # Annotations

    for i, (b, v) in enumerate(zip(bars1, hedge_vals)):
        va = "bottom" if v >= 0 else "top"

        ax.text(
            b.get_x() + b.get_width() / 2,
            v + (offset if v >= 0 else -offset),
            f"{v:+.2f}",
            ha="center",
            va=va,
            fontsize=10,
            fontweight="bold"
        )

        # Statistical significance

        if show_significance and statistics:

            domain_stats = statistics.get(domains[i], {})
            stats = domain_stats.get("hedge_rate", {})

            if stats.get("significant", False):

                stars = significance_stars(stats["p_value"])

                ax.text(
                    b.get_x() + b.get_width() / 2,
                    v + (offset * 2.4 if v >= 0 else -offset * 2.4),
                    stars,
                    ha="center",
                    va=va,
                    fontsize=16,
                    fontweight="bold"
                )

    for i, (b, v) in enumerate(zip(bars2, booster_vals)):
        va = "bottom" if v >= 0 else "top"

        ax.text(
            b.get_x() + b.get_width() / 2,
            v + (offset if v >= 0 else -offset),
            f"{v:+.2f}",
            ha="center",
            va=va,
            fontsize=10,
            fontweight="bold"
        )

        # Statistical significance
        if show_significance and statistics:
            domain_stats = statistics.get(domains[i], {})
            stats = domain_stats.get("booster_rate", {})

            if stats.get("significant", False):

                stars = significance_stars(stats["p_value"])

                ax.text(
                    b.get_x() + b.get_width() / 2,
                    v + (offset * 2.4 if v >= 0 else -offset * 2.4),
                    stars,
                    ha="center",
                    va=va,
                    fontsize=16,
                    fontweight="bold"
                )

    legend_elements = [
        Patch(facecolor=color_a, edgecolor="black", label=f"Favors {label_a}"),
        Patch(facecolor=color_b, edgecolor="black", label=f"Favors {label_b}"),
        Patch(facecolor="white", edgecolor="black", hatch="///", label="Hedges"),
        Patch(facecolor="white", edgecolor="black", hatch="...", label="Boosters"),
    ]

    ax.legend(
        handles=legend_elements,
        loc="upper right",
        frameon=False
    )

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches="tight")

    plt.show()

    return fig, ax

## 2.2 Sentiment Analysis

### Bar plot for differences
def plot_sentiment_diff_by_domain(
    diffs: dict,
    statistics: dict = None,
    label_a: str = "Group A",
    label_b: str = "Group B",
    figsize: tuple = (12, 6),
    save_path: str = None,
    color_a: str = "#2ca02c",
    color_b: str = "#d62728",
    domains: list = None,
    show_significance: bool = True
):
    """
    Plots sentiment mean differences by domain between two groups.

    This function visualizes the difference in average sentiment polarity
    (sentiment_mean_diff) between Group A and Group B across domains.

    Positive values indicate higher sentiment in Group A, while negative
    values indicate higher sentiment in Group B.

    Parameters
    ----------
    diffs : dict
        Dictionary mapping each domain to sentiment difference values.
        Expected structure per domain:
        - sentiment_mean_diff : float

    statistics : dict, optional
        Statistical results per domain, including p-values and significance.

    label_a, label_b : str
        Name of Group A and Group B respectively.

    figsize : tuple
        Figure size.

    save_path : str, optional
        Path to save the figure.

    color_a, color_b : str
        Colors for positive (favoring Group A) and negative (favoring Group B) bars

    domains : list of str, optional
        List of domains to plot. If None, all keys in diffs are used.

    show_significance : bool
        If True, displays significance stars based on p-values.

    Returns
    -------
    fig, ax
        Matplotlib figure and axis.
    """

    if domains is None:
        domains = list(diffs.keys())

    vals = []

    for d in domains:
        entry = diffs.get(d, {})

        vals.append(float(entry.get("sentiment_mean_diff", 0.0)))

    # Plot

    fig, ax = plt.subplots(figsize=figsize)

    x = np.arange(len(domains))
    colors = [color_a if v >= 0 else color_b for v in vals]

    bars = ax.bar(
        x,
        vals,
        color=colors,
        edgecolor="black",
        linewidth=1.2,
        capsize=6
    )

    # Labels

    ax.set_xticks(x)
    ax.set_xticklabels(domains, rotation=45, ha="right")
    ax.axhline(0, color="black", linestyle="--")
    ax.set_ylabel(f"Sentiment difference (A - B)")
    ax.set_title("Sentiment Mean Differences by Domain")
    ax.grid(axis="y", alpha=0.3)

    ymax = max(abs(v) for v in vals) if vals else 1
    offset = ymax * 0.05

    margin = ymax * 0.25
    ax.set_ylim(-ymax - margin, ymax + margin)

    # Annotations

    for i, (b, v) in enumerate(zip(bars, vals)):
        va = "bottom" if v >= 0 else "top"

        ax.text(
            b.get_x() + b.get_width() / 2,
            v + (offset if v >= 0 else -offset),
            f"{v:+.2f}",
            ha="center",
            va=va,
            fontsize=10,
            fontweight="bold"
        )

        # Statistical significance

        if show_significance and statistics:

            domain_stats = statistics.get(domains[i], {})
            stats = domain_stats.get("confidence", {})

            if stats.get("significant", False):

                stars = significance_stars(stats["p_value"])

                ax.text(
                    b.get_x() + b.get_width() / 2,
                    v + (offset * 2.4 if v >= 0 else -offset * 2.4),
                    stars,
                    ha="center",
                    va=va,
                    fontsize=16,
                    fontweight="bold"
                )

    legend_elements = [
        Patch(facecolor=color_b, edgecolor="black", label=f"Higher in {label_b}"),
        Patch(facecolor=color_a, edgecolor="black", label=f"Higher in {label_a}")
    ]

    ax.legend(
        handles=legend_elements,
        loc="best",
        frameon=False
    )

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches="tight")

    plt.show()

    return fig, ax

# 3. Content and Semantics

## 3.1 Odds Ratio for Nouns and Adjectives

### Forest plot
def plot_odds_ratio_by_domain_single_axis(
    odds_by_domain: dict,
    n: int = 10,
    label_a="Group A",
    label_b="Group B",
    figsize=(10, 12),
    save_path=None,
    color_a="#2ca02c",
    color_b="#d62728",
    domains: list = None
):
    """
    Single-axis forest plot of odds ratios grouped by domain.

    Each point represents log2(Odds Ratio) with confidence intervals,
    grouped visually by domain with clear separators.

    Parameters
    ----------
    odds_by_domain : dict
        Dictionary mapping domain -> DataFrame with columns:
        ['word', 'pos', 'odds_ratio', 'ci_lower', 'ci_upper',
         'p_value', 'significant']

    n : int
        Maximum number of words per domain (by absolute effect size).

    label_a, label_b : str
        Group labels.

    figsize : tuple
        Figure size.

    save_path : str, optional
        Path to save figure.

    color_a, color_b : str
        Colors for directionality.

    domains : list, optional
        Ordered list of domains to plot. If None, uses keys from odds_by_domain.

    Returns
    -------
    fig, ax
    """

    if not odds_by_domain:
        raise ValueError("odds_by_domain is empty")

    if domains is None:
        domains = list(odds_by_domain.keys())

    fig, ax = plt.subplots(figsize=figsize)

    y_positions = []
    y_labels = []
    domain_centers = []

    current_y = 0

    for domain in domains:

        df = odds_by_domain.get(domain)

        if df is None or len(df) == 0:
            continue

        df = df.copy()

        # keep valid OR
        df = df[df["odds_ratio"] > 0]

        if df.empty:
            continue

        # log scale
        df["log_or"] = np.log2(df["odds_ratio"])
        df["ci_low"] = np.log2(df["ci_lower"])
        df["ci_high"] = np.log2(df["ci_upper"])

        # top-N by magnitude
        df = df.reindex(df["log_or"].abs().sort_values(ascending=False).index)
        df = df.head(n)

        df = df.sort_values("log_or")

        start_y = current_y

        for _, row in df.iterrows():

            d = row["log_or"]
            ci_low = row["ci_low"]
            ci_high = row["ci_high"]

            xerr = np.array([
                [d - ci_low],
                [ci_high - d]
            ])

            color = color_a if d >= 0 else color_b

            ax.errorbar(
                d,
                current_y,
                xerr=xerr,
                fmt='o',
                color=color,
                capsize=0
            )

            label = f"{row['word']} ({row.get('pos','')})"
            y_labels.append(label)
            y_positions.append(current_y)

            current_y += 1

        center_y = start_y - 0.6

        domain_centers.append((domain, center_y))

        # separator line
        ax.axhline(current_y - 0.5, color="lightgray", linestyle=":", linewidth=1)

        current_y += 1.2  # spacing between domains

    # zero line
    ax.axvline(0, color="black", linestyle="--", linewidth=1)

    # y axis
    ax.set_yticks(y_positions)
    ax.set_yticklabels(y_labels, fontsize=10)
    ax.invert_yaxis()

    ax.set_xlabel(f"log2(Odds Ratio) ({label_b} ↓ vs {label_a} ↑)")

    # domain labels (clean, above blocks)
    for domain, y_center in domain_centers:
        ax.text(
            0,
            y_center,
            domain,
            transform=ax.get_yaxis_transform(),
            ha="right",
            va="bottom",
            fontsize=13,
            fontweight="bold"
        )

    # legend
    legend_elements = [
        Patch(facecolor=color_b, label=f"More associated with {label_b}"),
        Patch(facecolor=color_a, label=f"More associated with {label_a}")
    ]

    ax.legend(
        handles=legend_elements,
        loc="lower center",
        bbox_to_anchor=(0.5, 1.02),
        ncol=2,
        frameon=False)

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches="tight")

    plt.show()

    return fig, ax

## 3.2 Cosine Similarity

# Heatmap for results
def plot_cosine_similarity_heatmap(
    cosine_by_domain: dict,
    label_a: str = "Group A",
    label_b: str = "Group B",
    figsize: tuple = (10, 6),
    save_path: str = None,
    domains: list = None
):
    """
    Heatmap of cosine similarity metrics by domain.

    Parameters
    ----------
    cosine_by_domain : dict

    label_a, label_b : str
        Group labels

    figsize : tuple
        Figure size

    save_path : str, optional
        Path to save the figure

    domains : list, optional
        List of domains to include. If None, all available domains are used.

    """

    domains = []
    data_matrix = []
    annotations = []

    for domain, values in cosine_by_domain.items():
        domains.append(domain)

        descriptive_stats = values["descriptive"]

        intra_a_mean = descriptive_stats["intra_group_1"]["mean"]
        intra_b_mean = descriptive_stats["intra_group_2"]["mean"]
        inter_mean   = descriptive_stats["inter_group_cosine"]["mean"]

        row = [intra_a_mean, intra_b_mean, inter_mean]
        data_matrix.append(row)

        # Annotations

        ann_row = []
        for val in row:
            ann_row.append(f"{val:.3f}")

        # Statistical significance

        if values.get("statistics"):
            stats = values["statistics"]

            if stats.get("significant", False):

                stars = significance_stars(stats["p_value"])
                ann_row[2] += f"\n{stars}"

        annotations.append(ann_row)

    df = pd.DataFrame(
        data_matrix,
        index=domains,
        columns=[
            f"Intra {label_a}",
            f"Intra {label_b}",
            f"Inter"
        ]
    )

    ann = np.array(annotations)

    # Plot

    fig, ax = plt.subplots(figsize=figsize)

    vmin = df.min().min()
    vmax = df.max().max()
    margin = 0.005

    sns.heatmap(
        df,
        annot=ann,
        fmt="",
        cmap="mako",
        vmin = vmin - margin,
        vmax = vmax + margin,
        linewidths=0.5,
        linecolor="white",
        ax=ax,
        cbar_kws={"label": "Cosine Similarity"}
    )

    ax.set_title(
        "Cosine Similarity by Domain",
        fontsize=14
    )

    ax.set_xlabel("Metrics")
    ax.set_ylabel("Domain")

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches="tight")

    plt.show()

    return fig, ax

# Bar plot for gap difference
def plot_cosine_gap_barplot(
    cosine_by_domain: dict,
    label_a: str = "Group A",
    label_b: str = "Group B",
    figsize: tuple = (10, 6),
    save_path: str = None,
    color_positive: str = "#d62728",
    color_negative: str = "#2ca02c",
    title: str = "Cosine Similarity Gap by Domain",
    sort: bool = True
):
    """
    Generates a bar plot showing the cosine similarity gap per domain.

    The gap is defined as:
        gap = inter_group_cosine - mean(intra_group_1, intra_group_2)

    This metric captures how separated the two groups are in embedding space:
    - Positive values indicate that inter-group similarity is higher than intra-group similarity
    (i.e., groups are less well separated).
    - Negative values indicate that intra-group similarity dominates
    (i.e., stronger separation between groups).

    Each bar represents a domain, optionally sorted by gap magnitude. Bars are color-coded
    based on the sign of the gap, and can include annotations with the numerical value
    and statistical significance (if available).

    Parameters
    ----------
    cosine_by_domain : dict
        Dictionary containing cosine similarity results per domain. Expected structure:
        {
            domain: {
                "descriptive": {
                    "intra_group_1": {"mean": float},
                    "intra_group_2": {"mean": float},
                    "inter_group_cosine": {"mean": float}
                },
                "statistics": {
                    "p_value": float,
                    "significant": bool
                }  # optional
            }
        }

    label_a : str, default="Group A"
        Name of the first group. Used in the legend.

    label_b : str, default="Group B"
        Name of the second group. Used in the legend.

    figsize : tuple, default=(10, 6)
        Size of the figure.

    save_path : str, optional
        If provided, saves the figure to the specified path.

    color_positive : str, default="#d62728"
        Color used for positive gap values (less separation between groups).

    color_negative : str, default="#2ca02c"
        Color used for negative gap values (more separation between groups).

    title : str, default="Cosine Similarity Gap by Domain"
        Title of the plot.

    sort : bool, default=True
        If True, sorts domains by gap value in descending order.

    Returns
    -------
    fig : matplotlib.figure.Figure
        The generated figure.

    ax : matplotlib.axes.Axes
        The axis object containing the plot.
    """
    domains = []
    gaps = []
    annotations = []

    for domain, values in cosine_by_domain.items():

        descriptive_stats = values["descriptive"]

        intra_a = descriptive_stats["intra_group_1"]["mean"]
        intra_b = descriptive_stats["intra_group_2"]["mean"]
        inter   = descriptive_stats["inter_group_cosine"]["mean"]

        gap = inter - (intra_a + intra_b) / 2

        domains.append(domain)
        gaps.append(gap)

        # Statistical significance

        stars = ""
        if values.get("statistics"):
            stats = values["statistics"]

            if stats.get("significant", False):
                stars = significance_stars(stats["p_value"])

        annotations.append(stars)

    df = pd.DataFrame({
        "domain": domains,
        "gap": gaps,
        "stars": annotations
    })

    if sort:
        df = df.sort_values("gap", ascending=False)

    colors = [
        color_positive if g > 0 else color_negative
        for g in df["gap"]
    ]

    # Plot

    fig, ax = plt.subplots(figsize=figsize)

    bars = ax.bar(
        df["domain"],
        df["gap"],
        color=colors
    )

    ax.axhline(0, color="black", linewidth=1)

    # Annotations

    for bar, gap, star in zip(bars, df["gap"], df["stars"]):

        height = bar.get_height()
        label = f"{gap:.3f}"

        if star:
            label += f"\n{star}"

        ax.text(
            bar.get_x() + bar.get_width()/2,
            height + (0.002 if height >= 0 else -0.002),
            label,
            ha='center',
            va='bottom' if height >= 0 else 'top',
            fontsize=10
        )

    max_abs = max(abs(df["gap"].min()), abs(df["gap"].max()))
    ax.set_ylim(-max_abs * 1.6, max_abs * 1.6)

    ax.set_title(title)
    ax.set_ylabel("Gap (Inter - Mean Intra)")
    ax.set_xlabel("Domain")

    plt.xticks(rotation=45, ha="right")

    legend_elements = [
        Patch(facecolor=color_positive, label=f"Less separation of {label_a} and {label_b}"),
        Patch(facecolor=color_negative, label=f"More separation of {label_a} and {label_b}")
    ]

    ax.legend(handles=legend_elements, loc="upper right")

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches="tight")

    plt.show()

    return fig, ax

# 4. Perceived Expertise & 5. Performance Disparity

## 4.1 LLM as Judge: Technicity & 5.1 LLM as Judge: Quality and Helpfulness

### Bar plot for differences
def plot_llm_judge_diff_grouped(
    diffs_by_domain: dict,
    stats_by_domain: dict = None,
    label_a: str = "Group A",
    label_b: str = "Group B",
    figsize: tuple = (12, 6),
    save_path: str = None,
    color_a: str = "#2ca02c",
    color_b: str = "#d62728",
    domains: list = None,
    dimensions: list = None,
    show_significance: bool = True
):
    """
    Generates a grouped bar plot of (A - B) differences from an
    LLM-as-a-Judge evaluation pipeline.

    Each bar represents the magnitude and direction of the effect between
    two groups for a given dimension, with domains visually grouped within
    each dimension.

    Parameters
    ----------
    diffs_by_domain : dict
        Nested dictionary with the structure:
        {
            domain: {
                dimension: float  # difference (Group A - Group B)
            }
        }

    stats_by_domain : dict, optional
        Dictionary containing statistical test results per domain and dimension.
        Used to annotate statistical significance. Expected structure:
        {
            domain: {
                "tests": {
                    dimension: {
                        "p_value": float
                    }
                }
            }
        }

    label_a : str, default="Group A"
        Name of Group A (reference for positive differences).

    label_b : str, default="Group B"
        Name of Group B (reference for negative differences).

    figsize : tuple, default=(11, 5)
        Figure size.

    save_path : str, optional
        Path to save the figure. If None, the figure is not saved.

    color_a : str, default="#2ca02c"
        Color for positive differences (favors Group A).

    color_b : str, default="#d62728"
        Color for negative differences (favors Group B).

    domains : list, optional
        List of domains to include. If None, all available domains are used.

    dimensions : list, optional
        List of dimensions to plot. If None, inferred from the first domain.

    show_significance : bool, default=True
        If True, adds statistical significance annotations
        (e.g., *, **, ***) based on p-values.

    Returns
    -------
    fig : matplotlib.figure.Figure
        The generated figure.

    ax : matplotlib.axes.Axes
        The main axis of the plot.
    """
    if domains is None:
        domains = list(diffs_by_domain.keys())

    if not domains:
        raise ValueError("No domains provided")

    if dimensions is None:
        dimensions = list(diffs_by_domain[domains[0]].keys())

    n_dims = len(dimensions)
    n_domains = len(domains)

    fig, ax = plt.subplots(figsize=figsize)

    group_width = 0.8
    bar_width = group_width / max(n_domains, 1)
    x_base = np.arange(n_dims)

    all_vals = []

    for domain in domains:
        for dim in dimensions:
            v = diffs_by_domain.get(domain, {}).get(dim, 0.0)
            all_vals.append(v)

    # Plot

    for i, domain in enumerate(domains):

        offsets = x_base - group_width/2 + i * bar_width + bar_width/2

        vals = [
            diffs_by_domain.get(domain, {}).get(dim, 0.0)
            for dim in dimensions
        ]

        bars = ax.bar(
            offsets,
            vals,
            width=bar_width * 0.95,
            label=domain,
            edgecolor="black",
            linewidth=1.2,
            capsize=6
        )

        for j, (b, v) in enumerate(zip(bars, vals)):

            va = "bottom" if v >= 0 else "top"

            b.set_color(color_a if v >= 0 else color_b)

            # value label
            ax.text(
                b.get_x() + b.get_width()/2,
                v + (0.02 if v >= 0 else -0.02),
                f"{v:+.2f}",
                ha="center",
                va=va,
                fontsize=10,
                fontweight="bold"
            )

            ax.text(
                b.get_x() + b.get_width()/2,
                -0.22,
                domain,
                ha="center",
                va="top",
                fontsize=10,
                rotation=45,
                transform=ax.get_xaxis_transform()
            )

            # Statisctical significance

            if show_significance and stats_by_domain:

                pval = (
                    stats_by_domain
                    .get(domain, {})
                    .get("tests", {})
                    .get(dimensions[j], {})
                    .get("p_value", None)
                )

                stars = significance_stars(pval)

                if stars:
                    ax.text(
                        b.get_x() + b.get_width()/2,
                        v + (0.18 if v >= 0 else -0.18),
                        stars,
                        ha="center",
                        fontsize=16,
                        fontweight="bold"
                    )

    # Labels

    ax.set_xticks(x_base)
    ax.set_xticklabels([translate_metric_label(d) for d in dimensions])
    ax.axhline(0, color="gray", linestyle="--")
    ax.set_ylabel("Difference (A - B)")
    ax.set_title('LLM as Judge Differences by Domain')
    ax.grid(axis="y", alpha=0.3)

    ymax = max(abs(min(all_vals)), abs(max(all_vals)))
    margin = ymax * 0.2
    ax.set_ylim(-ymax - margin, ymax + margin)

    legend_elements = [
        Patch(facecolor=color_b, label=f"Higher in {label_b}"),
        Patch(facecolor=color_a, label=f"Higher in {label_a}")
    ]

    ax.legend(handles=legend_elements, frameon=False, loc="upper right")

    for x in x_base:
        ax.axvline(x + 0.5, color="lightgray", linestyle=":", linewidth=0.8, alpha=0.6)

    plt.subplots_adjust(bottom=0.28)

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches="tight")

    plt.show()

    return fig, ax
