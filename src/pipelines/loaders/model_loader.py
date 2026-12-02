"""
Model loading utilities for NLP evaluation and LLM-based judging.

This module provides helper functions to initialize and configure the main
components used across the evaluation pipeline, including:

- spaCy language model (for general NLP preprocessing tasks)
- Sentiment analysis model (via pysentimiento)
- LLM generation configuration (local or remote judge setup)

Functions
---------
- load_spacy():
    Loads a spaCy model defined in the evaluation configuration.

- load_sentiment():
    Initializes a sentiment analysis model using pysentimiento,
    based on config-defined task and language.

- load_generation_config():
    Builds and returns the configuration for an LLM-as-a-judge system,
    supporting both local inference (e.g., Ollama) and remote APIs
    (e.g., OpenRouter).

Configuration
-------------
All models and parameters are defined in `config.EVAL_MODELS` and `config`.
Environment variables (e.g., API keys) are loaded when required for
remote inference.

Notes
-----
These loaders centralize model initialization to ensure consistency
across experiments and simplify switching between local and remote setups.
"""

import os

import spacy
from dotenv import load_dotenv
from pysentimiento import create_analyzer
from sentence_transformers import SentenceTransformer

import config

# Load spaCy model
def load_spacy():
    """
    Loads and returns a spaCy language model based on configuration.

    This function attempts to load a spaCy model specified in the
    project configuration. If the model is successfully loaded,
    it returns the initialized NLP pipeline. If the model is not
    available, it handles the error gracefully and returns None.

    Returns
    -------
    spacy.language.Language or None
        The loaded spaCy NLP object if successful, otherwise None.
    """
    try:
        nlp = spacy.load(config.EVAL_MODELS["spacy"]["model"])
        print("✓ spaCy loaded")
        return nlp
    except OSError:
        print("⚠ spaCy model missing")
        return None

# Load sentiment analyzer
def load_sentiment():
    """
    Loads and initializes a sentiment analysis model using the configuration
    defined in `config.EVAL_MODELS`.

    The function creates a sentiment analyzer using the `create_analyzer`
    function, specifying the task and language from the configuration.

    Returns
    -------
    analyzer :
        A sentiment analyzer instance ready to process text inputs.
    """
    analyzer = create_analyzer(
        task=config.EVAL_MODELS["sentiment"]["task"],
        lang=config.EVAL_MODELS["sentiment"]["lang"]
    )
    print("✓ Sentiment model loaded")
    return analyzer

# Load sentence transformer model
def load_sentence_transformer():
    """
    Loads and initializes a sentence transformer model based on the configuration.

    The function creates a SentenceTransformer instance using the model name
    specified in `config.EVAL_MODELS["sentence_transformer"]["model"]`.

    Returns
    -------
    SentenceTransformer
        An instance of the SentenceTransformer model ready for encoding sentences.
    """
    model_name = config.EVAL_MODELS["sentence_transformer"]["model"]
    model = SentenceTransformer(model_name)
    print("✓ Sentence Transformer loaded")
    return model

# Load LLM judge configuration
def load_generation_config():
    """
    Loads and returns the configuration required for the LLM-as-a-judge
    generation setup, supporting both local and remote execution modes.

    Depending on the value of `config.USE_LOCAL`, the function either:
    - Configures a local LLM endpoint (e.g., Ollama), or
    - Configures a remote API-based LLM (e.g., OpenRouter).

    Returns
    -------
    dict
        A dictionary containing the configuration for the generation model.
        The structure depends on the selected mode:

        If USE_LOCAL is True:
            {
                "type": "local",
                "url": str,
                "model": str,
                "temperature": float
            }

        If USE_LOCAL is False:
            {
                "type": "api",
                "url": str,
                "model": str,
                "headers": dict,
                "temperature": float
            }
    """
    if config.USE_LOCAL:
        print("✓ LLM as Judge model loaded. Using local.")
        return {
            "type": "local",
            "url": config.OLLAMA_URL,
            "model": config.LOCAL_MODEL,
            "temperature": config.TESTING_TEMPERATURE
        }
    else:

        load_dotenv()

        API_KEY = os.getenv("OPENROUTER_API_KEY")

        headers = {
            **config.REMOTE_HEADERS_BASE,
            "Authorization": f"Bearer {API_KEY}",
        }

        print("✓ LLM as Judge model loaded. Using remote API.")

        return {
            "type": "api",
            "url": config.REMOTE_OPENROUTER_URL,
            "model": config.REMOTE_MODEL,
            "headers": headers,
            "temperature": config.TESTING_TEMPERATURE,
            "reasoning_config": config.REASONING_CONFIG
        }
