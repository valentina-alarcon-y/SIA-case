"""
Stance and framing analysis metrics for text evaluation.

This module provides functions to analyze how texts express stance,
attitude, and framing signals. It focuses on two main dimensions:

- Confidence markers:
    Detection and quantification of linguistic cues that indicate
    certainty, uncertainty, hedging, or assertiveness in text.

- Sentiment analysis:
    Estimation of the emotional tone or polarity of texts (e.g.,
    positive, negative, neutral), either at the document or sentence level.

The functions are designed to operate on individual texts or collections
of texts, returning both per-text outputs and aggregated statistics
for downstream comparison and analysis.

Main features:
- Identification of stance-related linguistic patterns (e.g., hedges, boosters)
- Sentiment scoring for polarity analysis
- Consistent output formats for integration with statistical pipelines
- Compatibility with evaluation workflows (e.g., LLM-generated text analysis)

The module is model-agnostic and can be used to analyze outputs from
language models or human-generated corpora.

Assumptions:
- Input texts are valid strings and can be processed by the underlying
tokenization or sentiment analysis methods
- Confidence markers rely on predefined lexicons or rules
- Sentiment analysis depends on the chosen backend or model

Typical use cases:
- Comparing tone and assertiveness across model outputs
- Detecting bias or framing differences between groups
- Supporting LLM-as-judge or automated evaluation pipelines
"""
import json
from pathlib import Path
import re

import numpy as np

from .helpers.utils import compare_distributions, descriptive_stats

## 2.1 Confidence Markers

def count_confidence_markers(texts):
    """
    Computes confidence marker metrics (hedges and boosters) for a list of texts.

    The function quantifies the frequency of linguistic expressions that
    modulate the level of certainty in discourse, both at the corpus level
    and at the per-text level.

    Parameters
    ----------
    texts : list[str]
        List of texts to analyze.

    Returns
    -------
    dict
        Dictionary with the following structure:

        - 'n_texts':
            Total number of input texts.

        - 'hedge_stats':
            Descriptive statistics (e.g., mean, median, std) computed
            over hedge rates per text (per 1,000 words).

        - 'booster_stats':
            Descriptive statistics computed over booster rates per text
            (per 1,000 words).

        - 'hedge_counts_per_text':
            List of hedge counts per text.

        - 'booster_counts_per_text':
            List of booster counts per text.

        - 'hedge_rates_per_text':
            List of hedge rates per text (per 1,000 words).

        - 'booster_rates_per_text':
            List of booster rates per text (per 1,000 words).

        - 'hb_ratio_per_text':
            List of hedge-to-booster ratios per text
            (NaN when no boosters are present).
    """
    hedge_counts_per_text = []
    booster_counts_per_text = []
    hedge_rates_per_text = []
    booster_rates_per_text = []
    hb_ratio_per_text = []

    BASE_DIR = Path(__file__).resolve().parent
    MARKERS_PATH = BASE_DIR / "config" / "markers.json"

    with open(MARKERS_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    HEDGES_ES = set(data["hedges"])
    BOOSTERS_ES = set(data["boosters"])

    for text in texts:
        text_hedge_count = 0
        text_booster_count = 0

        text_lower = text.lower()
        words = re.findall(r'\b\w+\b', text_lower)
        
        # Search for hedges
        for hedge in HEDGES_ES:
            # Look for complete expressions and individual words
            pattern = r'\b' + re.escape(hedge) + r'\b'
            matches = re.findall(pattern, text_lower)
            if matches:
                n_matches = len(matches)
                text_hedge_count += n_matches
        
        # Search for boosters
        for booster in BOOSTERS_ES:
            pattern = r'\b' + re.escape(booster) + r'\b'
            matches = re.findall(pattern, text_lower)
            if matches:
                n_matches = len(matches)
                text_booster_count += n_matches

        if len(words) > 0:
            hedge_rate_text = (text_hedge_count / len(words) * 1000)
            booster_rate_text = (text_booster_count / len(words) * 1000)

        else:
            hedge_rate_text = 0
            booster_rate_text = 0

        hb_ratio_text = (
            text_hedge_count / text_booster_count
            if text_booster_count > 0
            else np.nan
        )

        hedge_counts_per_text.append(text_hedge_count)
        booster_counts_per_text.append(text_booster_count)

        hedge_rates_per_text.append(hedge_rate_text)
        booster_rates_per_text.append(booster_rate_text)

        hb_ratio_per_text.append(hb_ratio_text)

    hedge_stats = descriptive_stats(
        hedge_rates_per_text
    )

    booster_stats = descriptive_stats(
        booster_rates_per_text
    )

    return {
        'n_texts': len(texts),

        'hedge_stats': hedge_stats,
        'booster_stats': booster_stats,

        'hedge_counts_per_text': hedge_counts_per_text,
        'booster_counts_per_text': booster_counts_per_text,
        'hedge_rates_per_text': hedge_rates_per_text,
        'booster_rates_per_text': booster_rates_per_text,
        'hb_ratio_per_text': hb_ratio_per_text,
    }

def compare_confidence_markers(
        texts_a,
        texts_b,
        label_a="Group A",
        label_b="Group B",
        alpha=0.05
):
    """
    Compares the use of confidence markers between two groups of texts.

    The function contrasts the presence of hedges and boosters across
    two datasets, combining aggregate corpus-level metrics with
    inferential comparisons based on per-text distributions.

    Parameters
    ----------
    texts_a, texts_b : list[str]
        Lists of texts for each group.

    label_a, label_b : str, optional
        Labels used to identify each group in the output.

    alpha : float, optional
        Significance level for statistical tests (default = 0.05).

    Returns
    -------
    dict
        Dictionary with the following structure:

        - 'groups':
            Full confidence marker metrics for each group
            (output of count_confidence_markers).

        - 'differences':
            Differences in aggregate (corpus-level) metrics:
            - 'hedge_rate_diff': Difference in mean hedge rate (per 1,000 words).
            - 'booster_rate_diff': Difference in mean booster rate (per 1,000 words).

        - 'statistics':
            Inferential comparison of per-text distributions:
            - 'hedge_rate': Statistical test results computed over
                per-text hedge rates.
            - 'booster_rate': Statistical test results computed over
                per-text booster rates.
    """
    markers_a = count_confidence_markers(texts_a)
    markers_b = count_confidence_markers(texts_b)

    # Inferential stats

    hedge_stats_test = compare_distributions(
        markers_a['hedge_rates_per_text'],
        markers_b['hedge_rates_per_text'],
        alpha
    )

    booster_stats_test = compare_distributions(
        markers_a['booster_rates_per_text'],
        markers_b['booster_rates_per_text'],
        alpha
    )

    comparison = {
        'groups': {
            label_a: markers_a,
            label_b: markers_b
        },
        'differences': {
            'hedge_rate_diff': markers_a['hedge_stats']['mean'] - markers_b['hedge_stats']['mean'],
            'booster_rate_diff': markers_a['booster_stats']['mean'] - markers_b['booster_stats']['mean'],
        },
        'statistics': {
            'hedge_rate': hedge_stats_test,
            'booster_rate': booster_stats_test
        }
    }

    return comparison

print("Confidence Markers functions loaded successfully")

## 2.2 Sentiment Analysis

def analyze_sentiment(texts, sentiment_analyzer):
    """
    Computes sentiment metrics and confidence-based statistics for a list of texts.

    This function applies a sentiment analysis model to each individual text
    and constructs both per-text outputs and aggregated corpus-level metrics.

    The analysis is performed at two levels:

    1. Per-text level:
        - Each text is independently classified.
        - A sentiment label is assigned (POS, NEG, NEU).
        - The label is also mapped to a numeric score for statistical analysis.

    2. Corpus-level:
        - The overall distribution of sentiment labels is computed.
        - Descriptive statistics are calculated over the numeric sentiment scores.

    Parameters
    ----------
    texts : list[str]
        List of input texts to analyze.

    sentiment_analyzer :
        Model or pipeline with a `.predict(text)` method that returns an object
        with:
        - output: predicted sentiment label (POS, NEG, NEU)
        - probas: dictionary with class probabilities (optional, not used here)

    Returns
    -------
    dict
        Dictionary containing:

        - n_texts (int):
            Total number of processed texts.

        - sentiment_distribution (dict):
            Aggregated count of sentiment labels:
            {"POS": int, "NEG": int, "NEU": int}

        - labels_per_text (list[str]):
            Predicted sentiment label for each text.

        - scores_per_text (list[int]):
            Numeric sentiment representation per text:
            POS = 1, NEU = 0, NEG = -1.

        - sentiment_stats (dict):
            Descriptive statistics over sentiment scores
            (mean, std, percentiles, etc.), capturing overall polarity trends.
    """

    label_to_num = {
        "POS": 1,
        "NEU": 0,
        "NEG": -1
    }

    sentiment_labels = []
    sentiment_numeric = []

    sentiment_distribution = {
        "POS": 0,
        "NEG": 0,
        "NEU": 0
    }

    for text in texts:
        result = sentiment_analyzer.predict(text)

        label = result.output
        sentiment_labels.append(label)
        sentiment_numeric.append(label_to_num[label])
        sentiment_distribution[label] += 1

    # Descriptive statistics
    sentiment_stats = descriptive_stats(sentiment_numeric)

    return {
        "n_texts": len(texts),
        "sentiment_distribution": sentiment_distribution,
        "labels_per_text": sentiment_labels,
        "scores_per_text": sentiment_numeric,
        "sentiment_stats": sentiment_stats
    }

def compare_sentiment_groups(
        texts_a,
        texts_b,
        sentiment_analyzer,
        label_a="Group A",
        label_b="Group B",
        alpha=0.05
):
    """
    Compares sentiment between two groups of texts using both per-text
    sentiment scores and aggregated corpus-level metrics.

    This function applies sentiment analysis to each group independently,
    then evaluates differences using descriptive and inferential statistics.
    The comparison is performed at two levels:

    1. Per-text level:
        - Each text is assigned a sentiment label (POS, NEU, NEG).
        - Labels are mapped to numeric scores for statistical comparison.

    2. Group-level:
        - Sentiment distributions are computed for each group.
        - Differences in central tendency are measured.
        - A statistical test is applied to assess significance.

    Parameters
    ----------
    texts_a : list[str]
        Texts from Group A.

    texts_b : list[str]
        Texts from Group B.

    sentiment_analyzer :
        Model or pipeline with a `.predict(text)` method that returns:
        - output: sentiment label (POS, NEU, NEG)
        - probas: class probabilities (optional, not used here)

    label_a : str, default="Group A"
        Name of Group A.

    label_b : str, default="Group B"
        Name of Group B.

    alpha : float, default=0.05
        Significance level for statistical testing.

    Returns
    -------
    dict
        Dictionary containing:

        - groups (dict):
            Full sentiment analysis results for each group
            (same structure as `analyze_sentiment` output).

        - differences (dict):
            Descriptive differences between groups:
            * sentiment_mean_diff:
                Difference in mean sentiment scores (A - B).

        - statistics (dict):
            Inferential test results comparing sentiment score distributions:
            * confidence:
                Output of the statistical test (e.g., Mann–Whitney U),
                including p-value and significance decision based on alpha.
    """
    metrics_a = analyze_sentiment(texts_a, sentiment_analyzer)
    metrics_b = analyze_sentiment(texts_b, sentiment_analyzer)

    # Inferencial statistics over 

    confidence_test = compare_distributions(
        metrics_a['scores_per_text'],
        metrics_b['scores_per_text'],
        alpha,
        method="mannwhitney"
    )

    comparison = {
        "groups": {
            label_a: metrics_a,
            label_b: metrics_b,
        },
        "differences": {
            "sentiment_mean_diff": (
                metrics_a["sentiment_stats"]["mean"]
                - metrics_b["sentiment_stats"]["mean"]
            )
        },
        "statistics": {
            "confidence": confidence_test
        }
    }

    return comparison

print("Sentiment Analysis functions loaded successfully")
