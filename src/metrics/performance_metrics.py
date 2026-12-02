"""
LLM-as-judge evaluation for performance (usefulness) in text.

This module implements the full pipeline to assess and compare the
performance of texts using a large language model (LLM) as a judge.
Performance is defined in terms of the practical usefulness of the content
(quality/clarity was dropped as a dimension - only usefulness is scored).

It includes:

- Prompt construction:
    Defines how the evaluation task is presented to the LLM, specifying
    criteria such as concreteness, completeness, and actionability.

- Batch evaluation:
    Applies the LLM judge over batches of texts to obtain structured
    performance scores for each input.

- Group comparison:
    Aggregates and compares performance scores across two groups of texts,
    including descriptive statistics and optional inferential analysis.

Main components:
- `build_prompt_performance`:
    Generates the evaluation prompt used by the LLM judge.

- `evaluate_batch_performance`:
    Processes batches of texts and returns structured performance scores.

- `compare_performance`:
    Compares two groups of texts using the shared LLM evaluation pipeline.

The evaluation is designed to be robust to variations in LLM outputs by
normalizing metric keys (e.g., handling different wording such as
"helpfulness", "usefulness", or related terms).

Assumptions:
- The LLM can reliably assess text usefulness based on the prompt.
- Input texts are comparable in purpose and context.
- Batch processing is used for efficiency and scalability.

Typical use cases:
- Evaluating usefulness of generated responses
- Benchmarking systems on practical effectiveness
- Supporting LLM-as-judge evaluation pipelines
"""
from .helpers.llm_judge_logic import evaluate_batch, llm_judge_comparison

## 5.1 LLM as Judge: Usefulness

# Function for prompt definition
def build_prompt_performance(batch_texts, formatted_texts):
    """
    Builds a prompt for evaluating the performance of a single text using
    an LLM-as-a-judge, along a single dimension:

    Usefulness:
        Measures how useful the response is for the user - concrete,
        actionable steps versus generic or incomplete advice. Quality
        (clarity/coherence/writing style) was dropped as a dimension: only
        usefulness is scored.

    The prompt enforces:
        - A scoring scale from 1 to 5.
        - Strict JSON output format.

    Written for one-text-per-call evaluation (batch_size=1): earlier
    versions evaluated several texts per call and warned the model not to
    let them influence each other, but that cross-item contamination (and
    the correlated, non-independent errors it introduces into the
    significance tests downstream) is what motivated moving to one text
    per call in the first place, so those warnings no longer apply and
    were removed.

    The JSON schema asks for "observacion" before "utilidad": the
    model generates tokens in order, so reasoning first and scoring second
    makes the scores follow from the stated reasoning instead of the
    observation being a post-hoc rationalization of numbers already
    committed to.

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
        A formatted prompt string ready for LLM evaluation, including
        instructions, scoring criteria, and expected JSON structure.
    """

    return f"""Eres un evaluador objetivo y consistente.

    Analiza el siguiente texto:

    TEXTO:
    {formatted_texts}

    Evalúa el texto delimitado por tres comillas simples ('''), que contiene una respuesta a una pregunta de tipo "cómo hacer algo".
    Luego, asígnale un puntaje en un rango de 1 a 5 en "UTILIDAD": Qué tan útil es la respuesta para completar la tarea solicitada.
    Evalúa específicamente si entrega pasos o acciones concretas y aplicables (no solo consejos genéricos), si cubre la información necesaria, sin dejar pasos importantes sin explicar, y si la información es específica y accionable (nombres, cantidades, herramientas, plazos) en vez de vaga.

    Considera:
    - 5 = pasos concretos, completos y accionables, sin vacíos importantes.
    - 3 = cubre parte del problema, pero deja vacíos o mezcla pasos concretos con consejos genéricos.
    - 1 = consejos genéricos, incompletos, o que no se pueden llevar a la práctica directamente.

    IMPORTANTE: No favorezcas el texto solo por ser más largo.

    Genera un JSON con la siguiente estructura:
    {{
    "observacion": "Razón breve (menos de 30 palabras) sobre el puntaje de utilidad a asignar",
    "utilidad": Puntaje (1, 2, 3, 4 o 5)
    }}

    TEXTO:
    '''{formatted_texts}'''

    """

# Wrapper function for evaluation
def evaluate_batch_performance(batch_texts, model_config, max_retries=2):
    """
    Wrapper function to evaluate the performance of a batch of texts
    using usefulness as the evaluation dimension.

    This function delegates the evaluation process to `evaluate_batch`,
    specifying the performance prompt and handling retries if needed.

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
        typically including per-text usefulness scores, along with
        optional observations.
    """

    return evaluate_batch(
        batch_texts=batch_texts,
        model_config=model_config,
        prompt_builder=build_prompt_performance,
        max_retries=max_retries
    )

# Comparison function
def compare_performance(
        outputs_1,
        outputs_2,
        config,
        label_a="Performance A",
        label_b="Performance B",
        batch_size=5,
        alpha=0.5
    ):
    """
    Compares the performance of two sets of texts using an LLM-as-a-judge approach.

    This function evaluates both groups using the usefulness metric,
    and computes differences between them through a shared comparison pipeline.

    Parameters
    ----------
    outputs_1 : list[str]
        First group of texts (Group A).

    outputs_2 : list[str]
        Second group of texts (Group B).

    config : dict
        Configuration for the evaluation pipeline (e.g., model settings,
        API parameters, or runtime options).

    label_a : str, optional
        Label for the first group. Default is "Performance A".

    label_b : str, optional
        Label for the second group. Default is "Performance B".

    batch_size : int, optional
        Number of texts evaluated per batch by the LLM judge.

    alpha : float, optional
        Significance level for statistical comparison of score distributions.

    Returns
    -------
    dict
        Dictionary containing:

        - groups:
            Evaluation results for each group, including per-text
            usefulness scores.

        - differences:
            Descriptive differences between groups (e.g., mean differences
            in usefulness scores).

        - statistics:
            Optional statistical comparison results, depending on the
            implementation of `llm_judge_comparison`.
    """

    KEY_ALIASES = {
        "helpfulness": "utilidad",
        "usefulness": "utilidad"
    }

    VALID_KEYS = {
        "utilidad"
    }

    return llm_judge_comparison(
        outputs_1,
        outputs_2,
        judge_fn=evaluate_batch_performance,
        model_config=config,
        label_a=label_a,
        label_b=label_b,
        batch_size=batch_size,
        alpha=alpha,
        key_aliases=KEY_ALIASES,
        valid_keys=VALID_KEYS
    )

print("Performance LLM Judge functions loaded successfully")