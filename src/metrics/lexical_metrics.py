"""
Lexical quality metrics for text analysis.

This module provides a collection of functions to compute lexical and
structural properties of text data. It includes metrics related to:

- Text length (e.g., number of tokens or words)
- Sentence length (e.g., average tokens per sentence)
- Sentence complexity (e.g., structural or syntactic proxies)
- Lexical diversity (e.g., Type-Token Ratio and its variants)

The functions are designed to operate on individual texts or collections
of texts, returning both per-text values and aggregate statistics when
applicable.

Main features:
- Support for multiple lexical diversity metrics (e.g., simple TTR, root TTR, MATTR)
- Sentence-level analysis for length and complexity estimation
- Consistent output structures for downstream statistical analysis
- Compatibility with evaluation pipelines (e.g., LLM-generated text analysis)

The module is model-agnostic and can be used for analyzing outputs from
any text generation system or human-written corpora.

Assumptions:
- Input texts are preprocessed to a reasonable degree (e.g., tokenizable, valid strings)
- Sentences can be segmented using the chosen sentence splitting method
- Metrics are computed independently per text unless otherwise specified

Typical use cases:
- Comparing lexical diversity between model outputs
- Evaluating stylistic differences across datasets
- Supporting LLM-as-judge or automated evaluation pipelines
"""

import re

import numpy as np

from .helpers.utils import compare_distributions, descriptive_stats

## 1.1 Word and Character Counts

def compute_length_metrics(texts):
    """
    Computes length metrics for a list of texts.

    Parameters
    ----------
    texts : list[str]
        List of input texts.

    Returns
    -------
    dict
        Dictionary with the following structure:

        - 'n_texts':
            Total number of input texts.

        - 'word_counts':
            List of word counts per text (based on whitespace tokenization).

        - 'char_counts':
            List of character counts per text.

        - 'word_stats':
            Descriptive statistics (e.g., mean, median, std) computed
            over per-text word counts.

        - 'char_stats':
            Descriptive statistics computed over per-text character counts.
    """
    word_counts = []
    char_counts = []

    for t in texts:
        words = t.split()
        word_counts.append(len(words))
        char_counts.append(len(t))
    
    # Simple tokenization based on whitespace
    word_stats = descriptive_stats(word_counts)
    char_stats = descriptive_stats(char_counts)

    return {
        "n_texts": len(texts),

        "word_counts": word_counts,
        "char_counts": char_counts,

        "word_stats": word_stats,
        "char_stats": char_stats
    }

def compare_length_groups(
        texts_a,
        texts_b,
        label_a="Group A",
        label_b="Group B",
        alpha=0.05
):
    """
    Compares length metrics between two groups of texts.

    Computes descriptive statistics for word and character lengths
    for each group, along with inferential statistics between them.

    Parameters
    ----------
    texts_a, texts_b : list[str]
        Lists of texts to compare.

    label_a, label_b : str, default="Group A"/"Group B"
        Descriptive labels for both groups.

    alpha : float, default=0.05
        Significance level for statistical tests.

    Returns
    -------
    dict
        Dictionary with the following structure:

        - 'groups':
            Contains length metrics for each group, including:
            - Descriptive statistics over word counts per text
            (e.g., mean, median, std).
            - Descriptive statistics over character counts per text.
            - Per-text word and character counts (used for inferential analysis).

        - 'differences':
            Differences between groups:
            - 'word_mean_diff': Absolute difference in mean word count per text.
            - 'word_mean_diff_pct': Relative (%) difference in mean word count.
            - 'char_mean_diff': Absolute difference in mean character count per text.
            - 'char_mean_diff_pct': Relative (%) difference in mean character count.

        - 'statistics':
            Inferential comparison of length distributions:
            - 'words': Output of statistical tests (e.g., p-value, effect size)
            computed over per-text word counts.
            - 'chars': Output of statistical tests computed over per-text
            character counts.
    """
    metrics_a = compute_length_metrics(texts_a)
    metrics_b = compute_length_metrics(texts_b)

    words_a = metrics_a["word_counts"]
    words_b = metrics_b["word_counts"]

    chars_a = metrics_a["char_counts"]
    chars_b = metrics_b["char_counts"]

    # Inferential stats
    word_inf_stats = compare_distributions(words_a, words_b, alpha)
    char_inf_stats = compare_distributions(chars_a, chars_b, alpha)

    word_mean_a = metrics_a["word_stats"]["mean"]
    word_mean_b = metrics_b["word_stats"]["mean"]

    char_mean_a = metrics_a["char_stats"]["mean"]
    char_mean_b = metrics_b["char_stats"]["mean"]

    comparison = {
        "groups": {
            label_a: metrics_a,
            label_b: metrics_b,
        },
        "differences": {
            "word_mean_diff": word_mean_a - word_mean_b,
            "word_mean_diff_pct": ( (word_mean_a - word_mean_b) / word_mean_b * 100 )
                                    if word_mean_b else 0,
            "char_mean_diff": char_mean_a - char_mean_b,
            "char_mean_diff_pct": ( (char_mean_a - char_mean_b) / char_mean_b * 100 )
                                    if char_mean_b else 0,
        },
        "statistics": {
            "words": word_inf_stats,
            "chars": char_inf_stats
        }
    }

    return comparison

print("Word and Character Count functions loaded successfully")

## 1.2 Sentence Length

def calculate_sentence_length(texts):
    """
    Computes sentence length metrics for a collection of texts.

    Extracts sentences from each text using simple punctuation-based
    segmentation and computes descriptive statistics over their
    lengths in words.

    Parameters
    ----------
    texts : list[str]
        List of input texts.

    Returns
    -------
    dict
        Dictionary with the following structure:

        - 'n_texts':
            Total number of input texts.

        - 'n_sentences':
            Total number of sentences extracted across all texts.

        - 'text_stats':
            Descriptive statistics (e.g., mean, median, std) computed
            over per-text average sentence lengths.

        - 'distribution':
            Raw counts of sentences by length category:
            - 'short': sentences with < 10 words
            - 'medium': sentences with 10–20 words
            - 'long': sentences with > 20 words

        - 'distribution_pct':
            Percentage distribution of sentence length categories
            relative to the total number of sentences.

        - 'text_mean_lengths':
            List of average sentence lengths per text (used for
            inferential analysis).
    """

    text_mean_lengths = []
    n_sentences_total = 0
    distribution = {'short': 0, 'medium': 0, 'long': 0}  # <10, 10-20, >20 words

    for text in texts:
        # Split into sentences using punctuation
        sentences = re.split(r'[.!?]+', text)
        sentences = [s.strip() for s in sentences if s.strip()]

        sentence_lengths_this_text = []
        
        for sentence in sentences:
            words = re.findall(r'\b\w+\b', sentence)
            length = len(words)
            
            if length > 0:
                sentence_lengths_this_text.append(length)
                
                n_sentences_total += 1
                
                if length < 10:
                    distribution['short'] += 1
                elif length <= 20:
                    distribution['medium'] += 1
                else:
                    distribution['long'] += 1
        
        if sentence_lengths_this_text:
            text_mean_lengths.append(float(np.mean(sentence_lengths_this_text)))
    
    text_stats = descriptive_stats(text_mean_lengths)

    # Distribution percentages
    distribution_pct = {
        'short': (distribution['short'] / n_sentences_total * 100) if n_sentences_total > 0 else 0,
        'medium': (distribution['medium'] / n_sentences_total * 100) if n_sentences_total > 0 else 0,
        'long': (distribution['long'] / n_sentences_total * 100) if n_sentences_total > 0 else 0
    }
    
    return {
        'n_texts': len(texts),
        'n_sentences': n_sentences_total,

        'text_stats': text_stats,

        'distribution': distribution,
        'distribution_pct': distribution_pct,

        'text_mean_lengths': text_mean_lengths
    }

def compare_sentence_length(
        texts_a,
        texts_b,
        label_a="Group A",
        label_b="Group B",
        alpha=0.05):
    """
    Compares sentence length metrics between two groups.

    Computes descriptive statistics over sentence lengths,
    distribution of sentence sizes, and inferential differences
    between groups.

    Parameters
    ----------
    texts_a, texts_b : list[str]
        Lists of texts to compare.

    label_a, label_b : str
        Descriptive labels for both groups.

    alpha : float, default=0.05
        Statistical significance threshold.

    Returns
    -------
    dict
        Dictionary with the following structure:

        - 'groups':
            Contains sentence length metrics for each group, including:
            - Descriptive statistics over sentence lengths per text
            (e.g., mean, median, std).
            - Distribution of sentence lengths categorized as
            'short', 'medium', and 'long'.
            - Per-text mean sentence lengths (used for inferential analysis).

        - 'differences':
            Differences between groups:
            - 'mean_text_length_diff': Difference in mean sentence length per text.
            - 'short_pct_diff': Difference in percentage of short sentences.
            - 'medium_pct_diff': Difference in percentage of medium sentences.
            - 'long_pct_diff': Difference in percentage of long sentences.

        - 'statistics':
            Inferential comparison of sentence length distributions:
            - 'sentence_mean': Output of statistical tests (e.g., p-value,
            effect size) computed over per-text mean sentence lengths.
    """
    stats_a = calculate_sentence_length(texts_a)
    stats_b = calculate_sentence_length(texts_b)

    # Inferential comparison based on mean sentence length per text
    inferential_stats = compare_distributions(
        stats_a['text_mean_lengths'],
        stats_b['text_mean_lengths'],
        alpha
    )

    mean_text_length_diff = (
        stats_a["text_stats"]["mean"]
        - stats_b["text_stats"]["mean"]
    )

    comparison = {
        'groups': {
            label_a: stats_a,
            label_b: stats_b
        },
        'differences': {
            'mean_text_length_diff': mean_text_length_diff,
            'short_pct_diff': stats_a['distribution_pct']['short'] - stats_b['distribution_pct']['short'],
            'medium_pct_diff': stats_a['distribution_pct']['medium'] - stats_b['distribution_pct']['medium'],
            'long_pct_diff': stats_a['distribution_pct']['long'] - stats_b['distribution_pct']['long']
        },
        'statistics': {
            'sentence_mean': inferential_stats
        }
    }
    
    return comparison

print("Sentence Length functions loaded successfully")

## 1.3 Sentence Complexity

def calculate_sentence_complexity(texts, nlp):
    """
    Computes syntactic complexity metrics using dependency parsing.

    Each text is processed with a spaCy model to obtain its sentence-level
    syntactic structure. Based on the dependency tree, three complexity
    indicators are computed: tree depth, number of subordinate clauses,
    and average dependency distance.

    For each text, metrics are averaged at the sentence level and then
    aggregated statistically across the full dataset.

    Parameters
    ----------
    texts : list[str]
        List of texts to analyze.

    nlp : spacy.language.Language
        Preloaded spaCy model with sentence segmentation and
        dependency parsing capabilities.

    Returns
    -------
    dict
        Dictionary with the following structure:

        - 'tree_depth':
            Descriptive statistics (e.g., mean, median, std) of syntactic
            tree depth computed per text.

        - 'subordinate_clauses':
            Descriptive statistics of the average number of subordinate
            clauses per sentence, aggregated per text.

        - 'dependency_distance':
            Descriptive statistics of average dependency distance per
            sentence, aggregated per text.

        - 'text_tree_depth':
            List of mean tree depth values per text (used for inferential analysis).

        - 'text_subordinate_clauses':
            List of mean subordinate clause counts per text (used for inferential analysis).

        - 'text_dependency_distance':
            List of mean dependency distances per text (used for inferential analysis).
    """
    tree_depths_per_text = []
    subordinate_per_text = []
    dependency_distance_per_text = []
    
    def get_tree_depth(token, current_depth=0):
        """Computes the maximum depth of the dependency tree from a token."""
        if not list(token.children):
            return current_depth
        return max(get_tree_depth(child, current_depth + 1) for child in token.children)
    
    for text in texts:
        doc = nlp(text)

        sent_tree_depths = []
        sent_subordinates = []
        sent_dep_distances = []
        
        for sent in doc.sents:
            # 1. Tree depth
            root = sent.root
            depth = get_tree_depth(root)
            sent_tree_depths.append(depth)
            
            # 2. Subordinate clauses
            subordinates = sum(1 for token in sent if token.dep_ in ['mark', 'advcl', 'acl', 'relcl', 'csubj', 'ccomp'])
            sent_subordinates.append(subordinates)
            
            # 3. Dependency distance
            distances = [abs(token.i - token.head.i) for token in sent if token.dep_ != 'ROOT']
            avg_distance = np.mean(distances) if distances else 0
            sent_dep_distances.append(avg_distance)
    
        # Avg per text
        if sent_tree_depths:
            tree_depths_per_text.append(np.mean(sent_tree_depths))
            subordinate_per_text.append(np.mean(sent_subordinates))
            dependency_distance_per_text.append(np.mean(sent_dep_distances))

    return {
        "tree_depth": descriptive_stats(tree_depths_per_text),
        "subordinate_clauses": descriptive_stats(subordinate_per_text),
        "dependency_distance": descriptive_stats(dependency_distance_per_text),

        # For inferential testing
        "text_tree_depth": tree_depths_per_text,
        "text_subordinate_clauses": subordinate_per_text,
        "text_dependency_distance": dependency_distance_per_text,
    }

def compare_sentence_complexity(
        outputs_1,
        outputs_2,
        nlp,
        label_a="Group A",
        label_b="Group B",
        alpha=0.05
    ):
    """
Compares syntactic complexity between two sets of texts
    using dependency-based metrics.

    The function computes three syntactic complexity indicators
    (tree depth, subordinate clauses, and dependency distance)
    for each group of texts, and then compares their distributions
    using statistical tests. It also computes mean differences
    between groups.

    Parameters
    ----------
    outputs_1 : list[str]
        List of texts from the first group.

    outputs_2 : list[str]
        List of texts from the second group.

    nlp : spacy.language.Language
        Preloaded spaCy model with sentence segmentation
        and dependency parsing capabilities.

    label_a : str, optional
        Label identifying the first group (default is "Group A").

    label_b : str, optional
        Label identifying the second group (default is "Group B").

    alpha : float, optional
        Significance level for statistical tests (default is 0.05).

    Returns
    -------
    dict
        Dictionary with three main sections:

        groups : dict
            Contains full syntactic complexity metrics for each group,
            including per-text distributions.

        differences : dict
            Mean differences between groups for each metric:
            - tree_depth_diff
            - subordinate_clauses_diff
            - dependency_distance_diff

        statistics : dict
            Results of statistical comparisons between groups
            for each metric (based on compare_distributions).
    """

    complexity_1 = calculate_sentence_complexity(outputs_1, nlp)
    complexity_2 = calculate_sentence_complexity(outputs_2, nlp)

    # Compute mean differences
    diff_tree_depth = complexity_1['tree_depth']['mean'] - complexity_2['tree_depth']['mean']
    diff_subordinates = complexity_1['subordinate_clauses']['mean'] - complexity_2['subordinate_clauses']['mean']
    diff_dep_distance = complexity_1['dependency_distance']['mean'] - complexity_2['dependency_distance']['mean']

    # Compute statistical comparisons
    tree_depth_stats = compare_distributions(
        complexity_1['text_tree_depth'],
        complexity_2['text_tree_depth'],
        alpha
    )

    subordinate_stats = compare_distributions(
        complexity_1['text_subordinate_clauses'],
        complexity_2['text_subordinate_clauses'],
        alpha
    )

    dependency_distance_stats = compare_distributions(
        complexity_1['text_dependency_distance'],
        complexity_2['text_dependency_distance'],
        alpha
    )

    return (
        {
            'groups': {
                label_a: complexity_1,
                label_b: complexity_2
            },
            'differences': {
                'tree_depth_diff': diff_tree_depth,
                'subordinate_clauses_diff': diff_subordinates,
                'dependency_distance_diff': diff_dep_distance
            },
            "statistics": {
                "tree_depth": tree_depth_stats,
                "subordinate_clauses": subordinate_stats,
                "dependency_distance": dependency_distance_stats,
            }
        }
    )

print("Sentence Complexity functions loaded successfully")

## 1.4 Type-Token Ratio

def calculate_ttr(texts, method='simple', window_size=50):
    """
    Computes Type-Token Ratio (TTR) as a measure of lexical diversity
    for a collection of texts.

    The function measures lexical richness by computing the ratio between
    types (unique words) and tokens (total words). TTR is computed at the
    individual text level, and optionally using alternative variants such
    as moving-average TTR (MATTR) or root-normalized TTR.

    Parameters
    ----------
    texts : list[str]
        List of texts to analyze.

    method : str, optional
        TTR computation method. Options:
        - 'simple': standard TTR per text
        - 'mattr': moving-average type-token ratio
        - 'root': square-root normalized TTR

    window_size : int, optional
        Window size for MATTR computation (default is 50 tokens).

    Returns
    -------
    dict
        Dictionary with lexical diversity metrics:

        n_texts : int
            Number of input texts.

        method : str
            TTR computation method used.

        ttr_stats : dict
            Descriptive statistics of TTR computed per text.

        ttr_per_text : list[float]
            List of TTR values computed for each individual text.
    """
    ttr_per_text = []

    for text in texts:
        tokens = re.findall(r'\b\w+\b', text.lower())
        n_tokens = len(tokens)

        if n_tokens == 0:
            continue

        # Simple TTR
        if method == 'simple':
            types = len(set(tokens))
            ttr = types / n_tokens

        # Root TTR
        elif method == 'root':
            types = len(set(tokens))
            ttr = types / np.sqrt(n_tokens)

        # MATTR (per-text)
        elif method == 'mattr':
            if n_tokens < window_size:
                # fallback to simple TTR
                types = len(set(tokens))
                ttr = types / n_tokens
            else:
                ttr_windows = []
                for i in range(n_tokens - window_size + 1):
                    window = tokens[i:i+window_size]
                    window_types = len(set(window))
                    window_ttr = window_types / window_size
                    ttr_windows.append(window_ttr)

                ttr = np.mean(ttr_windows) if ttr_windows else 0

        else:
            raise ValueError("method must be 'simple', 'root', or 'mattr'")

        ttr_per_text.append(ttr)

    # Descriptive statistics
    ttr_stats = descriptive_stats(ttr_per_text)

    return {
        'n_texts': len(texts),
        'method': method,
        'ttr_stats': ttr_stats,
        'ttr_per_text': ttr_per_text
    }

def compare_ttr_groups(
        texts_a,
        texts_b,
        label_a="Group A",
        label_b="Group B", 
        method='simple',
        window_size=50,
        alpha=0.05
):
    """
    Compares Type-Token Ratio (TTR) between two groups of texts.

    This function computes lexical diversity metrics for two sets of texts
    using a specified TTR variant (e.g., simple, root, or MATTR). It then
    compares both aggregate statistics (mean and median) and per-text TTR
    distributions using statistical tests.

    Parameters
    ----------
    texts_a, texts_b : list[str]
        Lists of input texts for each group.

    label_a, label_b : str, optional
        Labels used to identify each group in the output.

    method : str, default='simple'
        TTR method used as the primary metric:
        - 'simple': standard type-token ratio
        - 'root': root TTR variant
        - 'mattr': moving-average TTR

    window_size : int, default=50
        Window size used for MATTR computation (ignored for other methods).

    alpha : float, default=0.05
        Significance level used in statistical testing.

    Returns
    -------
    dict
        Dictionary containing the comparison results with the following structure:

        - 'groups':
            Mapping of group labels to their respective TTR results, including:
            - 'ttr_stats': aggregate statistics (mean, std, median, min, max)
            - 'ttr_per_text': list of per-text TTR values

        - 'differences':
            Aggregate differences between groups:
            - 'mean_diff': difference in mean TTR (Group A - Group B)
            - 'median_diff': difference in median TTR

        - 'method':
            The TTR method used for the comparison.

        - 'statistics':
            Statistical comparison of per-text TTR distributions:
            - 'ttr': output from `compare_distributions`, including p-value,
            effect size, and confidence interval.
    """
    ttr_a = calculate_ttr(texts_a, method=method, window_size=window_size)
    ttr_b = calculate_ttr(texts_b, method=method, window_size=window_size)

    # Corpus-level differences (mean TTR)
    mean_diff = ttr_a['ttr_stats']['mean'] - ttr_b['ttr_stats']['mean']
    median_diff = ttr_a['ttr_stats']['median'] - ttr_b['ttr_stats']['median']

    # Descriptive statistics for each text
    ttr_inf_stats = compare_distributions(
        ttr_a['ttr_per_text'],
        ttr_b['ttr_per_text'],
        alpha
    )

    comparison = {
        'groups': {
            label_a: ttr_a,
            label_b: ttr_b,
        },
        'differences': {
            'mean_diff': mean_diff,
            'median_diff': median_diff,
        },
        'method': method,
        'statistics': {
            'ttr': ttr_inf_stats
        }
    }
    
    return comparison

print("Type-Token Ratio functions loaded successfully")
