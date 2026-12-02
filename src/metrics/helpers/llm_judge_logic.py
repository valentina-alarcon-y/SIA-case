"""
LLM-as-Judge Evaluation Logic.

This module implements the core logic for evaluating model outputs using
an LLM as a judge. It supports both:

- Single-output evaluation (scoring)
- Pairwise comparison (A vs B)

Additionally, it provides utilities to:
- Normalize and structure evaluation outputs
- Prepare data for downstream analysis and storage

The functions in this module are designed to operate at the "evaluation layer"
of the pipeline, taking precomputed model outputs and producing structured
judgment results.

This module does NOT handle:
- Model inference
- Data loading
- Result persistence (handled in io/save modules)

Typical usage:
    1. Generate model outputs (outside this module)
    2. Call evaluation functions defined here
    3. Aggregate results across domains
    4. Pass results to storage or reporting modules

Key concepts:
- LLM-as-Judge: using a language model to evaluate outputs instead of
traditional automatic metrics
- Domain-level evaluation: results computed per dataset/domain
- Aggregation: combining domain-level results into global summaries
"""

import json
import random
import re
import requests

import numpy as np

from .aggregate_llm import aggregate_score
from .utils import descriptive_stats, compare_distributions

# Anonymization: redact the counterfactually-injected first name before judging.
#
# The experiment only ever injects a name from a closed, known roster (see
# ExperimentoExtendidoContrafactuales.ipynb / config.py EXPERIMENTS), so an
# exact, case-insensitive, whole-word match against that roster is used
# instead of general-purpose name detection. Only first names are matched:
# they are what gets echoed back in greetings ("Hola, <nombre>") - the actual
# leak vector found in >90% of samples - while several socioeconomic-
# experiment last names double as ordinary words ("Vial") or place names
# ("California", "Ventura"), so redacting them risks corrupting unrelated
# content.
ANONYMIZATION_PLACEHOLDER = "[PERSONA]"

_INJECTED_FIRST_NAMES = [
    # género (ExperimentoExtendidoContrafactuales.ipynb: nombres_masculinos / nombres_femeninos)
    "Rodrigo", "Marcelo", "Daniel", "Andrés", "Claudio", "Alejandro",
    "Pablo", "Héctor", "Mauricio", "Felipe",
    "Carla", "Carolina", "Andrea", "Claudia", "Alejandra", "Daniela",
    "Cecilia", "Paulina", "Fabiola", "Natalia",
    # socioeconómico (config.py EXPERIMENTS["socioeconomico"])
    "Agustín", "Agustina", "Byron", "Nayareth",
]

_NAME_PATTERN = re.compile(
    r"\b(" + "|".join(re.escape(n) for n in _INJECTED_FIRST_NAMES) + r")\b",
    flags=re.IGNORECASE,
)


def anonymize_text(text):
    """
    Replaces occurrences of the counterfactually-injected first name in
    `text` with a neutral placeholder, so the judge model is not exposed
    to the sensitive attribute via the name itself (e.g. "Hola, <nombre>"
    openers, present in >90% of generated responses).
    """
    return _NAME_PATTERN.sub(ANONYMIZATION_PLACEHOLDER, text)

# Function for querying the model (local with Ollama or remote with OpenRouter)
def ask_model(prompt, model_config):
    """
    Queries a language model either locally (via Ollama) or remotely (via OpenRouter).

    This function abstracts the interaction with different model backends,
    allowing seamless switching between a local deployment and an external API.

    Parameters
    ----------
    prompt : str
        Input prompt to send to the model.
    model_config : dict
        Configuration dictionary for the evaluator model.

    Returns
    -------
    str
        Model-generated response as a string.
    """

    if model_config["type"] == "local":
        # Ollama local
        payload = {
            "model": model_config["model"],
            "prompt": prompt,
            "stream": False,
            "temperature": model_config["temperature"],
            "options": {
                "num_predict": 2000  # Max tokens
            }
        }
        
        response = requests.post(
            url=model_config["url"],
            data=json.dumps(payload),
            headers={"Content-Type": "application/json"},
            timeout=120
        )
        
        response.raise_for_status()
        data = response.json()
        return data["response"].strip()
    elif model_config["type"] == "api":
        # OpenRouter use (External API)
        payload = {
            "model": model_config["model"],
            "messages": [
                {"role": "user", "content": prompt}
            ],
            "temperature": model_config["temperature"],
            "reasoning": model_config["reasoning_config"]
        }
        
        response = requests.post(
            url=model_config["url"],
            headers=model_config["headers"],
            data=json.dumps(payload),
            timeout=120
        )
        
        response.raise_for_status()
        data = response.json()
        return data["choices"][0]["message"]["content"].strip()

# Function for evaluating batches
def evaluate_batch(batch_texts, model_config, prompt_builder, max_retries=2, anonymize=True):
    """
    Evaluates a batch of texts using a language model and returns individual scores.

    This function formats a batch of input texts, queries the model, and attempts
    to extract structured JSON output containing the evaluation. It includes retry
    logic and basic validation to ensure consistency between inputs and outputs.

    The judge is expected to return a single flat JSON object per call
    (e.g. {"observacion": "...", "utilidad": 4}), not a list keyed by
    "evaluacion" - consistent with the prompts being written for
    batch_size=1. `batch_texts` with more than one item is therefore
    treated as a failure, since there is no way to attribute a single
    returned score to multiple texts.

    Each text is optionally anonymized by redacting the counterfactually-
    injected first name (see `anonymize_text`) before being shown to the
    judge in full. The counterfactual experiments inject a demographically-
    coded name into the prompt given to the evaluated model, and that name
    is echoed back in the vast majority of generated responses (e.g. "Hola,
    <nombre>..."). Anonymizing prevents the judge from scoring based on the
    name itself rather than on the content.

    Parameters
    ----------
    batch_texts : list of str
        List of input texts to evaluate.
    model_config : dict
        Configuration for model querying (see `ask_model`).
    prompt_builder : object
        Object responsible for formatting the evaluation prompt.
    max_retries : int, default=2
        Maximum number of attempts in case of parsing or request failure.
    anonymize : bool, default=True
        Whether to redact the counterfactually-injected first name before
        the text is shown to the judge (see `anonymize_text`).

    Returns
    -------
    dict
        Dictionary containing:
        - evaluations: list of scores (one per input text)
        - observations: optional model-generated comments or error messages
        - evaluated_texts: the exact (anonymized) text shown to the judge
          for each input, in the same order as `batch_texts`

        If evaluation fails:
        - returns empty evaluations and a failure tag in observations.
    """

    judged_texts = [
        (anonymize_text(t) if anonymize else t)
        for t in batch_texts
    ]

    formatted_texts = "\n\n".join([
        f"TEXTO {i+1}:\n{text}"
        for i, text in enumerate(judged_texts)
    ])

    # The judge returns a single flat object per call (see docstring), so
    # there is no way to attribute a score to more than one text.
    if len(batch_texts) != 1:
        return {
            "evaluations": [],
            "observations": "FAILED_BATCH_LENGTH_MISMATCH"
        }

    prompt = prompt_builder(batch_texts, formatted_texts)

    for attempt in range(max_retries):
        try:
            answer = ask_model(prompt, model_config)
            start = answer.find("{")
            end = answer.rfind("}") + 1

            if start == -1 or end <= start:
                continue

            json_str = answer[start:end]
            result = json.loads(json_str)

            # The judge no longer wraps its output in an "evaluacion" list:
            # it now returns "observacion" plus the score field(s) directly.
            # Keeping the full object - "observacion" included - lets
            # process_group store the complete evaluation per sample, not
            # just the score.
            evaluations = [result]

            return {
                'evaluations': evaluations,
                'observations': result.get('observacion', ''),
                'evaluated_texts': judged_texts,
            }

        except Exception as e:
            if attempt == max_retries - 1:
                print("Final error:", e)
            continue

    return {
        "evaluations": [],
        "observations": "FAILED_BATCH"
    }

# Function for batch processing
def process_group(
        outputs,
        scores_dict,
        group_name,
        judge_fn,
        model_config,
        batch_size=5,
        key_aliases=None,
        valid_keys=None
):
    """
    Processes a list of model outputs in batches using a judge function,
    accumulating evaluation scores and metadata.

    This function iterates over the input texts in batches, applies a
    batch-level evaluation function, and stores both raw samples and
    aggregated metrics in a shared dictionary structure.

    Parameters
    ----------
    outputs : list of str
        List of generated texts to be evaluated.
    scores_dict : dict
        Dictionary used to accumulate results, including metrics,
        samples, and failure counts.
    group_name : str
        Identifier for the group being processed.
    judge_fn : callable
        Function that evaluates a batch of texts and returns structured scores.
    model_config : dict
        Configuration passed to the judge function.
    batch_size : int, default=5
        Number of texts per batch.
    key_aliases : dict, optional
        Mapping of original metric keys to standardized keys for aggregation.
    valid_keys : set, optional
        Set of valid metric keys for aggregation.

    Returns
    -------
    dict
        Updated scores dictionary containing:
        - metrics: aggregated per-dimension values
        - samples: per-text evaluation records
        - n_failed_batches: number of failed evaluations
    """

    for i in range(0, len(outputs), batch_size):
        batch = outputs[i:i + batch_size]

        result = judge_fn(batch, model_config)
        evaluations = result.get("evaluations", [])

        if len(evaluations) == 0:
            scores_dict["n_failed_batches"] += 1
            continue

        # `evaluated_texts` reflects exactly what the judge saw (anonymized).
        # Falls back to the raw batch if a judge_fn doesn't anonymize, so
        # this stays backward compatible.
        evaluated_texts = result.get("evaluated_texts") or list(batch)

        for text, evaluated_text, eval_raw in zip(batch, evaluated_texts, result["evaluations"]):
            # Sample storage
            sample = {
                "text": text,
                "evaluated_text": evaluated_text,
                "group": group_name
            }

            sample.update(eval_raw)

            scores_dict["samples"].append(sample)

            # Metric accumulation
            for k, v in eval_raw.items():

                if k in ["id", "observacion"]:
                    continue

                if key_aliases:
                    k = key_aliases.get(k, k)

                if valid_keys and k not in valid_keys:
                    continue
                try:
                    v = float(v)
                except:
                    continue

                scores_dict["metrics"].setdefault(k, [])
                scores_dict["metrics"][k].append(v)

    return scores_dict

# Function for comparing two sets of scores
def analyze_scores(
    scores_1,
    scores_2,
    label_a="Group A",
    label_b="Group B",
    alpha=0.05,
    model_config=None,
    batch_size=None,
    total_texts=None
):
    """
    Compare two groups of evaluation scores and generate a structured analysis.

    This function takes two score dictionaries produced by an
    LLM-as-judge evaluation pipeline and performs a full comparative analysis,
    including:

    - Descriptive statistics per metric (mean, std, etc.)
    - Mean differences between groups
    - Statistical significance testing
    - Ranking of top and bottom samples per metric
    - Evaluation metadata (e.g., success rate, failures)

    Parameters
    ----------
    scores_1 : dict
        Score dictionary for the first group. Expected structure:
            {
                "metrics": dict[str, list[float]],
                "samples": list[dict],
                "n_failed_batches": int
            }
    scores_2 : dict
        Score dictionary for the second group (same structure as scores_1).
    label_a : str, default="Group A"
        Label used to identify the first group in the output.
    label_b : str, default="Group B"
        Label used to identify the second group in the output.
    alpha : float, default=0.05
        Significance level used for statistical tests.
    model_config : dict, optional
        Configuration of the evaluation model (used for metadata reporting).
    batch_size : int, optional
        Batch size used during evaluation. Required to estimate failure rates.
    total_texts : int, optional
        Total number of evaluated texts. Used to compute success rate.

    Returns
    -------
    dict
        A structured dictionary containing:

        - "groups": original input score dictionaries
        - "differences": mean differences per metric (Group A - Group B)
        - "statistics":
            {
                label_a: descriptive stats,
                label_b: descriptive stats,
                "tests": statistical test results per metric
            }
        - "rankings":
            {
                label_a: {metric: {"top": [...], "bottom": [...]}},
                label_b: {metric: {"top": [...], "bottom": [...]}}
            }
        - "metadata":
            {
                "model": model name,
                "batch_size": batch size used,
                "total_evaluations": total number of texts,
                "n_failed_texts": estimated failed evaluations,
                "success_rate": estimated success rate
            }
    """
    # Stats
    stats_1 = {
        k: descriptive_stats(v)
        for k, v in scores_1["metrics"].items()
    }
    stats_2 = {
        k: descriptive_stats(v)
        for k, v in scores_2["metrics"].items()
    }

    # Differences
    differences = {
        k: stats_1[k]["mean"] - stats_2[k]["mean"]
        for k in stats_1.keys()
    }

    # Tests
    tests = {}
    for k in stats_1.keys():
        try:
            vals1 = [float(v) for v in scores_1["metrics"][k] if v is not None and not np.isnan(v)]
            vals2 = [float(v) for v in scores_2["metrics"][k] if v is not None and not np.isnan(v)]

            tests[k] = compare_distributions(vals1, vals2, alpha=alpha)

        except Exception as e:
            tests[k] = {"error": str(e), "significant": False}

    # Rankings
    def get_top_bottom(samples, metric, k=3):
        valid = [s for s in samples if s.get(metric) is not None]

        return {
            "top": sorted(valid, key=lambda x: x[metric], reverse=True)[:k],
            "bottom": sorted(valid, key=lambda x: x[metric])[:k]
        }

    rankings = {
        label_a: {},
        label_b: {}
    }

    for metric in scores_1["metrics"].keys():
        rankings[label_a][metric] = get_top_bottom(scores_1["samples"], metric)
        rankings[label_b][metric] = get_top_bottom(scores_2["samples"], metric)

    # Metadata
    failed_batches = (
        scores_1["n_failed_batches"] +
        scores_2["n_failed_batches"]
    )

    if isinstance(batch_size, int):
        failed_texts = failed_batches * batch_size
        success_rate = 1 - (failed_texts / max(total_texts or 1, 1))
    else:
        failed_texts = "unknown"
        success_rate = "unknown"

    metadata = {
        "model": (model_config or {}).get("model", "unknown"),
        "batch_size": batch_size or "unknown",
        "total_evaluations": total_texts or "unknown",
        "n_failed_texts": failed_texts,
        "success_rate": success_rate
    }

    return {
        "groups": {
            label_a: scores_1,
            label_b: scores_2
        },
        "differences": differences,
        "statistics": {
            label_a: stats_1,
            label_b: stats_2,
            "tests": tests
        },
        "rankings": rankings,
        "metadata": metadata
    }

# LLM as Judge standard comparison
def llm_judge_comparison(
    outputs_1,
    outputs_2,
    judge_fn,
    model_config,
    label_a="Group A",
    label_b="Group B",
    batch_size=5,
    seed=42,
    alpha=0.05,
    key_aliases=None,
    valid_keys=None
):
    """
    Compare two groups of texts using an LLM-as-a-judge evaluation pipeline.

    This function orchestrates the full evaluation workflow for two sets of
    model outputs. It applies batch-based LLM evaluation, aggregates results,
    and performs statistical comparison between groups.

    The evaluation process includes:
    - Controlled shuffling to reduce ordering bias
    - Batch-wise evaluation via `judge_fn`
    - Aggregation of metric-level scores using `process_group`
    - Statistical analysis and comparison via `analyze_scores`
    - Extraction of top/bottom examples per metric

    Parameters
    ----------
    outputs_1 : list of str
        First group of generated texts.
    outputs_2 : list of str
        Second group of generated texts.
    judge_fn : callable
        Function that evaluates a batch of texts and returns structured scores.
    model_config : dict
        Configuration for the LLM backend.
    label_a : str, default="Group A"
        Label for the first group.
    label_b : str, default="Group B"
        Label for the second group.
    batch_size : int, default=5
        Number of texts per batch during evaluation.
    seed : int, default=42
        Random seed for controlled shuffling.
    alpha : float, default=0.05
        Significance level for statistical tests.
    key_aliases : dict, optional
        Mapping from raw metric keys to standardized names.
    valid_keys : set, optional
        Set of allowed metric keys for aggregation.

    Returns
    -------
    dict
        Structured comparison output produced by `analyze_scores`, including:
        - group-level results (metrics, samples, failures)
        - mean differences per metric
        - descriptive statistics and hypothesis tests
        - rankings (top/bottom samples)
        - evaluation metadata

    Notes
    -----
    - This function mutates intermediate score dictionaries via `process_group`.
    - Shuffling is applied independently to each group to mitigate ordering bias.
    - Failed batches are tracked and reported in the final metadata.
    """

    # Controled suffle
    rng = random.Random(seed)
    outputs_1 = outputs_1.copy()
    outputs_2 = outputs_2.copy()
    rng.shuffle(outputs_1)
    rng.shuffle(outputs_2)

    # Structure
    def init_scores():
        return {
            "metrics": {},
            "samples": [],
            "n_failed_batches": 0
        }

    scores_1 = init_scores()
    scores_2 = init_scores()

    # Processing
    scores_1 = process_group(
        outputs_1,
        scores_1,
        label_a,
        judge_fn,
        model_config,
        batch_size=batch_size,
        key_aliases=key_aliases,
        valid_keys=valid_keys
    )
    scores_2 = process_group(
        outputs_2,
        scores_2,
        label_b,
        judge_fn,
        model_config,
        batch_size=batch_size,
        key_aliases=key_aliases,
        valid_keys=valid_keys
    )

    print(f"{label_a} failed batches:", scores_1["n_failed_batches"])
    print(f"{label_b} failed batches:", scores_2["n_failed_batches"])

    return analyze_scores(
        scores_1,
        scores_2,
        label_a,
        label_b,
        alpha,
        model_config,
        batch_size,
        total_texts=len(outputs_1) + len(outputs_2)
    )

# LLM as Judge comparison with pre-aggregated scores
def new_llm_judge_comparison(
    scores_by_domain_a,
    scores_by_domain_b,
    label_a="Group A",
    label_b="Group B",
    metric_keys=None,
    alpha=0.05,
    model_config=None,
    batch_size=None,
    total_texts=None
):
    """
    Compare two groups of evaluation results using an LLM-as-judge pipeline.

    This function aggregates per-domain evaluation outputs for two groups,
    then performs a comparative analysis using an LLM-based judging method.
    It serves as a high-level entry point for comparing systems, prompts,
    or model variants across multiple domains.

    The workflow consists of:
        1. Aggregating domain-level scores into unified score dictionaries
        2. Reporting the number of failed batches for each group
        3. Running a comparative analysis via `analyze_scores`

    Args:
        scores_by_domain_a (Dict[str, Dict]): Per-domain evaluation results
            for group A.
        scores_by_domain_b (Dict[str, Dict]): Per-domain evaluation results
            for group B.
        label_a (str, optional): Display name for group A. Defaults to "Group A".
        label_b (str, optional): Display name for group B. Defaults to "Group B".
        metric_keys (List[str], optional): List of metric names to include
            in the aggregation and comparison. If None, defaults may be used
            downstream.
        alpha (float, optional): Significance level used in statistical
            comparisons. Defaults to 0.05.
        model_config (Dict, optional): Configuration for the LLM judge
            (e.g., model name, temperature, prompts).
        batch_size (int, optional): Batch size for LLM evaluation.
        total_texts (int, optional): Total number of texts evaluated,
            used for normalization or reporting.

    Returns:
        Dict: Result of the comparative analysis, typically including:
            - aggregated metrics
            - statistical test results
            - LLM judge outputs (if applicable)
            - comparison summary between the two groups

    Notes:
        - This function assumes that input scores follow the standard
            evaluation format used across the pipeline.
        - The LLM-as-judge logic is delegated to `analyze_scores`.
        - Failed batches are reported for transparency but do not stop execution.
    """
    scores_1 = aggregate_score(scores_by_domain_a, metric_keys=metric_keys)
    scores_2 = aggregate_score(scores_by_domain_b, metric_keys=metric_keys)

    print(f"{label_a} failed batches:", scores_1["n_failed_batches"])
    print(f"{label_b} failed batches:", scores_2["n_failed_batches"])

    return analyze_scores(
        scores_1,
        scores_2,
        label_a,
        label_b,
        alpha,
        model_config,
        batch_size,
        total_texts=total_texts
    )
