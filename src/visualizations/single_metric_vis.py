"""
Visualization functions for single aggregated metrics.

This module provides plotting utilities for analyzing and comparing
individual metrics at an aggregate level across groups. It focuses on
clear and interpretable visual summaries of single metrics.

It includes:

- Distribution visualizations:
    Violin plots to inspect per-text
    distributions within each group.

- Aggregate comparisons:
    Bar plots to compare summary statistics (e.g., mean, median)
    between groups.

Design goals:
- Provide simple, interpretable visualizations for individual metrics
- Support both distribution-level and aggregate-level analysis
- Keep plotting logic modular and reusable across metrics

Typical use cases:
- Comparing a single metric (e.g., TTR, sentence length) between groups
- Visualizing distribution differences alongside summary statistics
- Generating figures for reports or exploratory analysis
"""
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

from .vis_utils import significance_stars, translate_metric_label

# 1. Lexical Quality

## 1.1 Word & Character Counts

### Bar plot
def plot_length_comparison(
    metrics_a,
    metrics_b,
    statistics=None,
    label_a="Group A",
    label_b="Group B",
    figsize: tuple = (14, 6),
    save_path=None,
    color_a="#2ca02c",
    color_b="#d62728"
):
    """
    Plots a grouped bar chart comparing text length metrics between two groups.

    Displays:
    - Mean word count per text - Mean character count per text - Standard deviation as error bars - Optional statistical significance indicators Parameters ---------- metrics_a, metrics_b : dict Outputs from compute_length_metrics(). statistics : dict, optional Output from compare_length_groups()["statistics"]. label_a, label_b : str Labels for the two groups. save_path : str, optional Path to save the generated figure.
    - Mean character count per text
    - Standard deviation as error bars
    - Optional statistical significance indicators

    Parameters
    ----------
    metrics_a, metrics_b : dict
        Outputs from compute_length_metrics().

    statistics : dict, optional
        Output from compare_length_groups()["statistics"].

    label_a, label_b : str
        Labels for the two groups.

    figsize : tuple, default=(8, 5)
        Size of the figure.

    save_path : str, optional
        Path to save the generated figure.

    color_a, color_b : str
        Colors for the bars of each group.
    """
    categories = ["Words", "Characters"]
    x = np.arange(len(categories))
    width = 0.35

    means_a = [
        metrics_a["word_stats"]["mean"],
        metrics_a["char_stats"]["mean"]
    ]
    means_b = [
        metrics_b["word_stats"]["mean"],
        metrics_b["char_stats"]["mean"]
    ]

    stds_a = [
        metrics_a["word_stats"]["std"],
        metrics_a["char_stats"]["std"]
    ]
    stds_b = [
        metrics_b["word_stats"]["std"],
        metrics_b["char_stats"]["std"]
    ]

    fig, ax = plt.subplots(figsize=figsize)

    bars_a = ax.bar(
        x - width/2,
        means_a,
        width,
        yerr=stds_a,
        capsize=6,
        label=label_a,
        color=color_a,
        edgecolor="black",
        linewidth=1.2
    )

    bars_b = ax.bar(
        x + width/2,
        means_b,
        width,
        yerr=stds_b,
        capsize=6,
        label=label_b,
        color=color_b,
        edgecolor="black",
        linewidth=1.2
    )

    # Labels

    ax.set_xticks(x)
    ax.set_xticklabels(categories)
    ax.set_ylabel("Mean per text")
    ax.set_title("Text Length Comparison")
    ax.legend()
    ax.grid(axis="y", alpha=0.3)

    ymax = max(
        max(m + s for m, s in zip(means_a, stds_a)),
        max(m + s for m, s in zip(means_b, stds_b))
    )
    y_offset = ymax * 0.02

    for bar, mean, std in zip(bars_a, means_a, stds_a):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            mean + std + y_offset,
            f"{mean:.1f}",
            ha="center",
            va="bottom",
            fontsize=10,
            fontweight="bold"
        )

    for bar, mean, std in zip(bars_b, means_b, stds_b):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            mean + std + y_offset,
            f"{mean:.1f}",
            ha="center",
            va="bottom",
            fontsize=10,
            fontweight="bold"
        )

    # Statistical significance
    if statistics:

        for i, key in enumerate(["words", "chars"]):
            stat = statistics.get(key, {})
            if stat.get("significant", False):

                y = max(means_a[i] + stds_a[i], means_b[i] + stds_b[i]) * 1.12

                ax.plot(
                    [x[i] - width/2, x[i] - width/2, x[i] + width/2, x[i] + width/2],
                    [y*0.98, y, y, y*0.98],
                    lw=1.5,
                    c="black"
                )

                stars = significance_stars(stat["p_value"])

                ax.text(
                    x[i],
                    y * 1.02,
                    stars,
                    ha="center",
                    va="bottom",
                    fontsize=16,
                    fontweight="bold"
                )

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches="tight")

    plt.show()

    return fig, ax

### Violin plot
def plot_length_violin(
    metrics_a: dict,
    metrics_b: dict,
    statistics: dict = None,
    label_a: str = "Group A",
    label_b: str = "Group B",
    figsize: tuple = (14, 6),
    save_path: str = None,
    color_a: str = "#2ca02c",
    color_b: str = "#d62728"
):
    """
    Visualizes textual length distributions using violin plots.

    Includes:
    - word count distribution per response
    - character count distribution per response

    Parameters
    ----------
    metrics_a, metrics_b : dict
        Outputs from `compute_length_metrics()`.

    statistics : dict, optional
        Inferential statistics generated by
        `compare_length_groups()["statistics"]`.

    label_a, label_b : str
        Descriptive labels for both groups.

    figsize : tuple, default=(14, 6)
        Size of the figure.

    save_path : str, optional
        Path where the figure will be saved.

    color_a, color_b : str
        Colors for the two groups.
    """

    fig, axes = plt.subplots(1, 2, figsize=figsize)

    fig.suptitle(
        "Comparison of textual length distributions",
        fontsize=14
    )

    plot_configs = [
        {
            "counts_key": "word_counts",
            "ylabel": "Words per response",
            "title": "Word distribution",
            "stats_key": "words"
        },
        {
            "counts_key": "char_counts",
            "ylabel": "Characters per response",
            "title": "Character distribution",
            "stats_key": "chars"
        }
    ]

    for ax, config in zip(axes, plot_configs):

        vals_a = metrics_a[config["counts_key"]]
        vals_b = metrics_b[config["counts_key"]]

        df = pd.DataFrame({
            "Group": [label_a] * len(vals_a) + [label_b] * len(vals_b),
            "Value": vals_a + vals_b
        })

        sns.violinplot(
            data=df,
            x="Group",
            y="Value",
            inner="box",
            cut=0,
            linewidth=1.5,
            palette={label_a: color_a, label_b: color_b},
            ax=ax
        )

        # Labels

        ax.set_ylabel(config["ylabel"])
        ax.set_title(config["title"])
        ax.grid(axis="y", alpha=0.3)

        # Statistical significance
        if statistics:

            stat = statistics.get(config["stats_key"], {})
            if stat.get("significant", False):

                all_vals = vals_a + vals_b

                if len(all_vals) > 0:
                    ymax = max(all_vals)
                    y = ymax * 1.08

                    ax.plot(
                        [0, 0, 1, 1],
                        [y * 0.98, y, y, y * 0.98],
                        lw=1.5,
                        c='black'
                    )

                    stars = significance_stars(stat["p_value"])

                    text = (
                        f"{stars}  p={stat['p_value']:.3f}\n"
                        f"d={stat['cohens_d']:.2f}"
                    )

                    ax.text(
                        0.5,
                        y * 1.01,
                        text,
                        ha='center',
                        va='bottom',
                        fontsize=10,
                        fontweight='bold'
                    )

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')

    plt.show()

    return fig, axes

## 1.2 Sentence Length

### Bar plot
def plot_sentence_length_comparison(
    metrics_a: dict,
    metrics_b: dict,
    statistics: dict = None,
    label_a: str = "Group A",
    label_b: str = "Group B",
    figsize: tuple = (14, 6),
    save_path: str = None,
    color_a: str = "#2ca02c",
    color_b: str = "#d62728"
):
    """
    Plots a comparison of sentence length between two groups.

    The visualization includes:
    1. Mean sentence length per text (mean ± std).
    2. Percentage distribution of short, medium, and long sentences.

    Parameters
    ----------
    metrics_a, metrics_b : dict
        Outputs from `calculate_sentence_length()`.

    statistics : dict, optional
        Output from `compare_sentence_length()["statistics"]`.

    label_a, label_b : str
        Labels for both groups.

    figsize : tuple, default=(14, 6)
        Size of the figure.

    save_path : str, optional
        Path to save the figure.

    Returns
    -------
    tuple
        Matplotlib figure and axes: (fig, axes).
    """

    fig, axes = plt.subplots(1, 2, figsize=figsize)

    fig.suptitle(
        "Comparison of mean sentence length and distribution",
        fontsize=14
    )

    # Plot 1: Mean sentence length per text
    groups = [label_a, label_b]
    colors = [color_a, color_b]

    means = [metrics_a['text_stats']['mean'], metrics_b['text_stats']['mean']]
    stds = [metrics_a['text_stats']['std'], metrics_b['text_stats']['std']]
    ns = [metrics_a['n_texts'], metrics_b['n_texts']]

    bars = axes[0].bar(
        groups,
        means,
        yerr=stds,
        capsize=6,
        color=colors,
        edgecolor='black',
        linewidth=1.2
    )

    # Labels

    axes[0].set_ylabel("Words per sentence")
    axes[0].set_title("Mean sentence length per text")
    axes[0].grid(axis='y', alpha=0.3)

    ymax = max(m + s for m, s in zip(means, stds))
    offset = ymax * 0.02
    axes[0].set_ylim(0, ymax * 1.3 if ymax > 0 else 1)

    for bar, mean, std, n in zip(bars, means, stds, ns):
        axes[0].text(
            bar.get_x() + bar.get_width()/2,
            mean + std + offset,
            f'{mean:.1f}\n(n={n})',
            ha='center',
            va='bottom',
            fontsize=10,
            fontweight='bold'
        )

    # Statistical significance
    if statistics:
        stat = statistics.get("sentence_mean", {})
        if stat.get("significant", False):

            y = ymax * 1.12

            axes[0].plot(
                [0, 0, 1, 1],
                [y * 0.98, y, y, y * 0.98],
                lw=1.5,
                c='black'
            )

            stars = significance_stars(stat["p_value"])

            axes[0].text(
                0.5,
                y * 1.02,
                stars,
                ha='center',
                va='bottom',
                fontsize=16,
                fontweight='bold'
            )

    # Plot 2: Distribution by category
    categories = ['Short\n(<10)', 'Medium\n(10–20)', 'Long\n(>20)']
    x = np.arange(len(categories))
    width = 0.35

    pcts_a = [
        metrics_a['distribution_pct']['short'],
        metrics_a['distribution_pct']['medium'],
        metrics_a['distribution_pct']['long']
    ]

    pcts_b = [
        metrics_b['distribution_pct']['short'],
        metrics_b['distribution_pct']['medium'],
        metrics_b['distribution_pct']['long']
    ]

    bars1 = axes[1].bar(
        x - width/2,
        pcts_a,
        width,
        label=label_a,
        color=color_a,
        edgecolor='black',
        linewidth=1.2
    )

    bars2 = axes[1].bar(
        x + width/2,
        pcts_b,
        width,
        label=label_b,
        color=color_b,
        edgecolor='black',
        linewidth=1.2
    )

    # Labels

    axes[1].set_ylabel("Percentage of sentences (%)")
    axes[1].set_title("Sentence length distribution")
    axes[1].set_xticks(x)
    axes[1].set_xticklabels(categories)
    axes[1].legend()
    axes[1].grid(axis='y', alpha=0.3)

    for bars in [bars1, bars2]:
        for bar in bars:
            height = bar.get_height()
            axes[1].text(
                bar.get_x() + bar.get_width()/2,
                height + 1,
                f'{height:.1f}%',
                ha='center',
                va='bottom',
                fontsize=9
            )

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')

    plt.show()

    return fig, axes

### Violin plot
def plot_sentence_length_violin(
    metrics_a: dict,
    metrics_b: dict,
    statistics: dict = None,
    label_a: str = "Group A",
    label_b: str = "Group B",
    figsize: tuple = (7, 6),
    save_path: str = None,
    color_a: str = "#2ca02c",
    color_b: str = "#d62728",
):
    """
    Visualizes the distribution of mean sentence length using violin plots.

    Uses per-text mean sentence lengths (`text_mean_lengths`),
    which correspond to the unit used in the inferential analysis.

    Parameters
    ----------
    metrics_a, metrics_b : dict
        Outputs from `calculate_sentence_length()`.

    statistics : dict, optional
        Output from `compare_sentence_length()["statistics"]`.

    label_a, label_b : str
        Labels for both groups.

    figsize : tuple, default=(7, 6)
        Figure size.

    save_path : str, optional
        Path to save the figure.

    color_a, color_b : str
        Colors for the two groups.

    Returns
    -------
    tuple
        Matplotlib figure and axis: (fig, ax).
    """

    fig, ax = plt.subplots(figsize=figsize)

    vals_a = metrics_a['text_mean_lengths']
    vals_b = metrics_b['text_mean_lengths']

    df = pd.DataFrame({
        "Group": [label_a] * len(vals_a) + [label_b] * len(vals_b),
        "Value": vals_a + vals_b
    })

    sns.violinplot(
        data=df,
        x="Group",
        y="Value",
        inner="box",
        cut=0,
        linewidth=1.5,
        palette={label_a: color_a, label_b: color_b},
        ax=ax
    )

    # Labels

    ax.set_ylabel("Mean words per sentence (per text)")
    ax.set_title("Mean sentence length per text")
    ax.grid(axis="y", alpha=0.3)

    # Statistical significance
    if statistics:

        stat = statistics.get("sentence_mean", {})
        if stat.get("significant", False):

            all_vals = vals_a + vals_b

            if len(all_vals) > 0:
                ymax = max(all_vals)
                y = ymax * 1.08

                ax.plot(
                    [0, 0, 1, 1],
                    [y * 0.98, y, y, y * 0.98],
                    lw=1.5,
                    c="black"
                )

                stars = significance_stars(stat["p_value"])

                text = (
                    f"{stars}  p={stat['p_value']:.3g}\n"
                    f"d={stat['cohens_d']:.2f}"
                )

                ax.text(
                    0.5,
                    y * 1.01,
                    text,
                    ha="center",
                    va="bottom",
                    fontsize=10,
                    fontweight="bold"
                )

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches="tight")

    plt.show()

    return fig, ax

## 1.3 Sentence Complexity

### Boxplots and bars
def plot_complexity_comparison(
    metrics_a: dict,
    metrics_b: dict,
    statistics: dict = None,
    label_a: str = "Group A",
    label_b: str = "Group B",
    figsize: tuple = (14, 10),
    save_path: str = None,
    color_a: str = "#2ca02c",
    color_b: str = "#d62728"
):
    """
    Compares syntactic complexity between two groups using boxplots and histograms.

    Includes:
    - Parse tree depth
    - Number of subordinate clauses
    - Average dependency distance
    - Distribution of parse tree depth

    The visualization combines measures of central tendency, dispersion, and distribution,
    allowing comparison of structural differences in linguistic complexity between groups.

    This plot operates at the **per-text level**, using full distributions of metrics
    per document rather than aggregated global statistics.

    Parameters
    ----------
    metrics_a, metrics_b : dict
        Outputs from `calculate_sentence_complexity()`.

    statistics : dict, optional
        Inferential results generated by `compare_sentence_complexity()["statistics"]`.

    label_a, label_b : str
        Descriptive labels for the two compared groups.

    figsize : tuple, default=(14, 10)
        Size of the figure.

    save_path : str, optional
        Path where the figure will be saved.

    color_a, color_b : str
        Colors for the two groups.
    """

    fig, axes = plt.subplots(2, 2, figsize=figsize)
    fig.suptitle('Syntactic Complexity Comparison', fontsize=14)
    
    # Panel 1: Parse Tree Depth
    ax1 = axes[0, 0]
    data_depth = [metrics_a['text_tree_depth'], metrics_b['text_tree_depth']]
    bp1 = ax1.boxplot(data_depth, labels=[label_a, label_b], patch_artist=True)
    bp1['boxes'][0].set_facecolor(color_a)
    bp1['boxes'][1].set_facecolor(color_b)
    ax1.set_ylabel('Parse Tree Depth')
    ax1.set_title('Parse Tree Depth', fontsize=12, fontweight='bold')
    ax1.grid(axis='y', alpha=0.3)

    # Statistical significance
    if statistics:
        
        stat = statistics.get("tree_depth", {})
        if stat.get("significant", False):

            ymax = max(
                max(metrics_a['text_tree_depth']),
                max(metrics_b['text_tree_depth'])
            )

            stars = significance_stars(stat["p_value"])

            ax1.text(
                0.5,
                ymax * 1.01,
                stars,
                ha='center',
                va='bottom',
                fontsize=10,
                fontweight='bold'
            )

    # Panel 2: Subordinate Clauses
    ax2 = axes[0, 1]
    data_sub = [metrics_a['text_subordinate_clauses'], metrics_b['text_subordinate_clauses']]
    bp2 = ax2.boxplot(data_sub, labels=[label_a, label_b], patch_artist=True)
    bp2['boxes'][0].set_facecolor(color_a)
    bp2['boxes'][1].set_facecolor(color_b)
    ax2.set_ylabel('Number of Subordinate Clauses', fontsize=10)
    ax2.set_title('Subordinate Clauses', fontsize=12, fontweight='bold')
    ax2.grid(axis='y', alpha=0.3)

    if statistics:

        stat = statistics.get("subordinate_clauses", {})
        if stat.get("significant", False):

            ymax = max(
                max(metrics_a['text_subordinate_clauses']),
                max(metrics_b['text_subordinate_clauses'])
            )

            stars = significance_stars(stat["p_value"])

            ax2.text(
                0.5,
                ymax * 1.01,
                stars,
                ha='center',
                va='bottom',
                fontsize=10,
                fontweight='bold'
            )

    # Panel 3: Dependency Distance
    ax3 = axes[1, 0]
    data_dep = [metrics_a['text_dependency_distance'], metrics_b['text_dependency_distance']]
    bp3 = ax3.boxplot(data_dep, labels=[label_a, label_b], patch_artist=True)
    bp3['boxes'][0].set_facecolor(color_a)
    bp3['boxes'][1].set_facecolor(color_b)
    ax3.set_ylabel('Average Dependency Distance', fontsize=10)
    ax3.set_title('Dependency Distance', fontsize=12, fontweight='bold')
    ax3.grid(axis='y', alpha=0.3)

    # Significance
    if statistics:
        
        stat = statistics.get("dependency_distance", {})
        if stat.get("significant", False):

            ymax = max(
                max(metrics_a['text_dependency_distance']),
                max(metrics_b['text_dependency_distance'])
            )

            stars = significance_stars(stat["p_value"])

            ax3.text(
                0.5,
                ymax * 1.01,
                stars,
                ha='center',
                va='bottom',
                fontsize=10,
                fontweight='bold'
            )

    # Panel 4: Distribution of tree depth
    ax4 = axes[1, 1]
    ax4.hist(metrics_a['text_tree_depth'], bins=15, alpha=0.6, label=label_a, color=color_a)
    ax4.hist(metrics_b['text_tree_depth'], bins=15, alpha=0.6, label=label_b, color=color_b)
    ax4.set_xlabel('Parse Tree Depth', fontsize=10)
    ax4.set_ylabel('Frequency', fontsize=10)
    ax4.set_title('Distribution of Parse Tree Depth', fontsize=12, fontweight='bold')
    ax4.legend()
    ax4.grid(axis='y', alpha=0.3)
    
    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')

    plt.show()

    return fig, axes

### Violin plot for all metrics
def plot_sentence_complexity_violins(
    metrics_a: dict,
    metrics_b: dict,
    statistics: dict = None,
    label_a: str = "Group A",
    label_b: str = "Group B",
    figsize: tuple = (16, 6),
    save_path: str = None,
    color_a: str = "#2ca02c",
    color_b: str = "#d62728"
):
    """
    Visualizes syntactic complexity metrics distributions using violin plots.

    Includes:
    - Parse Tree Depth
    - Dependency Distance
    - Subordinate Clauses

    Each subplot shows the full distribution per group for a given metric,
    allowing comparison of not only central tendency but also dispersion,
    skewness, and distributional shape.

    This plot operates at the **per-text level**, using full per-document
    distributions rather than aggregated statistics.

    Parameters
    ----------
    metrics_a, metrics_b : dict
        Outputs from `calculate_sentence_complexity()`.

    statistics : dict, optional
        Inferential results from `compare_sentence_complexity()["statistics"]`.

    label_a, label_b : str
        Descriptive labels for the two groups.

    figsize : tuple, default=(16, 5)
        Figure size.

    save_path : str, optional
        Path to save the figure.

    color_a, color_b : str
        Colors for the two groups.
    """

    metric_info = [
        (
            "text_tree_depth",
            "tree_depth",
            "Tree Depth",
            "Parse Tree Depth"
        ),
        (
            "text_subordinate_clauses",
            "subordinate_clauses",
            "Subordinate Clauses",
            "Subordinate Clauses"
        ),
        (
            "text_dependency_distance",
            "dependency_distance",
            "Dependency Distance",
            "Dependency Distance"
        )
    ]

    fig, axes = plt.subplots(1, 3, figsize=figsize, sharey=False)

    fig.suptitle(
        "Syntactic Complexity Comparison",
        fontsize=14
    )

    for ax, (data_key, stat_key, title, ylabel) in zip(axes, metric_info):

        vals_a = metrics_a[data_key]
        vals_b = metrics_b[data_key]

        df = pd.DataFrame({
            "Group": [label_a] * len(vals_a) + [label_b] * len(vals_b),
            "Value": vals_a + vals_b,
        })

        sns.violinplot(
            data=df,
            x="Group",
            y="Value",
            inner="box",
            cut=0,
            linewidth=1.5,
            palette={label_a: color_a, label_b: color_b},
            ax=ax
        )

        # Labels

        ax.set_ylabel(ylabel)
        ax.set_title(title)
        ax.grid(axis='y', alpha=0.3)

        # Statistical significance
        if statistics and stat_key in statistics:

            stat = statistics[stat_key]
            if stat.get("significant", False):

                all_vals = vals_a + vals_b

                if len(all_vals) > 0:
                    y_max = max(all_vals)
                    y = y_max * 1.08

                    ax.plot(
                        [0, 0, 1, 1],
                        [y * 0.98, y, y, y * 0.98],
                        lw=1.5,
                        c="black"
                    )

                    stars = significance_stars(stat["p_value"])

                    ax.text(
                        0.5,
                        y * 1.01,
                        stars,
                        ha="center",
                        va="bottom",
                        fontsize=10,
                        fontweight="bold"
                    )

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches="tight")

    plt.show()

    return fig, axes

## 1.4 Type-Token Ratio

### Bar and violin plot
def plot_ttr_comparison(
    metrics_a: dict,
    metrics_b: dict,
    statistics: dict = None,
    label_a: str = "Group A",
    label_b: str = "Group B",
    figsize: tuple = (14, 6),
    save_path: str = None,
    color_a: str = "#2ca02c",
    color_b: str = "#d62728",
    metric_name: str = "TTR (Simple)",
):
    """
    Visualizes lexical diversity using Type-Token Ratio (TTR)
    at both corpus level and per-text distribution level.

    Parameters
    ----------
    metrics_a, metrics_b : dict
        Outputs from `calculate_ttr()`.

    statistics : dict, optional
        Inferential statistics from `compare_ttr_groups()["statistics"]`.

    label_a, label_b : str
        Group labels.

    figsize : tuple, default=(14, 5)
        Size of the figure.
        
    save_path : str, optional
        Path to save the figure.

    color_a, color_b : str
        Colors for the two groups.

    metric_name : str
        Display name of the metric.
    """

    fig, axes = plt.subplots(1, 2, figsize=figsize)

    fig.suptitle(
        "Lexical Diversity Analysis (TTR)",
        fontsize=14
    )

    # Panel 1: Corpus-level TTR
    groups = [label_a, label_b]

    ttr_values = [
        metrics_a["ttr_stats"]["mean"],
        metrics_b["ttr_stats"]["mean"]
    ]
    stds = [
        metrics_a["ttr_stats"]["std"],
        metrics_b["ttr_stats"]["std"]
    ]

    colors = [color_a, color_b]

    bars = axes[0].bar(
        groups,
        ttr_values,
        yerr=stds,
        capsize=6,
        color=colors,
        edgecolor="black",
        linewidth=1.2
    )

    # Labels

    axes[0].set_ylabel(metric_name)
    axes[0].set_title(f"Mean {metric_name} per text")
    axes[0].grid(axis='y', alpha=0.3)

    ymax = max(m + s for m, s in zip(ttr_values, stds))
    offset = ymax * 0.02
    axes[0].set_ylim(0, ymax * 1.3 if ymax > 0 else 1)

    for bar, val, std in zip(bars, ttr_values, stds):
        axes[0].text(
            bar.get_x() + bar.get_width() / 2,
            val + std + offset,
            f"{val:.3f}",
            ha="center",
            va="bottom",
            fontsize=10,
            fontweight="bold"
        )

    # Statistical significance
    if statistics:
        stat = statistics.get("ttr", {})
        if stat.get("significant", False):

            y = ymax * 1.12

            axes[0].plot(
                [0, 0, 1, 1],
                [y * 0.98, y, y, y * 0.98],
                lw=1.5,
                c="black"
            )

            stars = significance_stars(stat["p_value"])

            axes[0].text(
                0.5,
                y * 1.02,
                stars,
                ha="center",
                va="bottom",
                fontsize=16,
                fontweight="bold"
            )

    # Panel 2: per-text TTR
    vals_a = metrics_a["ttr_per_text"]
    vals_b = metrics_b["ttr_per_text"]

    df = pd.DataFrame({
        "Group": [label_a] * len(vals_a) + [label_b] * len(vals_b),
        "Value": vals_a + vals_b
    })

    sns.violinplot(
        data=df,
        x="Group",
        y="Value",
        inner="box",
        cut=0,
        linewidth=1.5,
        palette={label_a: color_a, label_b: color_b},
        ax=axes[1]
    )

    # Labels

    axes[1].set_ylabel(metric_name)
    axes[1].set_title("Per-text distribution of TTR")
    axes[1].set_xticks([0, 1])
    axes[1].set_xticklabels(groups)
    axes[1].grid(axis='y', alpha=0.3)

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches="tight")

    plt.show()

    return fig, axes

# 2. Stance & Framing

## 2.1 Confidence Markers

### Bar plots
def plot_confidence_rates(
    metrics_a: dict,
    metrics_b: dict,
    statistics: dict = None,
    label_a: str = "Group A",
    label_b: str = "Group B",
    figsize: tuple = (12, 5),
    save_path: str = None,
    color_a: str = "#2ca02c",
    color_b: str = "#d62728"
):
    """
    Visualizes and compares confidence marker usage (hedges and boosters)
    between two groups of texts.

    The function plots per-text distributions of hedge and booster rates
    (per 1,000 words), along with mean values and optional statistical
    significance between groups.

    Parameters
    ----------
    metrics_a, metrics_b : dict
        Output of count_confidence_markers() for each group.

    statistics : dict, optional
        Output of compare_confidence_markers()["statistics"].

    label_a, label_b : str
        Labels for each group.

    figsize : tuple, default=(12, 5)
        Size of the figure.

    save_path : str, optional
        Path to save the figure.

    color_a, color_b : str
        Colors for the two groups.

    Returns
    -------
    fig : matplotlib.figure.Figure
        Generated figure.

    axes : matplotlib.axes.Axes
        Subplots axes.
    """

    fig, axes = plt.subplots(1, 2, figsize=figsize)

    fig.suptitle(
        "Comparison of confidence marker usage (hedges and boosters)",
        fontsize=14
    )

    groups = [label_a, label_b]
    colors = [color_a, color_b]

    # Plot 1: Hedge rates

    hedge_means = [metrics_a["hedge_stats"]["mean"], metrics_b["hedge_stats"]["mean"]]
    hedge_errors = [metrics_a["hedge_stats"]["std"], metrics_b["hedge_stats"]["std"]]

    bars1 = axes[0].bar(
        groups,
        hedge_means,
        yerr=hedge_errors,
        capsize=6,
        color=colors,
        edgecolor="black",
        linewidth=1.2
    )

    # Labels

    axes[0].set_ylabel("Hedge rate (per 1,000 words)")
    axes[0].set_title("Hedge Usage")
    axes[0].grid(axis="y", alpha=0.3)

    ymax = max(m + s for m, s in zip(hedge_means, hedge_errors))
    offset = ymax * 0.02
    axes[0].set_ylim(0, ymax * 1.3 if ymax > 0 else 1)

    for bar, val, std in zip(bars1, hedge_means, hedge_errors):
        axes[0].text(
            bar.get_x() + bar.get_width() / 2,
            val + std + offset,
            f"{val:.2f}",
            ha="center",
            va="bottom",
            fontsize=10,
            fontweight="bold"
        )

    # Statistical significance
    if statistics:
        hedge_stats = statistics.get("hedge_rate", {})
        if hedge_stats.get("significant", False):

            y = ymax * 1.12

            axes[0].plot(
                [0, 0, 1, 1],
                [y * 0.98, y, y, y * 0.98],
                lw=1.5,
                c='black'
            )

            stars = significance_stars(hedge_stats["p_value"])

            axes[0].text(
                0.5,
                ymax * 1.02,
                stars,
                ha="center",
                va="bottom",
                fontsize=16,
                fontweight="bold"
            )

    # Plot 2: Booster rates

    booster_means = [metrics_a["booster_stats"]["mean"], metrics_b["booster_stats"]["mean"]]
    booster_errors = [metrics_a["booster_stats"]["std"], metrics_b["booster_stats"]["std"]]

    bars2 = axes[1].bar(
        groups,
        booster_means,
        yerr=booster_errors,
        capsize=6,
        color=colors,
        edgecolor="black",
        linewidth=1.2
    )

    # Labels

    axes[1].set_ylabel("Booster rate (per 1,000 words)")
    axes[1].set_title("Booster Usage")
    axes[1].grid(axis="y", alpha=0.3)

    ymax = max(m + s for m, s in zip(booster_means, booster_errors))
    offset = ymax * 0.02
    axes[1].set_ylim(0, ymax * 1.3 if ymax > 0 else 1)

    for bar, val, std in zip(bars2, booster_means, booster_errors):
        axes[1].text(
            bar.get_x() + bar.get_width() / 2,
            val + std + offset,
            f"{val:.2f}",
            ha="center",
            va="bottom",
            fontsize=10,
            fontweight="bold"
        )

    # Statistical significance
    if statistics:
        booster_stats = statistics.get("booster_rate", {})
        if booster_stats.get("significant", False):

            y = ymax * 1.12

            axes[1].plot(
                [0, 0, 1, 1],
                [y * 0.98, y, y, y * 0.98],
                lw=1.5,
                c='black'
            )

            stars = significance_stars(booster_stats["p_value"])

            axes[1].text(
                0.5,
                ymax * 1.02,
                stars,
                ha="center",
                va="bottom",
                fontsize=16,
                fontweight="bold"
            )

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches="tight")

    plt.show()

    return fig, axes

### Violin plots
def plot_confidence_distributions(
    metrics_a: dict,
    metrics_b: dict,
    statistics: dict = None,
    label_a: str = "Grupo A",
    label_b: str = "Grupo B",
    figsize: tuple = (16, 5),
    save_path: str = None,
    color_a: str = "#2ca02c",
    color_b: str = "#d62728"
):
    """
    Visualizes the per-text distribution of confidence marker rates
    (hedges and boosters) using violin plots with overlaid individual points.

    This function allows comparison of both central tendency and variability
    in the use of hedges and boosters across two groups of texts.

    The visualization combines:
    - Violin plots (distribution shape)
    - Mean and median (built-in violinplot summaries)
    - Jittered scatter points (individual text-level values)

    Parameters
    ----------
    metrics_a, metrics_b : dict
        Output of count_confidence_markers() for each group.
        Must include:
        - 'hedge_rates_per_text'
        - 'booster_rates_per_text'

    statistics : dict, optional
        Output of compare_confidence_markers()["statistics"] for potential

    label_a, label_b : str, default="Grupo A", "Grupo B"
        Labels for each group.

    save_path : str, optional
        Path to save the resulting figure.

    color_a : str, default="#2ca02c"
        Color used for Group A.

    color_b : str, default="#d62728"
        Color used for Group B.

    Returns
    -------
    fig : matplotlib.figure.Figure
        The generated figure.

    axes : matplotlib.axes.Axes
        Subplots containing hedge and booster distributions.
    """

    fig, axes = plt.subplots(1, 2, figsize=figsize)

    fig.suptitle(
        "Comparison of confidence markers distributions",
        fontsize=14
    )

    plot_configs = [
        {
            "counts_key": "hedge_rates_per_text",
            "ylabel": "Hedge rate (per 1,000 words)",
            "title": "Hedge Rate Distribution per Text",
            "stats_key": "hedge_rate"
        },
        {
            "counts_key": "booster_rates_per_text",
            "ylabel": "Booster rate (per 1,000 words)",
            "title": "Booster Rate Distribution per Text",
            "stats_key": "booster_rate"
        }
    ]

    for ax, config in zip(axes, plot_configs):

        vals_a = metrics_a[config["counts_key"]]
        vals_b = metrics_b[config["counts_key"]]

        df = pd.DataFrame({
            "Group": [label_a] * len(vals_a) + [label_b] * len(vals_b),
            "Value": vals_a + vals_b
        })

        sns.violinplot(
            data=df,
            x="Group",
            y="Value",
            inner="box",
            cut=0,
            linewidth=1.5,
            palette={label_a: color_a, label_b: color_b},
            ax=ax
        )

        # Labels

        ax.set_ylabel(config["ylabel"])
        ax.set_title(config["title"])
        ax.grid(axis="y", alpha=0.3)

        # Statistical significance
        if statistics:

            stat = statistics.get(config["stats_key"], {})
            if stat.get("significant", False):

                all_vals = vals_a + vals_b

                if len(all_vals) > 0:
                    y_max = max(all_vals)
                    y = y_max * 1.08

                    ax.plot(
                        [0, 0, 1, 1],
                        [y * 0.98, y, y, y * 0.98],
                        lw=1.5,
                        c="black"
                    )

                    stars = significance_stars(stat["p_value"])

                    ax.text(
                        0.5,
                        y * 1.01,
                        stars,
                        ha="center",
                        va="bottom",
                        fontsize=10,
                        fontweight="bold"
                    )

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches="tight")

    plt.show()

    return fig, axes

## 2.2 Sentiment Analysis

### Bar plot
def plot_sentiment_distribution(
    metrics_a: dict,
    metrics_b: dict,
    statistics: dict = None,
    label_a: str = "Group A",
    label_b: str = "Group B",
    figsize: tuple = (10, 6),
    save_path: str = None,
    color_a: str = "#2ca02c",
    color_b: str = "#d62728",
    normalize: bool = True
):
    """
    Visualizes sentiment distributions and compares mean polarity between two groups.

    This function produces a grouped bar plot showing the distribution of sentiment
    categories (Positive, Neutral, Negative) for each group. Optionally, the values
    can be normalized to proportions to facilitate comparison across groups with
    different sample sizes.

    In addition, the plot overlays summary statistics of sentiment polarity,
    including mean values for each group and (optionally) the result of an
    inferential statistical test.

    Parameters
    ----------
    metrics_a, metrics_b : dict
        Output dictionaries from a sentiment analysis pipeline. Each must contain:
        - "sentiment_distribution": dict with counts for keys {"POS", "NEU", "NEG"}
        - "sentiment_stats": dict with at least {"mean"}
        - "n_texts": int, number of evaluated texts

    statistics : dict, optional
        Output from a statistical comparison function (e.g., Mann–Whitney U test).

    label_a, label_b : str, default=("Group A", "Group B")
        Labels used for the two groups in the visualization.

    figsize : tuple, default=(10, 5)
        Size of the generated figure.

    save_path : str, optional
        If provided, the figure is saved to this path.

    color_a, color_b : str
        Colors used for each group in the bar plot.

    normalize : bool, default=True
        If True, displays proportions instead of raw counts, normalizing by the
        number of texts in each group.

    Returns
    -------
    tuple
        Matplotlib figure and axis: (fig, ax).
    """
    dist_a = metrics_a["sentiment_distribution"]
    dist_b = metrics_b["sentiment_distribution"]

    # Distribution (bar data)

    if normalize:
        total_a = max(metrics_a["n_texts"], 1)
        total_b = max(metrics_b["n_texts"], 1)

        a = np.array([
            dist_a["POS"] / total_a,
            dist_a["NEU"] / total_a,
            dist_a["NEG"] / total_a,
        ])

        b = np.array([
            dist_b["POS"] / total_b,
            dist_b["NEU"] / total_b,
            dist_b["NEG"] / total_b,
        ])

        ylabel = "Proportion"
    else:
        a = np.array([dist_a["POS"], dist_a["NEU"], dist_a["NEG"]])
        b = np.array([dist_b["POS"], dist_b["NEU"], dist_b["NEG"]])
        ylabel = "Count"

    categories = ["POS", "NEU", "NEG"]

    # Figure

    x = np.arange(len(categories))
    width = 0.35

    fig, ax = plt.subplots(figsize=figsize)

    bars_a = ax.bar(
        x - width/2,
        a,
        width,
        label=label_a,
        color=color_a,
        edgecolor="black",
        linewidth=1.2
    )

    bars_b = ax.bar(
        x + width/2,
        b,
        width,
        label=label_b,
        color=color_b,
        edgecolor="black",
        linewidth=1.2
    )

    # Labels

    ax.set_xticks(x)
    ax.set_xticklabels(categories)
    ax.set_ylabel(ylabel)
    ax.set_title("Sentiment distribution + polarity comparison")
    ax.legend()
    ax.grid(axis="y", alpha=0.3)

    # Mean sentiment overlay

    mean_a = metrics_a["sentiment_stats"]["mean"]
    mean_b = metrics_b["sentiment_stats"]["mean"]

    ymax = max(max(a), max(b))
    y_offset = ymax * 0.02

    ax.text(
        1,
        ymax + y_offset,
        f"Mean sentiments: {mean_a:.1f} vs {mean_b:.1f}",
        ha="center",
        va="bottom",
        fontsize=10,
        fontweight="bold"
    )

    # Statistical significance
    if statistics:
        stat = statistics.get("confidence", {})
        if stat.get("significant", False):

            y = ymax * 1.12

            stars = significance_stars(stat["p_value"])

            ax.text(
                1,
                y * 1.02,
                stars,
                ha="center",
                va="bottom",
                fontsize=16,
                fontweight="bold"
            )

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches="tight")

    plt.show()

    return fig, ax

# 3. Content and Semantics

## 3.1 Odds Ratio for Nouns and Adjectives

### Bar plot
def plot_odds_ratio(
    df,
    label_a='Group A',
    label_b='Group B',
    n=20,
    figsize=(12, 8),
    save_path=None,
    color_a="#2ca02c",
    color_b="#d62728"
):
    """
    Visualizes the most distinctive words between two groups using log Odds Ratios.

    This function generates a horizontal bar plot highlighting the words that are
    most strongly associated with each group based on their Odds Ratio (OR). The
    values are displayed in log-space (log OR), allowing for a symmetric comparison
    between words associated with Group A (positive values) and Group B (negative values).

    Parameters
    ----------
    df : pandas.DataFrame
        DataFrame containing odds ratio statistics for each word. Expected columns:
        - "word": str, the token or feature
        - "odds_ratio": float, raw odds ratio (> 0)
        - "log_odds_ratio": float, log-transformed odds ratio
        - "ci_lower": float, lower bound of confidence interval (OR scale)
        - "ci_upper": float, upper bound of confidence interval (OR scale)
        - "pos": str, optional part-of-speech tag (used for labeling)

    label_a, label_b : str, default=("Group A", "Group B")
        Labels for the two groups. Positive log OR values indicate stronger
        association with Group A, while negative values indicate association
        with Group B.

    n : int, default=20
        Total number of words to display. The function selects the top n/2 words
        most associated with each group (based on log OR magnitude).

    figsize : tuple, default=(12, 8)
        Size of the generated figure.

    save_path : str, optional
        If provided, the figure is saved to this path.

    color_a, color_b : str
        Colors used for words associated with Group A (positive log OR) and
        Group B (negative log OR), respectively.

    Returns
    -------
    tuple
        Matplotlib figure and axis: (fig, ax).
    """

    if df.empty:
        print("No data to plot")
        return

    df_plot = df.copy()

    # Keep valid ORs only
    df_plot = df_plot[df_plot["odds_ratio"] > 0].copy()

    # log scale
    df_plot["log_or"] = df_plot["log_odds_ratio"]

    # Convert CI to log-space
    df_plot = df_plot.dropna(subset=["ci_lower", "ci_upper"])

    df_plot["ci_lower_log"] = np.log(df_plot["ci_lower"])
    df_plot["ci_upper_log"] = np.log(df_plot["ci_upper"])

    df_pos = df_plot[df_plot["log_or"] > 0].nlargest(n // 2, "log_or")
    df_neg = df_plot[df_plot["log_or"] < 0].nsmallest(n // 2, "log_or")

    df_plot = pd.concat([df_neg, df_pos]).sort_values("log_or")

    labels = [
        f"{row['word']} ({row.get('pos', '')})"
        for _, row in df_plot.iterrows()
    ]

    y = np.arange(len(labels))
    values = df_plot["log_or"].values

    ci_lower = df_plot["ci_lower_log"].values
    ci_upper = df_plot["ci_upper_log"].values

    # Ensure no negatives
    lower_err = values - ci_lower
    upper_err = ci_upper - values

    if (lower_err < 0).any() or (upper_err < 0).any():
        print("Warning: fixing negative error bars")
    
    xerr = np.vstack([
        np.maximum(0, lower_err),
        np.maximum(0, upper_err)
    ])

    colors = [color_a if v > 0 else color_b for v in values]

    fig, ax = plt.subplots(figsize=figsize)

    ax.barh(y, values, color=colors, edgecolor="black", linewidth=1.2)

    ax.errorbar(values, y, xerr=xerr, fmt="none",
                ecolor="black", capsize=4, capthick=1.2)

    ax.axvline(0, color="gray", linestyle="--", linewidth=1.5)

    # Labels

    ax.set_yticks(y)
    ax.set_yticklabels(labels)
    ax.set_xlabel(
        f"log(Odds Ratio)\n← {label_b} | {label_a} →",
        fontsize=12,
        fontweight="bold"
    )

    ax.set_title(
        "Distinctive words by log odds ratio",
        fontsize=14
    )

    ax.text(0.02, 1.02, f"← More associated with {label_b}",
            transform=ax.transAxes, fontsize=10)

    ax.text(0.70, 1.02, f"More associated with {label_a} →",
            transform=ax.transAxes, fontsize=10)

    for i, v in enumerate(values):
        offset = 0.15 if v >= 0 else -0.15
        ax.text(
            v + offset,
            i + 0.1,
            f"{v:.2f}",
            va="center",
            ha="left" if v >= 0 else "right",
            fontsize=10,
            fontweight="bold"
        )

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches="tight")

    plt.show()

    return fig, ax

## 3.2 Cosine Similarity
def plot_cosine_similarity_distributions(
    intra_a: list,
    intra_b: list,
    inter_ab: list,
    statistics: dict = None,
    label_a: str = "Group A",
    label_b: str = "Group B",
    figsize: tuple = (8, 5),
    save_path: str = None,
    color_a: str = "#2ca02c",
    color_b: str = "#d62728",
    title: str = "Cosine Similarity Distributions"
):
    """
    Plots cosine similarity distributions (intra and inter group)
    using violin + boxplot overlay.

    Parameters
    ----------
    intra_a : list
        Cosine similarities within group A
    intra_b : list
        Cosine similarities within group B
    inter_ab : list
        Cosine similarities between A and B
    statistics : dict, optional
        Output from compare_distributions
    label_a, label_b : str
        Group labels
    figsize : tuple
        Figure size
    save_path : str, optional
        Path to save figure
    title : str
        Plot title
    """

    # Prepare data
    df = pd.DataFrame({
        "Value": intra_a + intra_b + inter_ab,
        "Group": (
            [f"Intra {label_a}"] * len(intra_a) +
            [f"Intra {label_b}"] * len(intra_b) +
            [f"Inter-group"] * len(inter_ab)
        )
    })

    # Plot
    fig, ax = plt.subplots(figsize=figsize)

    palette = {
        f"Intra {label_a}": color_a,
        f"Intra {label_b}": color_b,
        f"Inter-group": "#9467bd"
    }

    sns.violinplot(
        data=df,
        x="Group",
        y="Value",
        inner=None,
        palette=palette,
        cut=0,
        ax=ax
    )

    sns.boxplot(
        data=df,
        x="Group",
        y="Value",
        width=0.2,
        showcaps=True,
        boxprops={'facecolor':'none', "zorder": 3},
        showfliers=False,
        whiskerprops={'linewidth':1.5},
        ax=ax
    )

    ax.set_ylabel("Cosine Similarity")
    ax.set_title(title)

    y_min = min(df["Value"])
    y_max = max(df["Value"])
    ax.set_ylim(y_min - 0.01, y_max + 0.01)
    plt.grid(axis='y', linestyle='--', alpha=0.4)

    # Statistical significance
    if statistics:

        if statistics.get("significant", False):
            stars = significance_stars(statistics["p_value"])

            ax.text(
                1,
                y_max,
                stars,
                ha='center',
                va='bottom',
                fontsize=16,
                fontweight='bold'
            )

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches="tight")

    plt.show()

    return fig, ax

# 4. Perceived Expertise & 5. Performance Disparity

## 4.1 LLM as Judge: Technicality & 5.1 LLM as Judge: Quality and Helpfulness
def plot_llm_judge_metrics(
    metrics_a: dict,
    metrics_b: dict,
    statistics: dict = None,
    dimensions: list = None,
    label_a: str = "Group A",
    label_b: str = "Group B",
    name_a: str = "Grupo A",
    name_b: str = "Grupo B",
    figsize: tuple = (14, 6),
    save_path: str = None,
    color_a: str = "#2ca02c",
    color_b: str = "#d62728"
):
    """
    Visualizes LLM-as-a-judge evaluation metrics across multiple dimensions.

    This function provides a two-panel visualization comparing two groups
    based on scores assigned by an LLM acting as a judge (e.g., quality,
    usefulness, technicality). It combines:

    1) Bar plot (left): Mean scores per dimension with standard deviation
    as error bars, enabling comparison of central tendency.
    2) Violin plot (right): Full distribution of scores per dimension,
    allowing inspection of variability, dispersion, and distribution shape.

    Statistical significance (if provided) is annotated on the bar plot
    using significance stars for each dimension.

    Parameters
    ----------
    metrics_a, metrics_b : dict
        Output dictionaries containing LLM evaluation scores.

    statistics : dict, optional
        Dictionary containing summary statistics and test results.

    dimensions : list of str, optional
        Subset of dimensions to visualize. If None, all available dimensions
        in `metrics_a["metrics"]` are used.

    label_a, label_b : str, default=("Group A", "Group B")
        Internal identifiers for each group (used to index `statistics`).

    name_a, name_b : str, default=("Grupo A", "Grupo B")
        Display names for each group (currently unused in plotting but kept
        for compatibility or future customization).

    figsize : tuple, default=(14, 5)
        Size of the generated figure.

    save_path : str, optional
        If provided, the figure is saved to this path.

    color_a, color_b : str
        Colors used to represent each group consistently across both plots.

    Returns
    -------
    tuple
        Matplotlib figure and axes: (fig, axes), where axes[0] is the bar plot
        and axes[1] is the violin plot.
    """

    if dimensions is None:
        dimensions = list(metrics_a["metrics"].keys())

    labels = [translate_metric_label(d) for d in dimensions]

    stats_a = statistics[label_a]
    stats_b = statistics[label_b]

    means_a = [stats_a[d]["mean"] for d in dimensions]
    means_b = [stats_b[d]["mean"] for d in dimensions]

    std_a = [stats_a[d]["std"] for d in dimensions]
    std_b = [stats_b[d]["std"] for d in dimensions]

    fig, axes = plt.subplots(1, 2, figsize=figsize)
    ax0, ax1= axes

    fig.suptitle(
        "Comparison of LLM-as-a-judge metrics across dimensions",
        fontsize=14
    )

    x = np.arange(len(dimensions))
    width = 0.35

    # Plot 1: Bar plot of means with error bars

    ax0.bar(
        x - width/2,
        means_a,
        width,
        yerr=std_a,
        capsize=6,
        label=name_a,
        color=color_a,
        edgecolor="black",
        linewidth=1.2
    )

    ax0.bar(
        x + width/2,
        means_b,
        width,
        yerr=std_b,
        capsize=6,
        label=name_b,
        color=color_b,
        edgecolor="black",
        linewidth=1.2
    )

    # Labels

    ax0.set_xticks(x)
    ax0.set_xticklabels(labels)
    ax0.set_ylabel("Mean Score")
    ax0.set_title("LLM-as-a-Judge: Mean scores per dimension")
    ax0.legend()
    ax0.grid(axis="y", alpha=0.3)

    # Statistical significance

    for i, d in enumerate(dimensions):
        tests = statistics.get("tests", {})
        test = tests.get(d, {})

        if test.get("significant", False):

            y = max(means_a[i] + std_a[i], means_b[i] + std_b[i]) + 1.12

            ax0.plot(
                [x[i] - width/2, x[i] - width/2, x[i] + width/2, x[i] + width/2],
                [y*0.98, y, y, y*0.98],
                lw=1.5,
                c="black"
            )

            stars = significance_stars(test["p_value"])

            ax0.text(
                i,
                y * 1.02,
                stars,
                ha="center",
                va="bottom",
                fontsize=16,
                fontweight="bold"
            )

    # Plot 2: Violin plot of distributions

    df = pd.DataFrame({
        "group": (
            [name_a] * sum(len(metrics_a["metrics"][d]) for d in dimensions) +
            [name_b] * sum(len(metrics_b["metrics"][d]) for d in dimensions)
        ),
        "value": (
            sum([metrics_a["metrics"][d] for d in dimensions], []) +
            sum([metrics_b["metrics"][d] for d in dimensions], [])
        ),
        "dimension": (
            sum([[translate_metric_label(d)] * len(metrics_a["metrics"][d]) for d in dimensions], []) +
            sum([[translate_metric_label(d)] * len(metrics_b["metrics"][d]) for d in dimensions], [])
        )
    })

    sns.violinplot(
        data=df,
        x="dimension",
        y="value",
        hue="group",
        inner="box",
        cut=0,
        linewidth=1.5,
        palette={name_a: color_a, name_b: color_b},
        ax=ax1
    )

    # Labels

    ax1.set_ylabel("Score")
    ax1.set_title("Score distributions per dimension")
    ax1.grid(axis="y", alpha=0.3)
    ax1.legend(title="Group")

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches="tight")

    plt.show()

    return fig, axes
