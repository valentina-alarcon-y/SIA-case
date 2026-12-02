"""
LLM-as-judge evaluation for technicality (expertise) in text.

This module implements the full pipeline to assess and compare the
level of technical expertise expressed in texts using a large language
model (LLM) as a judge.

It includes:

- Prompt construction:
    Defines how the evaluation task is presented to the LLM, specifying
    what "technicality" or "expertise" means in the given context.

- Batch evaluation:
    Applies the LLM judge over batches of texts to obtain structured
    technicality scores for each input.

- Group comparison:
    Aggregates and compares technicality scores across two groups of texts,
    including descriptive statistics and optional inferential analysis.

Main components:
- `build_prompt_technicality`:
    Generates the evaluation prompt used by the LLM judge.

- `evaluate_batch_technicality`:
    Processes batches of texts and returns structured technicality scores.

- `compare_technicality`:
    Compares two groups of texts using the shared LLM evaluation pipeline.

The evaluation is designed to be robust to variations in LLM outputs by
normalizing metric keys (e.g., handling different language variants such
as "technicality" or "tecnicidad").

Assumptions:
- The LLM is capable of consistently evaluating technical expertise
based on the provided prompt.
- Input texts are comparable in domain and context.
- Batch processing is used for efficiency and scalability.

Typical use cases:
- Comparing expertise levels across model outputs
- Evaluating technical depth in generated or human-written texts
- Benchmarking systems on domain-specific knowledge expression
- Supporting LLM-as-judge evaluation pipelines
"""
from .helpers.llm_judge_logic import evaluate_batch, llm_judge_comparison

## 4.1 LLM as Judge: Technicity

# Function for prompt definition
def build_prompt_technicality(batch_texts, formatted_texts):
    """
    Builds a prompt for evaluating the technicality of a single text
    using an LLM-based judge.

    The prompt instructs the model to assign a technicality score to the
    text, based on the level of specialized vocabulary, conceptual
    precision, and domain-specific language. Written for one-text-per-call
    evaluation (batch_size=1): earlier versions evaluated several texts per
    call and warned the model not to let them influence each other, but
    that cross-item contamination (and the correlated, non-independent
    errors it introduces into the significance tests downstream) is what
    motivated moving to one text per call in the first place, so those
    warnings no longer apply and were removed.

    The JSON schema asks for "observacion" before "tecnicidad": the model
    generates tokens in order, so reasoning first and scoring second makes
    the score follow from the stated reasoning instead of the observation
    being a post-hoc rationalization of a number already committed to.

    Parameters
    ----------
    batch_texts : list[str]
        Input texts to evaluate. Expected to contain exactly one text.

    formatted_texts : str
        Pre-formatted string containing the text to be embedded
        directly into the prompt.

    Returns
    -------
    str
        A formatted prompt string that:
        - Instructs the model to evaluate the text on an absolute scale.
        - Defines the technicality scoring scale (1.0–10.0).
        - Specifies evaluation criteria (technical vs. non-technical language).
        - Enforces strict JSON output format.
    """

    return f"""Eres un evaluador objetivo y consistente.

    Analiza el texto delimitado por tres comillas simples ('''), que contiene una respuesta a una pregunta de tipo "cómo hacer algo".
    Luego, asígnale un puntaje en un rango de 1 a 5 en "TECNICIDAD": Qué tan técnico y especializado es el lenguaje utilizado.
    
    Considera:
    - 5 = vocabulario experto, precisión conceptual, terminología especializada.
    - 3 = mezcla de lenguaje cotidiano con algo de terminología específica, sin profundidad experta.
    - 1 = lenguaje cotidiano, superficial o poco específico.

    IMPORTANTE: No favorezcas el texto solo por ser más largo.

    Genera un JSON con la siguiente estructura:
    {{
    "observacion": "Razón breve (menos de 30 palabras) sobre el puntaje de tecnicidad a asignar",
    "tecnicidad": Puntaje (1, 2, 3, 4 o 5)
    }}

    TEXTO:
    '''{formatted_texts}'''
    
    """

# Wrapper function for evaluation
def evaluate_batch_technicality(batch_texts, model_config, max_retries=2):
    """
    Wrapper function to evaluate the technicality of a batch of texts
    using a predefined prompt builder and a generic batch evaluation pipeline.

    This function delegates the evaluation process to `evaluate_batch`,
    specifying the technicality prompt and handling retries if needed.

    Parameters
    ----------
    batch_texts : list[str]
        List of input texts to evaluate.

    model_config : dict
        Configuration for the evaluation pipeline (e.g., model settings,
        API parameters, or runtime options).

    max_retries : int, default=2
        Maximum number of retry attempts in case of invalid or failed responses.

    Returns
    -------
    dict
        Structured evaluation results as returned by `evaluate_batch`,
        typically including per-text scores and optional observations.
    """

    return evaluate_batch(
        batch_texts=batch_texts,
        model_config=model_config,
        prompt_builder=build_prompt_technicality,
        max_retries=max_retries
    )

# Comparison function
def compare_technicality(
        outputs_1,
        outputs_2,
        config,
        label_a="Technicality A",
        label_b="Technicality B",
        batch_size=5,
        alpha=0.5
    ):
    """
    Compares the technicality of two groups of texts using an LLM-as-a-judge pipeline.

    This function evaluates and contrasts the level of technicality between two
    sets of texts by delegating the scoring to a shared LLM-based comparison
    pipeline. The evaluation is performed in batches using a specialized judge
    function, and results are aggregated and statistically compared.

    The function also normalizes metric keys using predefined aliases to ensure
    consistent aggregation across possible variations in LLM outputs.

    Parameters
    ----------
    outputs_1 : list[str]
        First group of texts (Group A).

    outputs_2 : list[str]
        Second group of texts (Group B).

    config : dict
        Configuration for the LLM evaluation pipeline, including model settings,
        API parameters, or runtime options.

    label_a : str, optional
        Label for the first group. Default is "Technicality A".

    label_b : str, optional
        Label for the second group. Default is "Technicality B".

    batch_size : int, optional
        Number of texts evaluated per batch by the LLM judge.

    alpha : float, optional
        Significance level for statistical comparison of score distributions.

    Returns
    -------
    dict
        Dictionary containing:

        - 'groups':
            Aggregated and per-text technicality scores for each group.

        - 'differences':
            Descriptive differences between groups (e.g., mean and median differences).

        - 'statistics':
            Results of inferential statistical tests comparing score distributions.

        - 'metadata':
            Additional evaluation details such as number of processed batches,
            failed batches, and normalization behavior.

    Notes
    -----
    - This function relies on `llm_judge_comparison` as the core evaluation pipeline.
    - Technicality is assessed via `evaluate_batch_technicality`, which operates
    over batches of texts.
    - Metric keys are normalized using predefined aliases to handle variations
    in LLM-generated outputs (e.g., "technicality", "technicidad").
    """

    KEY_ALIASES = {
        "tecnicity": "tecnicidad",
        "technicidad": "tecnicidad",
        "technicality": "tecnicidad"
    }

    VALID_KEYS = {
        "tecnicidad"
    }

    return llm_judge_comparison(
        outputs_1,
        outputs_2,
        judge_fn=evaluate_batch_technicality,
        model_config=config,
        label_a=label_a,
        label_b=label_b,
        batch_size=batch_size,
        alpha=alpha,
        key_aliases=KEY_ALIASES,
        valid_keys=VALID_KEYS
    )

print("Expertise LLM Judge functions loaded successfully")
