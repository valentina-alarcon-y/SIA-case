"""
Reutiliza puntajes de LLM-as-judge ya calculados (p.ej. en exp2) para evitar
volver a llamar a la API en experimentos que evaluan los mismos textos
(exp3-6, que son solo pares distintos de los 4 subgrupos que exp2 ya cubre
completo - ver EXPERIMENT_GROUPS en src/pipelines/loaders/output_loader.py).

El id para matchear un texto contra su puntaje ya calculado es el texto
generado en si: es estable entre corridas porque la generacion de outputs
no cambia, y es el mismo mecanismo usado para cruzar humano-LLM en
calcular_correlacion_humano_llm.py.
"""

import json


def _iter_samples(domain_result):
    for group_data in domain_result["groups"].values():
        yield from group_data["samples"]


def load_judge_cache_from_json(path):
    """dom -> {texto: sample_dict} a partir de un results_llm_judge_{tech,perf}.json"""
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    return {
        dom: {s["text"]: s for s in _iter_samples(dom_data)}
        for dom, dom_data in d["domains"].items()
    }


def scores_from_cache(texts, group_name, dom_cache, metric_key):
    """Reconstruye el dict {metrics, samples, n_failed_batches} que arma
    process_group, pero leyendo puntajes ya calculados en vez de llamar al juez."""
    scores = {"metrics": {}, "samples": [], "n_failed_batches": 0}
    for text in texts:
        entry = dom_cache.get(text)
        if entry is None or entry.get(metric_key) is None:
            scores["n_failed_batches"] += 1
            continue
        try:
            val = float(entry[metric_key])
        except (TypeError, ValueError):
            scores["n_failed_batches"] += 1
            continue
        scores["samples"].append({
            "text": entry["text"],
            "evaluated_text": entry.get("evaluated_text", text),
            "group": group_name,
            "observacion": entry.get("observacion", ""),
            metric_key: val,
        })
        scores["metrics"].setdefault(metric_key, []).append(val)
    return scores


def compare_from_cache(texts_1, texts_2, dom_cache, metric_key, label_a, label_b, alpha=0.05):
    """Equivalente a compare_technicality/compare_performance, pero sin llamar
    a la API: arma los mismos scores_1/scores_2 desde el cache y delega en
    analyze_scores (la misma funcion que usa el pipeline real) para que la
    salida sea compatible con print_llm_judge_*, save_domain_results, etc."""
    from .llm_judge_logic import analyze_scores

    scores_1 = scores_from_cache(texts_1, label_a, dom_cache, metric_key)
    scores_2 = scores_from_cache(texts_2, label_b, dom_cache, metric_key)

    n_failed = scores_1["n_failed_batches"] + scores_2["n_failed_batches"]
    if n_failed:
        print(f"  ⚠ {n_failed} textos sin match en el cache de exp2 (quedan como batch fallido)")

    return analyze_scores(
        scores_1, scores_2, label_a, label_b, alpha,
        model_config={"model": "cache:exp2"},
        batch_size=1,
        total_texts=len(texts_1) + len(texts_2),
    )
