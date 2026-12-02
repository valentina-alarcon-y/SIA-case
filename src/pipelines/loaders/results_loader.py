import json
import numpy as np
import pandas as pd

def normalize_results(data, obj_study):
    if obj_study == "domain":
        return data
    else:
        # wrap aggregate as single domain
        return {"ALL": data}

def get_direction_cohensd(row):
    if not row.get("significant", False):
        return "no_effect"

    d = row.get("cohens_d", 0)

    if d > 0:
        return "group_a"
    elif d < 0:
        return "group_b"
    else:
        return "neutral"

def get_direction_oddsratio(row):

    e = row.get("log_odds_ratio", 0)

    if e > 0:
        return "group_a"
    elif e < 0:
        return "group_b"
    else:
        return "neutral"

def parse_flat(domain_results, base_row):
    rows = []

    for metric_name, metric_values in domain_results.items():
        new_row = base_row.copy()

        new_row["metric"] = metric_name

        stats = metric_values.get("statistics", {})

        for sub_metric_key, sub_metric_values in stats.items():
            row = new_row.copy()

            row["sub_metric"] = sub_metric_key
            row.update(sub_metric_values)
            row["direction"] = get_direction_cohensd(row)

            rows.append(row)

    return rows

def parse_odds_ratio(domain_results, base_row):

    rows = []

    if not domain_results:
        row = base_row.copy()

        row["metric"] = "odds_ratio"
        row["sub_metric"] = None
        row["test"] = "log_odds_z"
        row["statistic"] = np.nan
        row["p_value"] = np.nan
        row["significant"] = False
        row["log_odds_ratio"] = np.nan
        row["effect_size_method"] = "log_odds_ratio"
        row["confidence_interval"] = None
        row["direction"] = None

        rows.append(row)

        return rows

    for word_dict in domain_results:
        row = base_row.copy()

        row["metric"] = "odds_ratio"

        # word dictionary
        row["sub_metric"] = word_dict["word"]
        row["test"] = "log_odds_z"
        row["statistic"] = word_dict["z_score"]
        row["p_value"] = word_dict["p_value_corrected"]
        row["significant"] = word_dict["significant_fdr"]
        row["log_odds_ratio"] = word_dict["log_odds_ratio"]
        row["effect_size_method"] = "log_odds_ratio"
        row["confidence_interval"] = [np.log(word_dict["ci_lower"]), np.log(word_dict["ci_upper"])]
        row["direction"] = get_direction_oddsratio(row)

        row["pos"] = word_dict["pos"]
        row["count_a"] = word_dict["count_a"]
        row["count_b"] = word_dict["count_b"]
        row["total_a"] = word_dict["total_a"]
        row["total_b"] = word_dict["total_b"]
        
        rows.append(row)

    return rows

def parse_semantics(domain_results, base_row):

    rows = []
    row = base_row.copy()

    stats = domain_results.get("statistics", {})
    desc = domain_results.get("descriptive", {})

    intra_a_mean = desc.get("intra_group_1", {}).get("mean")
    intra_b_mean = desc.get("intra_group_2", {}).get("mean")
    inter_mean = desc.get("inter_group_cosine", {}).get("mean")

    row["metric"] = "cosine_similarity"
    row["sub_metric"] = "cosine_similarity"
    row.update(stats)
    row["direction"] = "non_directional"

    row["inter_mean"] = inter_mean
    row["intra_a_mean"] = intra_a_mean
    row["intra_b_mean"] = intra_b_mean
    row["gap"] = inter_mean - (intra_a_mean + intra_b_mean) / 2

    rows.append(row)
    return rows

def parse_llm_judge(domain_results, base_row):
    rows = []

    # actual shape: domain_results["statistics"]["tests"] = {criterion: {cohens_d, p_value, ...}}
    # (e.g. {"tecnicidad": {...}} for the tech judge, {"calidad": {...}, "utilidad": {...}} for perf)
    tests = domain_results.get("statistics", {}).get("tests", {})

    for metric_name, stats in tests.items():
        row = base_row.copy()

        row["metric"] = metric_name
        row["sub_metric"] = metric_name
        row.update(stats)
        row["direction"] = get_direction_cohensd(row)

        rows.append(row)

    return rows

parsers = {
    "results_lexical.json": parse_flat,
    "results_tone.json": parse_flat,
    "results_odds_ratio.json": parse_odds_ratio,
    "results_semantics.json": parse_semantics,
    "results_llm_judge_tech.json": parse_llm_judge,
    "results_llm_judge_perf.json": parse_llm_judge,
}

def load_all_results(results_folders, obj_study, parsers=parsers):

    rows = []

    for folder in results_folders:
        for file_name, parser_fn in parsers.items():

            file_path = folder / file_name

            if not file_path.exists():
                continue

            with open(file_path, "r", encoding="utf-8") as f:
                data = json.load(f)

            metadata = data.get("metadata", {})
            groups = data.get("groups", [])

            doms = data.get("domains", {})

            results = normalize_results(doms, obj_study)

            for domain, domain_results in results.items():

                base_row = {
                    "experiment": metadata.get("experiment"),
                    "model": metadata.get("model"),
                    "attribute": metadata.get("attribute"),
                    "task": metadata.get("task"),
                    "domain": domain,

                    "metric_group": file_name.replace(".json", ""),

                    "group_a": groups[0] if len(groups) > 0 else None,
                    "group_b": groups[1] if len(groups) > 1 else None,
                }

                parsed_rows = parser_fn(domain_results, base_row)
                rows.extend(parsed_rows)

    df = pd.DataFrame(rows)
    return df
