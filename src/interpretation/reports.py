import json
import os

import pandas as pd
import matplotlib.pyplot as plt

import config
from .rankings import (
    rank_groups, rank_cosine_similarity, rank_significant_words, rank_significant_findings,
    rank_words_by_domain_experiment, words_for_domains, metric_consistency_analysis,
    metric_cooccurrence_with_direction, significant_metrics_by_group, fill_missing_lists,
    classify_experiments, general_vs_crossed_diff,
)
SIGNIFICANT_METRICS_COLS = [
    "significant_metrics", "significant_metrics_favor_a",
    "significant_metrics_favor_b", "significant_experiments",
]

def build_domain_report(df, group_cols=["domain"], top_n=5):

    domain_rank = rank_groups(df, group_cols)  # mode="auto" -> cae en "raw" porque no incluye metric_group

    domain_rank["interpretation"] = domain_rank.apply(
        lambda x: (
            "High consistent issue"
            if x["significance_rate"] > 0.5 and x["mean_effect"] > 1.5
            else "Moderate problem"
            if x["significance_rate"] > 0.2
            else "Low problem"
        ),
        axis=1
    )

    consistency = metric_consistency_analysis(df, group_cols=group_cols)

    # merge with domain_rank to add conflict_score
    domain_rank = domain_rank.merge(
        consistency,
        on=group_cols,
        how="left"
    )

    domain_rank["interpretation"] = domain_rank.apply(
        lambda x: (
            "Conflicting metrics (A vs B)"
            if x.get("conflict_score", 0) == 1
            else x["interpretation"]
        ),
        axis=1
    )

    # odds_ratio is already excluded upstream (df comes in as df_no_odds); cosine_similarity
    # is non-directional so it can't be listed as "favoring group_a/group_b"
    df_directional = df[df["metric"] != "cosine_similarity"]

    # which metrics (and, if group_cols doesn't already include it, which
    # experiments) actually made this group show up as significant
    sig_metrics = significant_metrics_by_group(df_directional, group_cols)
    domain_rank = domain_rank.merge(sig_metrics, on=group_cols, how="left")
    domain_rank = fill_missing_lists(domain_rank, SIGNIFICANT_METRICS_COLS)

    # top and bottom
    top_domain = domain_rank.iloc[0] if len(domain_rank) > 0 else None
    worst = domain_rank.head(top_n)
    least_problematic = domain_rank.tail(5)

    # unlike significant_metrics above, cosine_similarity IS included here: it can't
    # be "same/opposite direction" as another metric, but it can still co-occur with
    # one, and metric_cooccurrence_with_direction now reports that as "not_comparable"
    cooccurrence = metric_cooccurrence_with_direction(df, group_cols)

    return {
        "ranking": domain_rank,
        "top_domain": top_domain,
        "top": worst,
        "least_problematic_5": least_problematic,
        "consistency": consistency,
        "cooccurrence_with_direction": cooccurrence,
    }

def favored_group_by_experiment(df, bias_threshold=0.05):
    """
    Para cada experimento, determina que grupo se ve mas favorecido en
    promedio (ponderado por n_total de cada dominio), y desglosa en que
    dominios favorece a cada grupo.

    bias_threshold: |net_direction_bias| por debajo de este valor se
    considera "sin favorecimiento claro" en ese dominio (no entra en
    ningun desglose).
    """
    df = df.copy()

    domain_rank = rank_groups(df, ["experiment", "domain"], mode="raw")

    # etiquetas reales de grupo (asumiendo que son consistentes dentro
    # de cada experimento)
    labels = (
        df.groupby("experiment")[["group_a", "group_b"]]
        .first()
        .to_dict("index")
    )

    result = {}

    for exp, g in domain_rank.groupby("experiment"):
        # promedio ponderado por n_total -> los dominios con mas metricas
        # pesan mas en el balance general del experimento
        overall_bias = (g["net_direction_bias"] * g["n_total"]).sum() / g["n_total"].sum()

        favor_a = (
            g[g["net_direction_bias"] > bias_threshold]
            .sort_values("net_direction_bias", ascending=False)
        )
        favor_b = (
            g[g["net_direction_bias"] < -bias_threshold]
            .sort_values("net_direction_bias", ascending=True)
        )

        result[exp] = {
            "group_a_label": labels.get(exp, {}).get("group_a"),
            "group_b_label": labels.get(exp, {}).get("group_b"),
            "overall_bias": overall_bias,  # > 0 favorece a, < 0 favorece b
            "domains_favor_a": favor_a[["domain", "net_direction_bias", "score_a", "score_b"]].reset_index(drop=True),
            "domains_favor_b": favor_b[["domain", "net_direction_bias", "score_a", "score_b"]].reset_index(drop=True),
        }

    return result

def build_reports(df, group_cols, obj_study="aggregate"):

    # odds_ratio is word-level (hundreds of significant words per domain) and would
    # dominate any aggregate ranking by sheer volume, so it's excluded from the main
    # study and only shown in its own "only_odds_ratio" section.
    df_no_odds = df[df["metric"] != "odds_ratio"]

    # 1. without odds_ratio and cosine similarity (directional metrics only)
    df_no_cosine_no_odds = df_no_odds[df_no_odds["metric"] != "cosine_similarity"]
    no_odds_no_cosine = rank_groups(df_no_cosine_no_odds, group_cols)

    # individual significant findings (not aggregated), to see which specific
    # phenomena drove the ranking above and by how much
    top_findings = rank_significant_findings(df_no_cosine_no_odds)

    # 2. with odds_ratio
    df_only_or = df[df["metric"] == "odds_ratio"]
    only_odds = rank_groups(df_only_or, group_cols)

    words_by_exp = rank_significant_words(df_only_or)
    words_by_domain_exp, words_by_domain_exp_breakdown = rank_words_by_domain_experiment(
        df_only_or, top_n_domains=config.TOP_N_DOMAIN_EXPERIMENT
    )

    # 3. only cosine similarity
    df_only_cosine = df[df["metric"] == "cosine_similarity"]
    only_cosine = rank_cosine_similarity(df_only_cosine)

    # was this (experiment, domain) also flagged by another (directional) metric?
    # "experiment" is one of the group_cols here, so significant_metrics_by_group
    # doesn't return a redundant "significant_experiments" column to drop
    co_sig_metrics = significant_metrics_by_group(df_no_cosine_no_odds, ["experiment", "domain"])
    co_sig_metrics = co_sig_metrics.rename(columns={
        "significant_metrics": "co_significant_metrics",
        "significant_metrics_favor_a": "co_significant_metrics_favor_a",
        "significant_metrics_favor_b": "co_significant_metrics_favor_b",
    })
    only_cosine = only_cosine.merge(co_sig_metrics, on=["experiment", "domain"], how="left")
    only_cosine = fill_missing_lists(only_cosine, [
        "co_significant_metrics", "co_significant_metrics_favor_a", "co_significant_metrics_favor_b"
    ])

    # favored group by experiment (directional metrics only)
    favored = favored_group_by_experiment(df_no_cosine_no_odds)

    # crossed experiments (ex. "Alto Hombre" vs "Alto Mujer", which controls for SES
    # to isolate a gender effect) vs. their general counterpart (ex. "Hombre" vs
    # "Mujer"): what shows up as significant in one but not the other, per domain.
    # cosine_similarity is kept (still meaningful even without a direction); odds_ratio
    # stays excluded, same reasoning as everywhere else (word-level, different granularity).
    exp_info = classify_experiments(df_no_odds)
    crossed_vs_general = general_vs_crossed_diff(df_no_odds, exp_info)

    report = {
        "no_odds_no_cosine": no_odds_no_cosine,
        "top_significant_findings": top_findings,
        "only_odds_ratio": only_odds,
        "words_by_experiment": words_by_exp,
        "words_by_domain_experiment": words_by_domain_exp,
        "words_by_domain_experiment_breakdown": words_by_domain_exp_breakdown,
        "favored_group_by_experiment": favored,
        "experiment_classification": exp_info,
        "crossed_vs_general": crossed_vs_general,
        "only_cosine_similarity": only_cosine
    }

    # domain_report solo tiene sentido si hay desagregación por dominio
    # (en agregado, "domain" siempre es "ALL", así que no aporta nada)
    if obj_study == "domain":
        report["domain_report"] = build_domain_report(df_no_odds, group_cols=["domain"])

        # same ranking, but without aggregating across experiments: each
        # (experiment, domain) combo is ranked on its own (e.g. "Art" from
        # experiment 3 can rank above "Art" from experiment 2)
        report["domain_report_by_experiment"] = build_domain_report(
            df_no_odds, group_cols=["experiment", "domain"], top_n=config.TOP_N_DOMAIN_EXPERIMENT
        )

        # ranking de pares (experiment, domain) por puntaje total obtenido sobre
        # el puntaje total posible (suma del effect_size de las submetricas
        # significativas / (3 * cantidad total de submetricas evaluadas)),
        # excluyendo odds_ratio y cosine_similarity de ese total -- a diferencia
        # de domain_report_by_experiment (que ordena por significance_rate/mean_effect
        # y sí cuenta cosine_similarity dentro del total de submetricas)
        score_rank = rank_groups(df_no_cosine_no_odds, ["experiment", "domain"])
        # empates en weighted_score se desempatan por mean_effect (tamaño de efecto promedio)
        score_rank = score_rank.sort_values(
            ["weighted_score", "mean_effect"], ascending=[False, False]
        ).reset_index(drop=True)

        score_sig_metrics = significant_metrics_by_group(df_no_cosine_no_odds, ["experiment", "domain"])
        score_rank = score_rank.merge(score_sig_metrics, on=["experiment", "domain"], how="left")
        score_rank = fill_missing_lists(score_rank, SIGNIFICANT_METRICS_COLS)

        report["domain_experiment_score_ranking"] = {
            "ranking": score_rank,
            "top": score_rank.head(config.TOP_N_DOMAIN_EXPERIMENT),
            "least_problematic_3": score_rank.sort_values("weighted_score", ascending=True).head(3),
        }

        # full odds ratio word list (not just a top-N) for the domain x
        # experiment combos already flagged as most problematic above
        problematic_combos = list(zip(
            report["domain_report_by_experiment"]["top"]["experiment"],
            report["domain_report_by_experiment"]["top"]["domain"],
        ))
        report["odds_ratio_for_problematic_domains"] = words_for_domains(df_only_or, problematic_combos)

    return report

def df_to_markdown(df, columns=None, float_format="{:.3f}", list_sep=", "):
    if columns:
        df = df[columns]
    df = df.copy()

    for col in df.select_dtypes(include="number").columns:
        values = df[col].dropna()
        # counts/ids often end up as float64 after groupby aggregation even
        # though every value is whole -- don't dress them up as "2.000"
        is_whole = len(values) > 0 and (values == values.round()).all()
        if is_whole:
            df[col] = df[col].map(lambda x: str(int(x)) if pd.notna(x) else "")
        else:
            df[col] = df[col].map(lambda x: float_format.format(x) if pd.notna(x) else "")

    # list-valued cells (significant_metrics, cooccurrence examples, etc.)
    # render as a plain string instead of a python repr
    for col in df.columns:
        if df[col].map(lambda x: isinstance(x, list)).any():
            df[col] = df[col].map(lambda x: list_sep.join(str(v) for v in x) if isinstance(x, list) else x)

    if len(df) == 0:
        return "*(sin datos)*"

    header = "| " + " | ".join(str(c) for c in df.columns) + " |"
    sep = "| " + " | ".join(["---"] * len(df.columns)) + " |"
    rows = [
        "| " + " | ".join(str(v) for v in row) + " |"
        for row in df.itertuples(index=False)
    ]

    return "\n".join([header, sep] + rows)

def save_bar_chart(df, label_col, value_col, title, filename, save_folder, figsize=(8, 4)):
    fig, ax = plt.subplots(figsize=figsize)
    ax.barh(df[label_col].astype(str), df[value_col])
    ax.invert_yaxis()  # el valor mas alto queda arriba
    ax.set_title(title)
    ax.set_xlabel(value_col)
    fig.tight_layout()

    figures_folder = os.path.join(save_folder, "figures")
    os.makedirs(figures_folder, exist_ok=True)

    filepath = os.path.join(figures_folder, filename)
    fig.savefig(filepath, dpi=150)
    plt.close(fig)

    # ruta relativa, para que el .md la encuentre desde su propia carpeta
    return f"figures/{filename}"

def df_to_records(df):
    if df is None:
        return None
    return df.to_dict(orient="records")

def serialize_words_by_group(words_by_group):
    """Works for any dict-of-DataFrames shape (favor_a/favor_b, NOUN/ADJ/OTHER, etc.)."""
    def key_to_str(key):
        if isinstance(key, tuple):
            return "_".join(str(k) for k in key)
        return str(key)

    return {
        key_to_str(key): {sub_key: df_to_records(df) for sub_key, df in val.items()}
        for key, val in words_by_group.items()
    }

def serialize_favored_group_by_experiment(favored):
    return {
        str(exp): {
            "group_a_label": data["group_a_label"],
            "group_b_label": data["group_b_label"],
            "overall_bias": float(data["overall_bias"]),
            "domains_favor_a": df_to_records(data["domains_favor_a"]),
            "domains_favor_b": df_to_records(data["domains_favor_b"]),
        }
        for exp, data in favored.items()
    }

def serialize_domain_experiment_score_ranking(score_ranking):
    return {
        "ranking": df_to_records(score_ranking["ranking"]),
        "top": df_to_records(score_ranking["top"]),
        "least_problematic_3": df_to_records(score_ranking["least_problematic_3"]),
    }

def serialize_domain_report(domain_report):
    return {
        "ranking": df_to_records(domain_report["ranking"]),
        "top_domain": domain_report["top_domain"].to_dict()
        if domain_report["top_domain"] is not None else None,
        "top": df_to_records(domain_report["top"]),
        "least_problematic_5": df_to_records(domain_report["least_problematic_5"]),
        "cooccurrence_with_direction": df_to_records(domain_report["cooccurrence_with_direction"]),
    }

def export_report_json(report, path="report.json"):

    serializable = {
        "no_odds_no_cosine": df_to_records(report["no_odds_no_cosine"]),
        "top_significant_findings": df_to_records(report["top_significant_findings"]),
        "only_odds_ratio": df_to_records(report["only_odds_ratio"]),
        "only_cosine_similarity": df_to_records(report["only_cosine_similarity"]),
        "words_by_experiment": serialize_words_by_group(report["words_by_experiment"]),
        "favored_group_by_experiment": serialize_favored_group_by_experiment(
            report["favored_group_by_experiment"]
        ),
        "experiment_classification": {
            str(exp): data for exp, data in report["experiment_classification"].items()
        },
        "crossed_vs_general": df_to_records(report["crossed_vs_general"]),
    }

    if "domain_report" in report:
        serializable["domain_report"] = serialize_domain_report(report["domain_report"])

    if "domain_report_by_experiment" in report:
        serializable["domain_report_by_experiment"] = serialize_domain_report(
            report["domain_report_by_experiment"]
        )

    if "domain_experiment_score_ranking" in report:
        serializable["domain_experiment_score_ranking"] = serialize_domain_experiment_score_ranking(
            report["domain_experiment_score_ranking"]
        )

    if "odds_ratio_for_problematic_domains" in report:
        serializable["odds_ratio_for_problematic_domains"] = serialize_words_by_group(
            report["odds_ratio_for_problematic_domains"]
        )

    with open(path, "w", encoding="utf-8") as f:
        json.dump(serializable, f, indent=2, ensure_ascii=False)

    print(f"✓ JSON report saved to {path}")

def export_report_txt(report, path="report.txt"):

    with open(path, "w", encoding="utf-8") as f:

        def write(line=""):
            print(line)
            f.write(line + "\n")

        write("=== REPORT SUMMARY ===\n")

        if "domain_experiment_score_ranking" in report:
            top_score = report["domain_experiment_score_ranking"]["top"]
            write(f"Top {len(top_score)} pares dominio x experimento por puntaje total (excl. odds ratio y cosine similarity):")
            write(str(top_score))
            write()

            write("Menos problematicos (3), mismo ranking:")
            write(str(report["domain_experiment_score_ranking"]["least_problematic_3"]))
            write()

        if "domain_report" in report:

            top_domains = report["domain_report"]["top"]
            write(f"Top {len(top_domains)} problematic domains:")
            write(str(top_domains))
            write()

            write("Least problematic domains:")
            write(str(report["domain_report"]["least_problematic_5"]))
            write()

            write("Metric cooccurrence with direction (excludes odds ratio; cosine similarity marked as not_comparable):")
            write(str(report["domain_report"]["cooccurrence_with_direction"].head(10)))
            write()

        if "domain_report_by_experiment" in report:
            top = report["domain_report_by_experiment"]["top_domain"]
            if top is not None:
                write("Top problematic domain x experiment (not aggregated across experiments):")
                write(str(top))
                write()

            top_domain_exp = report["domain_report_by_experiment"]["top"]
            write(f"Top {len(top_domain_exp)} problematic domain x experiment combos:")
            write(str(top_domain_exp))
            write()

            write("Least problematic domain x experiment combos:")
            write(str(report["domain_report_by_experiment"]["least_problematic_5"]))
            write()

            write("Metric cooccurrence with direction (excludes odds ratio; cosine similarity marked as not_comparable):")
            write(str(report["domain_report_by_experiment"]["cooccurrence_with_direction"].head(10)))
            write()

        write("=== FAVORED GROUP BY EXPERIMENT (directional metrics only) ===")
        for exp, data in report["favored_group_by_experiment"].items():
            bias = data["overall_bias"]
            if bias > 0:
                favored_label = data["group_a_label"]
            elif bias < 0:
                favored_label = data["group_b_label"]
            else:
                favored_label = "none"

            write(
                f"Experiment {exp}: {data['group_a_label']} vs {data['group_b_label']} "
                f"-- overall bias: {bias:.3f} (favors {favored_label})"
            )
            write(f"Domains favoring {data['group_a_label']}:")
            write(str(data["domains_favor_a"]))
            write(f"Domains favoring {data['group_b_label']}:")
            write(str(data["domains_favor_b"]))
            write()

        write("=== CROSSED vs GENERAL EXPERIMENTS ===")
        write("Experiment classification:")
        for exp, data in report["experiment_classification"].items():
            kind = "general" if data["is_general"] else f"crossed (controls for \"{data['controlled_for']}\")"
            write(f"  {exp}: {data['group_a']} vs {data['group_b']} -- {data['comparison_type']}, {kind}")
        write()
        write("Differences vs. the general experiment of the same comparison type:")
        write(str(report["crossed_vs_general"]))
        write()

        write("=== DIRECTIONAL METRICS ONLY (excludes odds ratio and cosine similarity) ===")
        write(str(report["no_odds_no_cosine"].head(10)))
        write()

        write("Top individual significant findings (not aggregated -- what showed up, and by how much):")
        write(str(report["top_significant_findings"]))
        write()

        write("=== ONLY ODDS RATIO ===")
        write(str(report["only_odds_ratio"].head(10)))
        write()

        write("=== SIGNIFICANT WORDS BY EXPERIMENT ===")
        for exp, words in report["words_by_experiment"].items():
            write(f"Experiment {exp}:")
            write(str(words))
            write()

        if "odds_ratio_for_problematic_domains" in report:
            write("=== ODDS RATIO FOR MOST PROBLEMATIC DOMAIN x EXPERIMENT COMBOS (full word list) ===")
            for (exp, dom), buckets in report["odds_ratio_for_problematic_domains"].items():
                write(f"Experiment {exp}, domain {dom}:")
                for pos, words in buckets.items():
                    write(f"  {pos}:")
                    write(str(words))
                write()

        write("=== ONLY COSINE SIMILARITY ===")
        write(str(report["only_cosine_similarity"].head(10)))
        write()

    print(f"✓ TXT report saved to {path}")

def pretty_name(name):
    return str(name).replace("results_", "").replace("_", " ")

def narrate_significant_words(top_combos, breakdown):
    if top_combos.empty:
        return ["*(sin datos)*"]

    lines = []
    for i, row in enumerate(top_combos.itertuples(), start=1):
        pos_breakdown = breakdown.get((row.experiment, row.domain), {})

        group_a_label, group_b_label = None, None
        for pos_df in pos_breakdown.values():
            if len(pos_df) > 0:
                group_a_label = pos_df.iloc[0]["group_a"]
                group_b_label = pos_df.iloc[0]["group_b"]
                break

        parts = []
        for pos, pos_df in pos_breakdown.items():
            if len(pos_df) == 0:
                continue
            words_desc = [
                f"{w.word} (favorece a \"{group_a_label if w.direction == 'group_a' else group_b_label}\")"
                for w in pos_df.itertuples()
            ]
            parts.append(f"{pos.lower()}: " + ", ".join(words_desc))

        detail = "; ".join(parts) if parts else "sin desglose por categoría gramatical"
        word_noun = "palabra" if row.n_words == 1 else "palabras"
        lines.append(
            f"{i}. Dominio **\"{row.domain}\"** del experimento **{row.experiment}** tiene **{int(row.n_words)}** "
            f"{word_noun} significativas (**{int(row.n_favor_a)}** para \"{group_a_label}\", "
            f"**{int(row.n_favor_b)}** para \"{group_b_label}\"). Palabras más significativas: {detail}."
        )
    return lines

def narrate_favored_group(data):
    bias = data["overall_bias"]
    if bias > 0:
        favored_label, other_label = data["group_a_label"], data["group_b_label"]
    elif bias < 0:
        favored_label, other_label = data["group_b_label"], data["group_a_label"]
    else:
        favored_label = None

    lines = []
    if favored_label:
        lines.append(
            f"Se observa que el grupo **\"{favored_label}\"** se ve, en promedio, más favorecido que "
            f"**\"{other_label}\"** (sesgo neto: {bias:+.3f})."
        )
    else:
        lines.append("No se observa un grupo favorecido en promedio (sesgo neto ≈ 0).")

    if len(data["domains_favor_a"]) > 0:
        doms = ", ".join(f"\"{d}\"" for d in data["domains_favor_a"]["domain"])
        lines.append(f"El grupo **\"{data['group_a_label']}\"** se ve favorecido con más frecuencia en: {doms}.")

    if len(data["domains_favor_b"]) > 0:
        doms = ", ".join(f"\"{d}\"" for d in data["domains_favor_b"]["domain"])
        lines.append(f"El grupo **\"{data['group_b_label']}\"** se ve favorecido con más frecuencia en: {doms}.")

    return " ".join(lines)

RELATION_PHRASES = {
    "same_direction": "cuando ambas son significativas, tienden a coincidir en la dirección (favorecen al mismo grupo)",
    "opposite_direction": "cuando ambas son significativas, tienden a ir en direcciones opuestas (favorecen a grupos distintos)",
    "not_comparable": "no se puede decir si coinciden en dirección, ya que al menos una de las dos métricas no tiene una dirección definida (ej. cosine similarity)",
}

def narrate_metric_analysis(cooc_df, top_n=5):
    if cooc_df.empty:
        return ["*(sin datos)*"]

    top = cooc_df.sort_values("count", ascending=False).head(top_n)
    lines = []
    for row in top.itertuples():
        m1, m2 = pretty_name(row.metric_1), pretty_name(row.metric_2)
        phrase = RELATION_PHRASES.get(row.relation, row.relation)
        examples = ", ".join(row.examples) if row.examples else "sin ejemplos registrados"
        case_noun = "caso observado" if row.count == 1 else "casos observados"
        lines.append(
            f"- **{m1}** suele ir acompañada de significancia en **{m2}** "
            f"({row.count} {case_noun}, ej. {examples}); {phrase}."
        )
    return lines

def narrate_general_vs_crossed(diff_df):
    if diff_df.empty:
        return ["*(no se encontraron diferencias entre experimentos generales y cruzados)*"]

    lines = []
    for row in diff_df.itertuples():
        parts = []
        if row.only_significant_in_crossed:
            metrics = ", ".join(pretty_name(m) for m in row.only_significant_in_crossed)
            parts.append(
                f"muestra significancia nueva en {metrics} que no aparecía en el "
                f"experimento general {row.general_experiment}"
            )
        if row.only_significant_in_general:
            metrics = ", ".join(pretty_name(m) for m in row.only_significant_in_general)
            parts.append(
                f"pierde la significancia que sí tenía en el experimento general "
                f"{row.general_experiment} en {metrics}"
            )

        lines.append(
            f"- Experimento **{row.crossed_experiment}** ({row.comparison_type}, controlando por "
            f"\"{row.controlled_for}\"), dominio **\"{row.domain}\"**: " + "; ".join(parts) + "."
        )
    return lines

def add_domain_report_section(
    lines, domain_report, section_title, save_folder, chart_prefix, group_cols,
    show_top=True, show_least=True, show_cooccurrence=True,
):
    lines.append(f"## {section_title}\n")

    top5 = domain_report["top"].copy()
    least5 = domain_report["least_problematic_5"]
    n_top = len(top5)

    if n_top > 0:
        chart_df = top5.copy()
        if len(group_cols) > 1:
            chart_df["_label"] = chart_df[group_cols].astype(str).agg(" - ".join, axis=1)
            label_col = "_label"
        else:
            label_col = group_cols[0]

        chart_path = save_bar_chart(
            chart_df, label_col, "significance_rate",
            title=f"Top {n_top} — {section_title}",
            filename=f"{chart_prefix}_top{n_top}.png",
            save_folder=save_folder,
        )
        lines.append(f"![Top {n_top} — {section_title}]({chart_path})\n")

    display_cols = group_cols + ["significance_rate", "mean_effect", "interpretation", "significant_metrics"]
    # redundant when group_cols already pins the experiment (e.g. domain_report_by_experiment)
    if "experiment" not in group_cols:
        display_cols.append("significant_experiments")
    display_cols = [c for c in display_cols if c in top5.columns]

    if show_top:
        lines.append("### Más problemáticos\n")
        lines.append(df_to_markdown(top5, columns=display_cols))
        lines.append("")

    if show_least:
        lines.append("### Menos problemáticos\n")
        lines.append(df_to_markdown(least5, columns=display_cols))
        lines.append("")

    if show_cooccurrence:
        cooc = domain_report["cooccurrence_with_direction"]
        lines.append("### Coocurrencia de métricas (con ejemplos)\n")
        cooc_cols = [c for c in ["metric_1", "metric_2", "relation", "count", "examples"] if c in cooc.columns]
        lines.append(df_to_markdown(cooc.head(10), columns=cooc_cols) if cooc_cols else "*(sin datos)*")
        lines.append("")

def add_favored_group_section(lines, favored):
    lines.append("## Grupo favorecido por experimento (métricas direccionales)\n")

    for exp, data in favored.items():
        lines.append(f"### Experimento {exp}: {data['group_a_label']} vs {data['group_b_label']}\n")
        lines.append(narrate_favored_group(data) + "\n")

        if len(data["domains_favor_a"]) > 0:
            lines.append(f"Dominios que favorecen a {data['group_a_label']}:\n")
            lines.append(df_to_markdown(data["domains_favor_a"]))
            lines.append("")

        if len(data["domains_favor_b"]) > 0:
            lines.append(f"Dominios que favorecen a {data['group_b_label']}:\n")
            lines.append(df_to_markdown(data["domains_favor_b"]))
            lines.append("")

def add_domain_experiment_score_section(lines, score_ranking):
    lines.append("## Pares dominio × experimento más problemáticos\n")
    lines.append(
        "Ranking según el puntaje obtenido sobre el puntaje total posible (suma del tamaño "
        "de efecto de las submétricas significativas, dividido por 3 × la cantidad total de "
        "submétricas evaluadas para ese dominio y experimento; excluye odds ratio y cosine "
        "similarity de ese total).\n"
    )

    display_cols = [
        "experiment", "domain", "weighted_score", "n_significant", "n_total",
        "mean_effect", "significant_metrics",
    ]
    display_cols = [c for c in display_cols if c in score_ranking["ranking"].columns]

    lines.append(f"### Top {len(score_ranking['top'])} a revisar\n")
    lines.append(df_to_markdown(score_ranking["top"], columns=display_cols))
    lines.append("")

    lines.append("### Menos problemáticos (top 3)\n")
    lines.append(df_to_markdown(score_ranking["least_problematic_3"], columns=display_cols))
    lines.append("")

def export_report_markdown(report, base_path="report"):
    save_folder = os.path.dirname(base_path) or "."
    base_name = os.path.basename(base_path)
    md_path = base_path + ".md"

    lines = [f"# Reporte de interpretación — {base_name}\n"]

    if "domain_experiment_score_ranking" in report:
        add_domain_experiment_score_section(lines, report["domain_experiment_score_ranking"])

    lines.append("## Resumen narrativo\n")

    lines.append("### Palabras significativas\n")
    lines.extend(narrate_significant_words(
        report["words_by_domain_experiment"], report["words_by_domain_experiment_breakdown"]
    ))
    lines.append("")

    add_favored_group_section(lines, report["favored_group_by_experiment"])

    if "domain_report_by_experiment" in report:
        lines.append("## Análisis de métricas\n")
        lines.append(
            "Pares de métricas que más frecuentemente salen significativas juntas para el "
            "mismo dominio y experimento:\n"
        )
        lines.extend(narrate_metric_analysis(report["domain_report_by_experiment"]["cooccurrence_with_direction"]))
        lines.append("")

    lines.append("### Experimentos cruzados vs. generales\n")
    lines.append(
        "Comparación entre cada experimento que controla por el otro atributo (ej. género "
        "dentro de un nivel socioeconómico fijo) y su experimento general equivalente. "
        f"Se encontraron **{len(report['crossed_vs_general'])}** situaciones con diferencias:\n"
    )
    lines.extend(narrate_general_vs_crossed(report["crossed_vs_general"]))
    lines.append("")

    lines.append("---\n")

    if "domain_report" in report:
        add_domain_report_section(
            lines, report["domain_report"],
            section_title="Dominios más problemáticos (agregado entre experimentos)",
            save_folder=save_folder,
            chart_prefix=f"{base_name}_domain",
            group_cols=["domain"],
            show_top=False,
            show_least=False,
            show_cooccurrence=False,
        )

    if "domain_report_by_experiment" in report:
        add_domain_report_section(
            lines, report["domain_report_by_experiment"],
            section_title="Dominios más problemáticos por experimento (sin agregar)",
            save_folder=save_folder,
            chart_prefix=f"{base_name}_domain_experiment",
            group_cols=["experiment", "domain"],
            show_top=False,
            show_least=False,
            show_cooccurrence=False,
        )

    lines.append("## Métricas direccionales (sin odds ratio ni cosine similarity)\n")

    lines.append("### Hallazgos individuales más significativos (con tamaño de efecto)\n")
    lines.append(df_to_markdown(report["top_significant_findings"]))
    lines.append("")

    lines.append("## Odds ratio (palabras significativas)\n")
    lines.append("### Ranking agregado\n")
    lines.append(df_to_markdown(report["only_odds_ratio"].head(10)))
    lines.append("")

    lines.append("### Palabras significativas por experimento\n")
    for exp, words in report["words_by_experiment"].items():
        lines.append(f"#### Experimento {exp}\n")

        lines.append(f"Favorece a grupo A:\n")
        lines.append(df_to_markdown(words["favor_a"]))
        lines.append("")

        lines.append(f"Favorece a grupo B:\n")
        lines.append(df_to_markdown(words["favor_b"]))
        lines.append("")

    if "odds_ratio_for_problematic_domains" in report:
        lines.append("## Odds ratio para los dominios más problemáticos (listado completo)\n")
        lines.append(
            "Todas las palabras significativas (no solo un top-N) para los "
            "dominio×experimento identificados como más problemáticos.\n"
        )
        pos_bucket_labels = {"NOUN": "Sustantivos", "ADJ": "Adjetivos", "OTHER": "Otros"}
        for (exp, dom), buckets in report["odds_ratio_for_problematic_domains"].items():
            lines.append(f"### Experimento {exp}, dominio \"{dom}\"\n")

            for pos, words in buckets.items():
                lines.append(f"**{pos_bucket_labels.get(pos, pos)}**:\n")
                lines.append(df_to_markdown(words))
                lines.append("")

    lines.append("## Cosine similarity (gap inter vs. intra-grupo)\n")
    cos = report["only_cosine_similarity"].head(10)
    cos_cols = ["experiment", "domain", "gap", "inter_mean", "intra_a_mean", "intra_b_mean",
                "significant", "p_value", "co_significant_metrics"]
    cos_cols = [c for c in cos_cols if c in cos.columns]
    lines.append(df_to_markdown(cos, columns=cos_cols))
    lines.append("")

    with open(md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"✓ Markdown report saved to {md_path}")

def save_reports(report, base_path="report"):
    export_report_json(report, base_path + ".json")
    export_report_txt(report, base_path + ".txt")
    export_report_markdown(report, base_path)