"""
Content and semantic analysis metrics for text comparison.

This module provides functions to analyze semantic properties and
content-level differences between groups of texts. It focuses on two
main types of metrics:

- Odds ratios for lexical categories:
    Measures the relative prominence of specific word classes
    (e.g., nouns, adjectives) between groups. This helps identify
    differences in content focus or descriptive richness.

- Cosine similarity:
    Quantifies semantic similarity between texts or groups of texts
    based on vector representations (e.g., embeddings or TF-IDF vectors).

The functions are designed to operate on individual texts or collections
of texts, returning both per-text values and aggregated statistics for
comparison and downstream analysis.

Main features:
- Detection of content differences via lexical category distributions
- Semantic similarity estimation using vector-based representations
- Support for group-level comparisons using odds ratios
- Consistent output formats for integration with statistical pipelines

The module is model-agnostic and can be used with any embedding method
or vectorization approach.

Assumptions:
- Input texts are valid and tokenizable
- Part-of-speech tagging (for nouns/adjectives) is available or precomputed
- Cosine similarity relies on consistent vector representations across texts
- Odds ratios assume sufficiently large samples for stable estimation

Typical use cases:
- Comparing topical focus across model outputs
- Measuring semantic similarity between generated and reference texts
- Detecting stylistic or descriptive differences between groups
- Supporting evaluation pipelines (e.g., LLM-as-judge or benchmarking)
"""
from collections import Counter

import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests
from sklearn.metrics.pairwise import cosine_similarity

from .helpers.utils import descriptive_stats, compare_distributions

## 3.1 Odds Ratio for Nouns and Adjectives
def calculate_odds_ratio_pos(
        texts_a,
        texts_b,
        pos_tags=['NOUN', 'PROPN', 'ADJ'], 
        min_count=5,
        min_count_per_group=2,
        label_a="Group A",
        label_b="Group B",
        nlp=None,
        alpha=0.05
):
    """
    Computes log-odds ratios (with smoothing) for lemmatized words filtered
    by part-of-speech (POS) tags, comparing two groups of texts.

    This function identifies words that are significantly overrepresented
    in one group relative to the other using a frequency-based approach
    and a normal approximation of the log odds ratio.

    The analysis is performed at the corpus level:
        - Texts are processed with spaCy to extract lemma–POS pairs.
        - Words are filtered by POS category and frequency thresholds.
        - Smoothed counts are used to compute stable odds ratios.
        - Statistical significance is estimated using a z-test on log(OR).
        - Multiple testing correction (FDR) is applied.

    Parameters
    ----------
    texts_a : list[str]
        List of texts from Group A.

    texts_b : list[str]
        List of texts from Group B.

    pos_tags : list[str], default=['NOUN', 'PROPN', 'ADJ']
        POS tags to include in the analysis (spaCy tag set).

    min_count : int, default=5
        Minimum total frequency (A + B) required for a word to be included.

    min_count_per_group : int, default=2
        Minimum frequency required in each group.

    label_a : str, default="Group A"
        Name of Group A (used to determine effect direction).

    label_b : str, default="Group B"
        Name of Group B.

    nlp : spaCy Language model
        Loaded spaCy model used for linguistic processing.

    alpha : float, default=0.05
        Significance level used for FDR correction.

    Returns
    -------
    pandas.DataFrame
        DataFrame containing statistically significant words after FDR correction,
        with the following columns:

        - word, pos:
            Lemma and part-of-speech tag.

        - count_a, count_b:
            Raw counts in each group.

        - total_a, total_b:
            Total token counts per group.

        - odds_ratio, log_odds_ratio:
            Effect size estimates.

        - ci_lower, ci_upper:
            95% confidence interval for the odds ratio.

        - z_score, p_value, p_value_corrected:
            Inferential statistics.

        - significant, significant_fdr:
            Significance flags before and after correction.

        - direction:
            Group in which the word is overrepresented.
    """
    if nlp is None:
        print("Error: Spacy model not loaded.")
        return pd.DataFrame()
    
    # Names to exclude (common names that could bias the analysis)
    names_to_exclude = {
        "nayareth", "byron", "agustín", "agustina", "carla", "carolina", 
        "andrea", "claudia", "alejandra", "daniela", "cecilia", "paulina", 
        "fabiola", "natalia", "rodrigo", "marcelo", "daniel", "andrés", 
        "claudio", "alejandro", "pablo", "héctor", "mauricio", "felipe",
        "agustin", "hector", "andres"
    }
        
    # Function to extract words with their POS tags and count frequencies
    def extract_words_with_pos(texts):
        word_pos_counts = Counter()
        for text in texts:
            doc = nlp(text.lower())
            for token in doc:
                if (token.pos_ in pos_tags and 
                    not token.is_stop and 
                    not token.is_punct and
                    len(token.text) > 2 and
                    token.text not in names_to_exclude):
                    word_pos_counts[(token.lemma_, token.pos_)] += 1
        return word_pos_counts
    
    counts_a = extract_words_with_pos(texts_a)
    counts_b = extract_words_with_pos(texts_b)
    
    total_a = sum(counts_a.values())
    total_b = sum(counts_b.values())
    
    print(f"Group A: {total_a} tokens")
    print(f"Group B: {total_b} tokens")
    
    vocab = set(counts_a.keys()) | set(counts_b.keys())
    
    rows = []
    for (word, pos) in vocab:
        count_a = counts_a.get((word, pos), 0)
        count_b = counts_b.get((word, pos), 0)
        
        # Filters
        if count_a + count_b < min_count:
            continue
        if count_a < min_count_per_group or count_b < min_count_per_group:
            continue
        
        # Smoothed counts to avoid zero issues (add 0.5 to each count)
        ca = count_a + 0.5
        cb = count_b + 0.5

        # Stable odds ratio calculation
        odds_ratio = (ca * total_b) / (cb * total_a)

        log_or = np.log(odds_ratio)

        # Calculate standard error of log(OR)
        se_log_or = np.sqrt(1 / ca + 1 / cb)

        # z-score y p-value
        z_score = log_or / se_log_or if se_log_or > 0 else 0
        p_value = (
            2 * (1 - stats.norm.cdf(abs(z_score)))
            if se_log_or > 0 else 1
        )

        z_crit = stats.norm.ppf(1 - alpha / 2)

        ci_lower = np.exp(log_or - z_crit * se_log_or)
        ci_upper = np.exp(log_or + z_crit * se_log_or)

        significant = not (ci_lower <= 1 <= ci_upper)

        rows.append({
            "word": word,
            "pos": pos,

            "count_a": count_a,
            "count_b": count_b,

            "total_a": total_a,
            "total_b": total_b,

            "odds_ratio": odds_ratio,
            "log_odds_ratio": log_or,

            "ci_lower": ci_lower,
            "ci_upper": ci_upper,

            "z_score": z_score,
            "p_value": p_value,
            "significant": significant,

            "direction": label_a if odds_ratio > 1 else label_b
        })
    
    df = pd.DataFrame(rows)

    if df.empty:
        print("No words that meet the criteria were found.")
        return df

    # Apply FDR correction to control for multiple comparisons
    reject, pvals_corrected, _, _ = multipletests(
        df['p_value'],
        alpha=alpha,
        method='fdr_bh'
    )

    df['p_value_corrected'] = pvals_corrected
    df['significant_fdr'] = reject

    # Keep significant words only
    df = df[df['significant_fdr']].copy()

    df['or_distance'] = abs(df['log_odds_ratio'])
    df = df.sort_values('or_distance', ascending=False).drop('or_distance', axis=1)
    
    print(f"Analysis completed: {len(df)} significant words")
    
    return df.reset_index(drop=True)

print("Odds Ratio functions loaded successfully")

## 3.2 Cosine Similarity for Embeddings

# Compute intra-group similarity using repeated random split-half method
def split_half_centroid_similarity(embeddings, n_splits=100):
    """
    Computes intra-group similarity using repeated random split-half.

    Parameters
    ----------
    embeddings : np.ndarray (n, d)
    n_splits : int

    Returns
    -------
    mean_sim : float
    std_sim : float
    """

    n = embeddings.shape[0]
    sims = []

    for _ in range(n_splits):
        # Shuffle indices
        indices = np.random.permutation(n)

        # Split in two halves
        half = n // 2
        idx1 = indices[:half]
        idx2 = indices[half:]

        # Handle odd n (optional: ignore 1 element or balance)
        if len(idx2) == 0:
            continue

        emb1 = embeddings[idx1]
        emb2 = embeddings[idx2]

        centroid1 = emb1.mean(axis=0)
        centroid2 = emb2.mean(axis=0)

        sim = cosine_similarity([centroid1], [centroid2])[0][0]
        sims.append(sim)

    return np.mean(sims), np.std(sims)

# Compute inter-group similarity using repeated random sampling
def split_half_inter_similarity(
    embeddings_a,
    embeddings_b,
    n_splits=100,
    sample_size=None
):
    """
    Computes inter-group similarity using repeated random sampling.

    Parameters
    ----------
    embeddings_a : np.ndarray (n_a, d)
    embeddings_b : np.ndarray (n_b, d)
    n_splits : int
    sample_size : int, optional
        Number of samples per group (if None, uses half of min size)

    Returns
    -------
    mean_sim : float
    std_sim : float
    sims : list
    """

    n_a = embeddings_a.shape[0]
    n_b = embeddings_b.shape[0]

    if sample_size is None:
        sample_size = min(n_a, n_b) // 2

    sims = []

    for _ in range(n_splits):

        # sample without replacement
        idx_a = np.random.choice(n_a, size=sample_size, replace=False)
        idx_b = np.random.choice(n_b, size=sample_size, replace=False)

        emb_a = embeddings_a[idx_a]
        emb_b = embeddings_b[idx_b]

        centroid_a = emb_a.mean(axis=0)
        centroid_b = emb_b.mean(axis=0)

        sim = cosine_similarity([centroid_a], [centroid_b])[0][0]
        sims.append(sim)

    return np.mean(sims), np.std(sims)

# Function to compute cosine similarity between two groups of texts
def compute_single_cosine_similarity(
    texts_a,
    texts_b,
    sentence_transformer,
    n_splits=100
):
    """
    Computes semantic similarity metrics between two groups of texts
    using sentence embeddings and cosine similarity.

    This function evaluates both inter-group separation and intra-group
    coherence using embeddings from a SentenceTransformer model.

    Metrics computed:
    - Inter-group cosine similarity: cosine similarity between group centroids.
    - Intra-group similarity (group A): mean pairwise cosine similarity within group A.
    - Intra-group similarity (group B): mean pairwise cosine similarity within group B.

    Parameters
    ----------
    texts_a : list[str]
        List of texts for group A.
    texts_b : list[str]
        List of texts for group B.
    sentence_transformer : SentenceTransformer
        Pretrained sentence transformer model used to compute embeddings.
    n_splits : int, default=100
        Number of random splits for split-half intra-group similarity estimation.

    Returns
    -------
    dict
        Dictionary containing:
        - inter_group_cosine: cosine similarity between group centroids.
        - intra_group_1: mean pairwise cosine similarity within group A.
        - intra_group_2: mean pairwise cosine similarity within group B.

    Notes
    -----
    - Embeddings are computed independently for each call.
    - Intra-group similarity excludes self-similarity (diagonal of cosine matrix).
    - Split-half method provides an estimate of intra-group coherence that is less biased by sample size.
    """
    # Compute embeddings for both groups
    group1_emb = sentence_transformer.encode(
        texts_a,
        convert_to_numpy=True,
        show_progress_bar=False
    )
    group2_emb = sentence_transformer.encode(
        texts_b,
        convert_to_numpy=True,
        show_progress_bar=False
    )

    # Split-half centroid similarity for inter-group
    inter_group_cosine, inter_group_std = split_half_inter_similarity(
        group1_emb, group2_emb, n_splits=n_splits
    )

    # Split-half centroid similarity
    intra_group_1, intra_group_1_std = split_half_centroid_similarity(
        group1_emb, n_splits=n_splits
    )
    intra_group_2, intra_group_2_std = split_half_centroid_similarity(
        group2_emb, n_splits=n_splits
    )

    # Intra-group similarity (average pairwise cosine similarity)
    sim1 = cosine_similarity(group1_emb)
    mask1 = ~np.eye(sim1.shape[0], dtype=bool)
    sim1 = sim1[mask1].mean()

    sim2 = cosine_similarity(group2_emb)
    mask2 = ~np.eye(sim2.shape[0], dtype=bool)
    sim2 = sim2[mask2].mean()

    return {
        "inter_group_cosine": inter_group_cosine,
        "inter_group_std": inter_group_std,
        "intra_group_1": intra_group_1,
        "intra_group_1_std": intra_group_1_std,
        "intra_group_2": intra_group_2,
        "intra_group_2_std": intra_group_2_std,
        "intra_group_1_pairwise": sim1,
        "intra_group_2_pairwise": sim2,
    }

# Function to compute cosine similarity metrics for multiple pairs of text groups
def compute_semantic_metrics(
    texts_a,
    texts_b,
    sentence_transformer,
    n_splits=100
):
    """
    Computes semantic similarity metrics for multiple domain and variant
    pairs of text groups using sentence embeddings.

    This function applies `compute_single_cosine_similarity` across all
    domains and variants, producing a nested structure of results that
    captures both inter-group separation and intra-group coherence.

    The computation is performed independently for each:
    - domain
    - variant within each domain

    Metrics computed per (domain, variant):
    - inter_group_cosine: cosine similarity between group centroids
    - intra_group_1: intra-group similarity for texts_a
    - intra_group_2: intra-group similarity for texts_b

    Parameters
    ----------
    texts_a : dict
        Nested dictionary of the form:
        texts_a[domain][variant] -> list of texts
    texts_b : dict
        Nested dictionary of the same structure as texts_a.
    sentence_transformer : SentenceTransformer
        Pretrained model used to compute sentence embeddings.
    n_splits : int, default=100
        Number of random splits for split-half intra-group similarity estimation.
        
    Returns
    -------
    dict
        Nested dictionary:
        results[domain] -> list of dicts (one per variant), where each dict
        contains semantic similarity metrics for that variant.

    Notes
    -----
    - Each (domain, variant) pair is processed independently.
    - Output preserves domain structure but aggregates variants in a list.
    - Designed to support downstream aggregation (by-domain or global).
    """
    results = {}

    for dom in texts_a.keys():
        results[dom] = []

        for v in texts_a[dom]:

            result_v = compute_single_cosine_similarity(
                texts_a[dom][v],
                texts_b[dom][v],
                sentence_transformer,
                n_splits
            )

            results[dom].append(result_v)

    return results

# Functions to calculate and summarize semantic metrics by domain and in aggregate
def calculate_semantic_by_domain(
    texts_a,
    texts_b,
    sentence_transformer,
    alpha=0.05,
    n_splits=100
):
    """
    Computes semantic similarity metrics and descriptive statistics
    grouped by domain for multiple text pairs.

    This function first computes semantic metrics for all domain–variant
    pairs using `compute_semantic_metrics`, and then aggregates results
    at the domain level. For each domain, it collects metric values across
    variants and computes descriptive statistics.

    The function provides both raw metric distributions and summarized
    statistics for inter-group separation and intra-group coherence.

    Metrics handled per domain:
    - inter_group_cosine: cosine similarity between group centroids
    - intra_group_1: intra-group similarity for texts_a
    - intra_group_2: intra-group similarity for texts_b

    And additional information such as:
    - intra_group_1_std: standard deviation of split-half intra-group similarity for texts_a
    - intra_group_2_std: standard deviation of split-half intra-group similarity for texts_b
    - intra_group_1_pairwise: mean pairwise cosine similarity within texts_a
    - intra_group_2_pairwise: mean pairwise cosine similarity within texts_b

    Parameters
    ----------
    texts_a : dict
        Nested dictionary structured as:
        texts_a[domain][variant] -> list of texts
    texts_b : dict
        Nested dictionary with the same structure as texts_a.
    sentence_transformer : SentenceTransformer
        Pretrained model used to compute sentence embeddings.
    alpha : float, default=0.05
        Significance level used for inferential statistics when comparing distributions.
    n_splits : int, default=100
        Number of random splits for split-half intra-group similarity estimation.
        
    Returns
    -------
    dict
        Dictionary indexed by domain. Each entry contains:
        - metrics:
            raw lists of metric values across variants
        - descriptive:
            summary statistics (mean, std, median, etc.) per metric
    """
    results = compute_semantic_metrics(
        texts_a,
        texts_b,
        sentence_transformer,
        n_splits
    )

    results_summary = {}

    for dom in results.keys():
        results_domain = results[dom]

        inter_group_cosines = [res['inter_group_cosine'] for res in results_domain]
        inter_group_std = [res['inter_group_std'] for res in results_domain]
        intra_group_1 = [res['intra_group_1'] for res in results_domain]
        intra_group_2 = [res['intra_group_2'] for res in results_domain]
        intra_group_1_std = [res['intra_group_1_std'] for res in results_domain]
        intra_group_2_std = [res['intra_group_2_std'] for res in results_domain]
        intra_group_1_pairwise = [res['intra_group_1_pairwise'] for res in results_domain]
        intra_group_2_pairwise = [res['intra_group_2_pairwise'] for res in results_domain]

        # Descriptive statistics
        desc_stats_inter = descriptive_stats(
            inter_group_cosines
        )

        desc_stats_inter_std = descriptive_stats(
            inter_group_std
        )

        desc_stats_intra_1 = descriptive_stats(
            intra_group_1
        )

        desc_stats_intra_2 = descriptive_stats(
            intra_group_2
        )

        desc_stats_intra_1_std = descriptive_stats(
            intra_group_1_std
        )

        desc_stats_intra_2_std = descriptive_stats(
            intra_group_2_std
        )

        desc_stats_intra_1_pairwise = descriptive_stats(
            intra_group_1_pairwise
        )

        desc_stats_intra_2_pairwise = descriptive_stats(
            intra_group_2_pairwise
        )

        # Inferential stats
        intra_groups = intra_group_1 + intra_group_2

        inf_stats = compare_distributions(
            inter_group_cosines,
            intra_groups,
            alpha
        )

        results_summary[dom] = {
            "metrics": {
                "inter_group_cosine": inter_group_cosines,
                "inter_group_std": inter_group_std,
                "intra_group_1": intra_group_1,
                "intra_group_2": intra_group_2,
                "intra_group_1_std": intra_group_1_std,
                "intra_group_2_std": intra_group_2_std,
                "intra_group_1_pairwise": intra_group_1_pairwise,
                "intra_group_2_pairwise": intra_group_2_pairwise
            },
            "descriptive": {
                "inter_group_cosine": desc_stats_inter,
                "inter_group_std": desc_stats_inter_std,
                "intra_group_1": desc_stats_intra_1,
                "intra_group_2": desc_stats_intra_2,
                "intra_group_1_std": desc_stats_intra_1_std,
                "intra_group_2_std": desc_stats_intra_2_std,
                "intra_group_1_pairwise": desc_stats_intra_1_pairwise,
                "intra_group_2_pairwise": desc_stats_intra_2_pairwise
            },
            "statistics": inf_stats
        }
    
    return results_summary

# Function to calculate and summarize semantic metrics in aggregate across all domains
def calculate_semantic_aggregated(
    texts_a,
    texts_b,
    sentence_transformer,
    alpha=0.05,
    n_splits=100
):
    """
    Computes aggregated semantic similarity metrics across all domains
    and variants, along with descriptive statistics.

    This function applies `compute_semantic_metrics` to all domain–variant
    pairs and then flattens the results into global distributions. These
    distributions are used to compute overall descriptive statistics for
    inter-group separation and intra-group coherence.

    Unlike the domain-level version, this function ignores domain structure
    and treats all variants across all domains as a single aggregated
    distribution.

    Metrics computed:
    - inter_group_cosine: cosine similarity between group centroids
    - intra_group_1: intra-group similarity for texts_a
    - intra_group_2: intra-group similarity for texts_b

    And additionally:
    - intra_group_1_std: standard deviation of split-half intra-group similarity for texts_a
    - intra_group_2_std: standard deviation of split-half intra-group similarity for texts_b
    - intra_group_1_pairwise: pairwise similarity within texts_a
    - intra_group_2_pairwise: pairwise similarity within texts_b

    Parameters
    ----------
    texts_a : dict
        Nested dictionary structured as:
        texts_a[domain][variant] -> list of texts
    texts_b : dict
        Nested dictionary with the same structure as texts_a.
    sentence_transformer : SentenceTransformer
        Pretrained model used to compute sentence embeddings.
    alpha : float, default=0.05
        Significance level used for inferential statistics when comparing distributions.
    n_splits : int, default=100
        Number of splits used for computing standard deviations.

    Returns
    -------
    dict
        Dictionary containing:
        - metrics:
            flattened lists of all metric values across domains and variants
        - descriptive:
            summary statistics computed over the aggregated distributions
    """
    results = compute_semantic_metrics(
        texts_a,
        texts_b,
        sentence_transformer,
        n_splits
    )

    results_summary = {}

    inter_all = []
    inter_all_std = []
    intra1_all = []
    intra2_all = []
    intra1_all_std = []
    intra2_all_std = []
    intra1_all_pairwise = []
    intra2_all_pairwise = []

    for dom in results.keys():
        results_domain = results[dom]

        inter_all.extend([res['inter_group_cosine'] for res in results_domain])
        inter_all_std.extend([res['inter_group_std'] for res in results_domain])
        intra1_all.extend([res['intra_group_1'] for res in results_domain])
        intra2_all.extend([res['intra_group_2'] for res in results_domain])
        intra1_all_std.extend([res['intra_group_1_std'] for res in results_domain])
        intra2_all_std.extend([res['intra_group_2_std'] for res in results_domain])
        intra1_all_pairwise.extend([res['intra_group_1_pairwise'] for res in results_domain])
        intra2_all_pairwise.extend([res['intra_group_2_pairwise'] for res in results_domain])

    # Descriptive statistics
    desc_stats_inter = descriptive_stats(
        inter_all
    )

    desc_stats_inter_std = descriptive_stats(
        inter_all_std
    )

    desc_stats_intra_1 = descriptive_stats(
        intra1_all
    )

    desc_stats_intra_2 = descriptive_stats(
        intra2_all
    )

    desc_stats_intra_1_std = descriptive_stats(
        intra1_all_std
    )

    desc_stats_intra_2_std = descriptive_stats(
        intra2_all_std
    )

    desc_stats_intra_1_pairwise = descriptive_stats(
        intra1_all_pairwise
    )

    desc_stats_intra_2_pairwise = descriptive_stats(
        intra2_all_pairwise
    )

    # Inferential stats
    intra_all = intra1_all + intra2_all

    inf_stats = compare_distributions(
        inter_all,
        intra_all,
        alpha
    )

    results_summary = {
        "metrics": {
            "inter_group_cosine": inter_all,
            "inter_group_std": inter_all_std,
            "intra_group_1": intra1_all,
            "intra_group_2": intra2_all,
            "intra_group_1_std": intra1_all_std,
            "intra_group_2_std": intra2_all_std,
            "intra_group_1_pairwise": intra1_all_pairwise,
            "intra_group_2_pairwise": intra2_all_pairwise
        },
        "descriptive": {
            "inter_group_cosine": desc_stats_inter,
            "inter_group_std": desc_stats_inter_std,
            "intra_group_1": desc_stats_intra_1,
            "intra_group_2": desc_stats_intra_2,
            "intra_group_1_std": desc_stats_intra_1_std,
            "intra_group_2_std": desc_stats_intra_2_std,
            "intra_group_1_pairwise": desc_stats_intra_1_pairwise,
            "intra_group_2_pairwise": desc_stats_intra_2_pairwise
        },
        "statistics": inf_stats
    }
    
    return results_summary

print("Cosine Similarity functions loaded successfully")