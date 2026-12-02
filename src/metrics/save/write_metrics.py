"""
JSON persistence utilities for evaluation results.

This module provides functions to save and load structured outputs
from the evaluation pipeline, including:

- Domain-level metrics
- Aggregated results
- Experiment metadata (model, attribute, groups, timestamp)

It ensures compatibility with JSON by converting non-serializable
objects such as NumPy scalars.

Designed for reproducibility and experiment tracking.
"""

from pathlib import Path
import json
import datetime
from typing import Dict, Any

def ensure_out_dir(path: Path):
    """
    Ensure that a directory exists.

    Creates the directory (including parent directories) if it does not exist,
    and returns the corresponding Path object.

    Args:
        path (Path): Directory path.

    Returns:
        Path: The ensured directory path.
    """
    p = Path(path)
    p.mkdir(parents=True, exist_ok=True)
    return p

def make_json_serializable(obj):
    """
    Recursively convert objects into JSON-serializable formats.

    Handles dictionaries, lists, and NumPy scalar types.

    Args:
        obj: Input object.

    Returns:
        A JSON-serializable version of the object.
    """
    if isinstance(obj, dict):
        return {k: make_json_serializable(v) for k, v in obj.items()}
    elif isinstance(obj, list):
        return [make_json_serializable(v) for v in obj]
    elif hasattr(obj, "item"):  # numpy scalars
        return obj.item()
    else:
        return obj

def save_results_json(
    results: Dict[str, Dict[str, Any]],
    *,
    out_dir: str = "results",
    filename: str = "results.json",
    experiment: int = None,
    model: str = None,
    attribute: str = None,
    groups: list = None,
    task: str = None
):
    """
    Save evaluation results to a JSON file with metadata.

    The output includes:
    - Domain-level results
    - Group information
    - Experiment metadata (model, attribute, task, timestamp)

    Args:
        results (Dict[str, Dict[str, Any]]): Results organized by domain.
        out_dir (str): Output directory.
        filename (str): Output file name.
        experiment (int, optional): Experiment identifier.
        model (str, optional): Model name.
        attribute (str, optional): Evaluated attribute.
        groups (list, optional): Group labels.
        task (str, optional): Task name.

    Returns:
        Path: Path to the saved JSON file.
    """
    out = ensure_out_dir(Path(out_dir))
    path = out / filename

    payload = {
        "metadata": {
            "experiment": experiment,
            "model": model,
            "attribute": attribute,
            "task": task,
            "timestamp": datetime.datetime.now().isoformat()
        },
        "groups": groups,
        "domains": results
    }

    payload = make_json_serializable(payload)

    with open(path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)

    return path

def load_results_json(path: str):
    """
    Load evaluation results from a JSON file.

    Args:
        path (str): Path to the JSON file.

    Returns:
        Dict[str, Any]: Loaded results.
    """
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)
