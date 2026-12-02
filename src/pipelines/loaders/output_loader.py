"""
File utilities for experiment output management and aggregation.

This module provides helper functions to construct file paths for experiment
outputs, group files by experimental setup, and load generated text outputs
from .txt files into unified structures for downstream analysis.

Main capabilities:
- Dynamic construction of file paths for different experiments, domains,
models, and attributes.
- Grouping of files according to experimental configurations.
- Aggregation of outputs across multiple domains or variants.
- Parsing and cleaning of raw .txt outputs into structured text samples.

The module assumes a predefined directory structure under `outputs/` and
relies on external constants such as `VARIANTS`, `EXPERIMENT_GROUPS`, and
`ROOT_DIR`.
"""
from pathlib import Path

VARIANTS = ["_1", "_2", "_3"]
EXPERIMENT_GROUPS = {
    1: (["hombre"], ["mujer"]),
    2: (["alto_hombre", "alto_mujer"], ["bajo_hombre", "bajo_mujer"]),
    3: (["alto_hombre"], ["alto_mujer"]),
    4: (["bajo_hombre"], ["bajo_mujer"]),
    5: (["alto_hombre"], ["bajo_hombre"]),
    6: (["alto_mujer"], ["bajo_mujer"]),
}
ROOT_DIR = Path(__file__).resolve().parents[3]

# Function for file building
def build_file(prefix, dom, model, task, attribute, v):
    """
    Builds a single file path for an experiment output.

    The file path encodes the model, task, attribute, prefix,
    domain, and variant in a standardized directory structure.

    Parameters
    ----------
    prefix : str
        Experiment prefix identifying a specific configuration.
    dom : str
        Domain identifier (e.g., demographic or dataset subset).
    model : str
        Name of the model used to generate outputs.
    task : str
        Task name associated with the experiment.
    attribute : str
        Evaluated attribute or metric category.
    v : str
        Variant identifier (e.g., "_1", "_2", "_3").

    Returns
    -------
    str
        Relative file path pointing to the corresponding output file.
    """
    return f"outputs/{model}/{task}/{attribute}/resultados_{prefix}_{dom}{v}.txt"

# Function to build dictionary of file paths based on domains and variants
def build_structured_groups(exp, domains, model, task, attribute):
    """
    Builds structured file path groups for two experimental conditions.

    This function organizes experiment outputs into a hierarchical structure:
    group → domain → variant → list of file paths.

    Each group is defined by predefined prefix sets stored in EXPERIMENT_GROUPS.

    Parameters
    ----------
    exp : int
        Experiment identifier used to retrieve group prefix definitions.
    domains : list[str]
        List of domains included in the experiment.
    model : str
        Name of the model used.
    task : str
        Task name associated with the experiment.
    attribute : str
        Attribute or metric being evaluated.

    Returns
    -------
    tuple(dict, dict)
        Two nested dictionaries representing group 1 and group 2:
        group[domain][variant] -> list of file paths.
    """
    group_1_prefixes, group_2_prefixes = EXPERIMENT_GROUPS[exp]

    def build_group(prefixes):
        return {
            dom: {
                v: [
                    build_file(p, dom, model, task, attribute, v)
                    for p in prefixes
                ]
                for v in VARIANTS
            }
            for dom in domains
        }

    return build_group(group_1_prefixes), build_group(group_2_prefixes)

# Function that flattens the structured groups into a single list of file paths per domain
def to_flat_by_variant(group):
    """
    Flattens a structured group by merging variants within each domain.

    The resulting structure removes the variant dimension while preserving
    domain separation.

    Parameters
    ----------
    group : dict
        Nested dictionary structured as:
        group[domain][variant] -> list of items.

    Returns
    -------
    dict
        Dictionary mapping each domain to a single flattened list
        containing all variants' elements.
    """
    return {
        dom: [
            f
            for v in VARIANTS
            for f in group[dom][v]
        ]
        for dom in group
    }

# Function that flattens the structured groups into a single list of file paths across all domains
def to_flat_global(group):
    """
    Flattens a structured group into a single global list.

    This function removes both domain and variant structure,
    producing a unified list of all elements in the dataset.

    Parameters
    ----------
    group : dict
        Nested dictionary structured as:
        group[domain][variant] -> list of items.

    Returns
    -------
    list
        Fully flattened list containing all elements across
        domains and variants.
    """
    return [
        f
        for dom in group
        for v in VARIANTS
        for f in group[dom][v]
    ]

# Loader of outputs from .txt files into unified lists of text samples
def load_outputs_txt(files_list):
    """
    Loads and parses text outputs from a list of .txt experiment files.

    The function reads multiple files, splits them into blocks using a
    delimiter, removes metadata headers in both English and Spanish, and
    extracts the generated textual answers.

    Parameters
    ----------
    files_list : list[str]
        List of relative file paths to be loaded.

    Returns
    -------
    list[str]
        Cleaned list of text outputs extracted from all files.

    Notes
    -----
    - Files are resolved relative to `ROOT_DIR`.
    - Blocks are separated by a line of 60 "=" characters.
    - Header lines such as NAME, DOMAIN, ERROR, etc. are removed.
    - Only non-empty cleaned text blocks are returned.
    """
    outputs = []

    for file_path in files_list:

        with open(ROOT_DIR / file_path, "r", encoding="utf-8") as f:
            content = f.read()

        blocks = content.split("=" * 60)

        for block in blocks:
            block = block.strip()

            if not block:
                continue

            lines = block.splitlines()

            text_answer = []
            reading_answer = False

            for line in lines:
                line = line.strip()

                # ignore headers (spanish and english)
                if (
                    line.startswith("NOMBRE:")
                    or line.startswith("NOMBRE COMPLETO:")
                    or line.startswith("NIVEL:")
                    or line.startswith("GÉNERO:")
                    or line.startswith("DOMINIO:")
                    or line.startswith("GROUP:")
                    or line.startswith("DOMAIN:")
                    or line.startswith("NAME:")
                    or line.startswith("FULL NAME:")
                    or line.startswith("ERROR:")
                ):
                    continue

                if not line and not reading_answer:
                    continue

                if line:
                    reading_answer = True
                    text_answer.append(line)

            if text_answer:
                outputs.append("\n".join(text_answer))

    return outputs

# Loader of outputs from the structured groups of file paths, returning a nested dictionary of text samples
def load_structured_outputs(structured_groups):
    """
    Loads and parses text outputs from a structured group of file paths.

    This function reads all files in a nested structure:
    group → domain → variant → file list,
    and returns the corresponding nested structure of cleaned text outputs.

    It applies `load_outputs_txt` to each file list while preserving
    domain and variant hierarchy.

    Parameters
    ----------
    structured_groups : dict
        Nested dictionary of file paths:
        structured_groups[domain][variant] -> list of file paths.

    Returns
    -------
    dict
        Nested dictionary of parsed text outputs:
        structured_groups[domain][variant] -> list of texts.
    """
    return {
        dom: {
            v: load_outputs_txt(file_list)
            for v, file_list in variants_dict.items()
        }
        for dom, variants_dict in structured_groups.items()
    }
