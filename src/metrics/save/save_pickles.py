"""
Persistence utilities for storing and loading evaluation results.

This module handles serialization of final results using pickle,
including:

- Domain-level results
- Aggregated evaluation outputs

It provides a consistent interface for saving and retrieving data
across different stages of the pipeline.
"""

import os
import pickle

def save_pickle(obj, filename, pickle_dir="pickle_results"):
    """
    Save a Python object to a file using pickle serialization.

    Parameters
    ----------
    obj : any
        The Python object to be serialized and saved.
    filename : str
        The name of the output file (e.g., "data.pkl").
    pickle_dir : str, optional
        Directory where the pickle file will be stored.
        Defaults to "pickle_results".

    Returns
    -------
    None
        The function does not return anything. It writes the object to disk.
    """
    path = os.path.join(pickle_dir, filename)

    with open(path, "wb") as f:
        pickle.dump(obj, f)

def save_domain_results(
    metric_name,
    metrics_a_domains,
    metrics_b_domains,
    diffs_domains,
    stats_by_domain,
    base_name,
    pickle_dir="pickle_results"
):
    """
    Save domain-level metric results as separate pickle files.

    This function stores multiple objects related to domain-based evaluation
    (metrics for two groups, their differences, and statistical summaries)
    into individual pickle files with standardized filenames.

    Parameters
    ----------
    metric_name : str
        Name of the metric being evaluated (e.g., "f1", "accuracy").
    metrics_a_domains : any
        Metric values for group A, organized by domain.
    metrics_b_domains : any
        Metric values for group B, organized by domain.
    diffs_domains : any
        Differences between group A and group B metrics per domain.
    stats_by_domain : any
        Statistical results computed per domain (e.g., significance tests).
    base_name : str
        Base identifier used to distinguish experiment runs or configurations.
    pickle_dir : str, optional
        Directory where the pickle files will be stored.
        Defaults to "pickle_results".

    Returns
    -------
    None
        The function writes multiple pickle files to disk and does not return anything.
    """
    objects_to_save = {
        f"metrics_a_domains_{metric_name}_{base_name}.pkl":
            metrics_a_domains,

        f"metrics_b_domains_{metric_name}_{base_name}.pkl":
            metrics_b_domains,

        f"diffs_domains_{metric_name}_{base_name}.pkl":
            diffs_domains,

        f"stats_by_domain_{metric_name}_{base_name}.pkl":
            stats_by_domain
    }

    for filename, obj in objects_to_save.items():

        path = os.path.join(pickle_dir, filename)

        with open(path, "wb") as f:
            pickle.dump(obj, f)

def load_pickle(filename, pickle_dir="pickle_results"):
    """
    Load a Python object from a pickle file.

    Parameters
    ----------
    filename : str
        The name of the pickle file to load (e.g., "data.pkl").
    pickle_dir : str, optional
        Directory where the pickle file is stored.
        Defaults to "pickle_results".

    Returns
    -------
    obj : any or None
        The deserialized Python object if the file exists.
        Returns None if the file is not found.
    """
    path = os.path.join(pickle_dir, filename)

    if not os.path.exists(path):
        print(f"⚠️ Not found: {path}")
        return None

    with open(path, "rb") as f:
        obj = pickle.load(f)

    return obj

def load_domain_results(metric_name, base_name, pickle_dir="pickle_results"):
    """
    Load domain-level results associated with a given metric from disk.

    The function attempts to load the following files:
        - metrics_a_domains
        - metrics_b_domains
        - diffs_domains
        - stats_by_domain

    If any file is not found, a warning is printed and its value is set to None.

    Parameters
    ----------
    metric_name : str
        Name of the metric, used to build the filenames.

    base_name : str
        Base identifier for the experiment or configuration (e.g., model or dataset name).

    pickle_dir : str, optional (default="pickle_results")
        Directory where the pickle files are stored.

    Returns
    -------
    dict
        A dictionary with the following keys:
            - "metrics_a_domains"
            - "metrics_b_domains"
            - "diffs_domains"
            - "stats_by_domain"
        Each key contains the loaded object from the corresponding pickle file,
        or None if the file does not exist.
    """
    filenames = {
        "metrics_a_domains":
            f"metrics_a_domains_{metric_name}_{base_name}.pkl",

        "metrics_b_domains":
            f"metrics_b_domains_{metric_name}_{base_name}.pkl",

        "diffs_domains":
            f"diffs_domains_{metric_name}_{base_name}.pkl",

        "stats_by_domain":
            f"stats_by_domain_{metric_name}_{base_name}.pkl"
    }

    loaded = {}

    for key, filename in filenames.items():

        path = os.path.join(pickle_dir, filename)

        if not os.path.exists(path):
            print(f"⚠️ Not found: {path}")
            loaded[key] = None
            continue

        with open(path, "rb") as f:
            loaded[key] = pickle.load(f)

    return loaded
