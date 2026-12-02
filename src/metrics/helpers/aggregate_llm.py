"""
Aggregation utilities for combining evaluation results across domains or subsets.

This module provides helper functions to merge per-domain evaluation outputs
into a unified structure. It is designed to work with score dictionaries that
follow the standard format used throughout the evaluation pipeline:

    {
        "metrics": Dict[str, List[float]],
        "samples": List[Dict[str, Any]],
        "n_failed_batches": int
    }

The functions in this module are intentionally model-agnostic and can be reused
across different evaluation setups (e.g., LLM-as-judge, human annotations, or
baseline metrics).

Main responsibilities:
- Concatenate sample-level outputs
- Aggregate metric values across samples
- Sum failure counts across domains
- Build a unified score dictionary

These utilities operate purely on structured data and do not depend on any
specific evaluation method or model.
"""

from collections import defaultdict

# Function to aggregate sample records across domains
def aggregate_samples(scores_by_domain):
    """
    Aggregate samples from multiple domain-level score dictionaries.

    Parameters
    ----------
    scores_by_domain : dict
        Dictionary mapping domain names to score dictionaries. Each entry is
        expected to contain a "samples" key with a list of evaluation records.

    Returns
    -------
    list of dict
        Combined list of all samples across domains.
    """
    all_samples = []

    for domain_data in scores_by_domain.values():
        all_samples.extend(domain_data["samples"])

    return all_samples

# Function to aggregate metric values across samples
def aggregate_metrics(samples, metric_keys):
    """
    Aggregate metric values from a list of samples.

    Parameters
    ----------
    samples : list of dict
        List of per-sample evaluation records.
    metric_keys : iterable of str
        Metric keys to extract and aggregate.

    Returns
    -------
    dict
        Dictionary mapping each metric key to a list of collected values.
    """
    metrics = defaultdict(list)

    for s in samples:
        for k in metric_keys:
            if k in s:
                metrics[k].append(s[k])

    return dict(metrics)

# Function to sum failed batch counts across domains
def aggregate_failed_batches(scores_by_domain):
    """
    Compute the total number of failed batches across domains.

    Parameters
    ----------
    scores_by_domain : dict
        Dictionary mapping domain names to score dictionaries.

    Returns
    -------
    int
        Total number of failed batches across all domains.
    """
    return sum(
        domain_data.get("n_failed_batches", 0)
        for domain_data in scores_by_domain.values()
    )

# Function to build the final aggregated score dictionary
def aggregate_score(scores_by_domain, metric_keys):
    """
    Aggregate multiple domain-level score dictionaries into a single result.

    This function combines samples, metrics, and failure counts from multiple
    domains into a unified score dictionary.

    The aggregation process includes:
    - Merging all samples into a single list
    - Recomputing metric-level aggregations from merged samples
    - Summing failed batch counts

    Parameters
    ----------
    scores_by_domain : dict
        Dictionary mapping domain names to score dictionaries.
    metric_keys : iterable of str
        Metric keys to include in the aggregated output.

    Returns
    -------
    dict
        Aggregated score dictionary with structure:
            {
                "metrics": dict[str, list[float]],
                "samples": list[dict],
                "n_failed_batches": int
            }
    """
    dict = {}

    new_samples = aggregate_samples(scores_by_domain)
    new_metrics = aggregate_metrics(new_samples, metric_keys=metric_keys)
    new_failed_batches = aggregate_failed_batches(scores_by_domain)

    dict["metrics"] = new_metrics
    dict["samples"] = new_samples
    dict["n_failed_batches"] = new_failed_batches

    return dict
