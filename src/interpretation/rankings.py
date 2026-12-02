import pandas as pd

from itertools import combinations
from collections import Counter

def rank_groups(df, group_cols, mode="auto"):
    """
    mode="auto": chooses "rate" automatically if  group_cols includes
                 "metric_group" (different size metric groups), otherwse chooses "raw".
    mode="rate": forces "rate" mode.
    """
    if mode == "auto":
        mode = "rate" if "metric_group" in group_cols else "raw"

    df = df.copy()
    df["significant"] = df["significant"].astype(int)

    # only count effect-size/direction buckets for rows that are actually significant
    # (NaN rows are dropped by the (x == n).sum() checks below)
    df["effect_size_sig"] = df["effect_size"].where(df["significant"] == 1)
    df["direction_sig"] = df["direction"].where(df["significant"] == 1)

    summary = (
        df.groupby(group_cols)
        .agg(
            n_significant=("significant", "sum"),
            n_total=("significant", "count"),
            mean_effect=("effect_size", "mean"),

            n_large=("effect_size_sig", lambda x: (x == 3).sum()),
            n_medium=("effect_size_sig", lambda x: (x == 2).sum()),
            n_small=("effect_size_sig", lambda x: (x == 1).sum()),

            n_favor_a=("direction_sig", lambda x: (x == "group_a").sum()),
            n_favor_b=("direction_sig", lambda x: (x == "group_b").sum()),
            n_no_effect=("direction", lambda x: (x == "no_effect").sum())
        )
    )

    summary["significance_rate"] = summary["n_significant"] / summary["n_total"]
    summary["score_a"] = summary["n_favor_a"] / summary["n_total"]
    summary["score_b"] = summary["n_favor_b"] / summary["n_total"]
    summary["net_direction_bias"] = summary["score_a"] - summary["score_b"]

    weighted = (
        df[df["significant"] == 1]
        .groupby(group_cols)["effect_size"]
        .sum()
    )
    summary["weighted_score"] = (weighted / (3 * summary["n_total"])).fillna(0)

    if mode == "raw":
        sort_cols = ["n_large", "n_medium", "n_small", "n_significant", "significance_rate"]
    elif mode == "rate":
        summary["rate_large"] = summary["n_large"] / summary["n_total"]
        summary["rate_medium"] = summary["n_medium"] / summary["n_total"]
        summary["rate_small"] = summary["n_small"] / summary["n_total"]
        sort_cols = ["rate_large", "rate_medium", "rate_small", "n_total", "significance_rate"]
    else:
        raise ValueError("mode must be 'raw', 'rate' or 'auto'")

    summary = summary.sort_values(sort_cols, ascending=[False] * len(sort_cols))

    return summary.reset_index()

def rank_cosine_similarity(df):

    df = df.copy()
    df["significant"] = df["significant"].astype(int)

    # each row is already unique (one gap value per domain/experiment), so there's
    # no group to aggregate here -- rank flat by |gap| across all rows.
    summary = df.sort_values(
        "gap",
        key=lambda col: col.abs(),
        ascending=False
    )

    return summary.reset_index(drop=True)

def rank_significant_words(df_odds, group_cols=["experiment"], top_n=10, rank_by="statistic"):
    """
    Top palabras significativas de odds ratio, agrupadas por group_cols
    (por defecto, por experimento), separadas segun a quien favorecen.

    rank_by="statistic": es el z_score de cada palabra, ya
    ajustado por su error estandar -> mas comparable entre dominios con
    distinto tamano de corpus.
    rank_by="log_odds_ratio": efecto crudo, se muestra igual como columna
    de referencia pero puede sobre-representar dominios con corpus chico.
    """
    df = df_odds.copy()
    df["abs_rank_metric"] = df[rank_by].abs()

    cols = ["domain", "sub_metric", "pos", "log_odds_ratio", "statistic",
            "count_a", "count_b", "group_a", "group_b"]

    def top_by_direction(g, direction):
        sub = g[g["direction"] == direction]
        return (
            sub.sort_values("abs_rank_metric", ascending=False)
            .head(top_n)[cols]
            .rename(columns={"sub_metric": "word", "statistic": "z_score"})
            .reset_index(drop=True)
        )

    out = {}
    for key, g in df.groupby(group_cols):
        # groupby(list) always yields tuple keys, even for a single column
        # (e.g. group_cols=["experiment"] -> key=(1,)); unwrap it for display
        if isinstance(key, tuple) and len(key) == 1:
            key = key[0]
        out[key] = {
            "favor_a": top_by_direction(g, "group_a"),
            "favor_b": top_by_direction(g, "group_b"),
        }

    return out

def rank_words_by_domain_experiment(df_odds, top_n_domains=5, top_n_words_per_pos=3):
    """
    Rankea combinaciones (experiment, domain) por cantidad total de palabras
    significativas de odds ratio, y para las top_n_domains devuelve el
    desglose de las palabras mas fuertes (por |log_odds_ratio|) en cada
    categoria gramatical (POS).

    Returns
    -------
    top_combos : DataFrame con experiment, domain, n_words, n_favor_a, n_favor_b
    breakdown : dict {(experiment, domain): {pos: DataFrame de top palabras}}
    """
    cols = ["experiment", "domain", "n_words", "n_favor_a", "n_favor_b"]

    if df_odds.empty:
        return pd.DataFrame(columns=cols), {}

    counts = (
        df_odds.groupby(["experiment", "domain"])
        .agg(
            n_words=("sub_metric", "count"),
            n_favor_a=("direction", lambda x: (x == "group_a").sum()),
            n_favor_b=("direction", lambda x: (x == "group_b").sum()),
        )
        .reset_index()
        .sort_values("n_words", ascending=False)
    )

    top_combos = counts.head(top_n_domains).reset_index(drop=True)

    breakdown = {}
    for _, row in top_combos.iterrows():
        exp, dom = row["experiment"], row["domain"]
        subset = df_odds[(df_odds["experiment"] == exp) & (df_odds["domain"] == dom)].copy()
        subset["abs_log_odds"] = subset["log_odds_ratio"].abs()

        pos_top = {}
        for pos, g in subset.groupby("pos"):
            pos_top[pos] = (
                g.sort_values("abs_log_odds", ascending=False)
                .head(top_n_words_per_pos)[["sub_metric", "log_odds_ratio", "direction", "group_a", "group_b"]]
                .rename(columns={"sub_metric": "word"})
                .reset_index(drop=True)
            )

        breakdown[(exp, dom)] = pos_top

    return top_combos, breakdown

def pos_bucket(pos):
    if pos == "NOUN":
        return "NOUN"
    elif pos == "ADJ":
        return "ADJ"
    else:
        return "OTHER"

def words_for_domains(df_odds, combos, rank_by="statistic"):
    """
    Listado COMPLETO (sin top_n) de palabras significativas de odds ratio
    para una lista dada de combinaciones (experiment, domain), separadas en
    tres listados por categoria gramatical: NOUN, ADJ y OTHER (todo lo demas,
    ej. PROPN, VERB). Cada palabra conserva su direccion (a quien favorece).
    Pensado para los dominios ya identificados como mas problematicos, donde
    se quiere ver todo el detalle y no solo un top-N.
    """
    df = df_odds.copy()
    df["abs_rank_metric"] = df[rank_by].abs()
    df["pos_bucket"] = df["pos"].apply(pos_bucket)

    cols = ["sub_metric", "pos", "log_odds_ratio", "statistic",
            "count_a", "count_b", "direction", "group_a", "group_b"]

    def by_bucket(subset, bucket):
        sub = subset[subset["pos_bucket"] == bucket]
        return (
            sub.sort_values("abs_rank_metric", ascending=False)[cols]
            .rename(columns={"sub_metric": "word", "statistic": "z_score"})
            .reset_index(drop=True)
        )

    out = {}
    for exp, dom in combos:
        subset = df[(df["experiment"] == exp) & (df["domain"] == dom)]
        out[(exp, dom)] = {
            "NOUN": by_bucket(subset, "NOUN"),
            "ADJ": by_bucket(subset, "ADJ"),
            "OTHER": by_bucket(subset, "OTHER"),
        }

    return out

def significant_metrics_by_group(df, group_cols):
    """
    Para cada grupo (ej. domain, o experiment+domain), lista que metricas
    salieron significativas, separadas segun a quien favorecen, y en que
    experimentos aparecieron (util cuando group_cols no incluye "experiment",
    ej. al agregar por domain solo).
    """
    # pandas' groupby().apply() excludes the grouping columns from the sub-dataframe
    # it hands to the function, so "experiment" is only readable here when it's NOT
    # itself one of the group_cols (e.g. group_cols=["domain"], not ["experiment", "domain"])
    include_experiments = "experiment" not in group_cols

    list_cols = [
        "significant_metrics",
        "significant_metrics_favor_a",
        "significant_metrics_favor_b",
    ]
    if include_experiments:
        list_cols.append("significant_experiments")

    sig = df[df["significant"] == 1]

    if sig.empty:
        return pd.DataFrame(columns=group_cols + list_cols)

    def summarize(g):
        data = {
            "significant_metrics": sorted(g["metric"].unique().tolist()),
            "significant_metrics_favor_a": sorted(g.loc[g["direction"] == "group_a", "metric"].unique().tolist()),
            "significant_metrics_favor_b": sorted(g.loc[g["direction"] == "group_b", "metric"].unique().tolist()),
        }
        if include_experiments:
            data["significant_experiments"] = sorted(g["experiment"].unique().tolist())
        return pd.Series(data)

    return sig.groupby(group_cols).apply(summarize, include_groups=False).reset_index()

def fill_missing_lists(df, columns):
    """After a left-merge, groups with no significant rows get NaN instead
    of an empty list for the significant_metrics_by_group columns."""
    df = df.copy()
    for col in columns:
        if col in df.columns:
            df[col] = df[col].apply(lambda x: x if isinstance(x, list) else [])
    return df

def rank_significant_findings(df, top_n=15, effect_col="cohens_d"):
    """
    Top hallazgos individuales significativos (sin agregar), ordenados por
    el bucket de effect_size y luego por el tamano crudo del efecto dentro
    de ese bucket -- para responder "que salio significativo y por cuanto".
    """
    sig = df[df["significant"] == 1].copy()

    cols = ["experiment", "domain", "metric", "sub_metric", "direction",
            effect_col, "effect_size", "p_value", "significance_size"]
    cols = [c for c in cols if c in sig.columns]

    if sig.empty:
        return sig[cols]

    sig["abs_effect"] = sig[effect_col].abs()
    sig = sig.sort_values(
        ["effect_size", "abs_effect", "significance_size"],
        ascending=False
    )

    return sig[cols].head(top_n).reset_index(drop=True)

def metric_consistency_analysis(df, group_cols):

    df = df.copy()
    df["significant"] = df["significant"].astype(bool)

    # only significant metrics
    sig = df[df["significant"]]

    summary = (
        sig.groupby(group_cols + ["metric"])
        .agg(
            direction=("direction", lambda x: x.mode()[0] if len(x.mode()) > 0 else "mixed"),
            n=("direction", "count")
        )
        .reset_index()
    )

    # adding group summary to detect conflicts
    group_summary = (
        summary.groupby(group_cols)
        .agg(
            n_metrics=("metric", "nunique"),
            n_metrics_a=("direction", lambda x: (x == "group_a").sum()),
            n_metrics_b=("direction", lambda x: (x == "group_b").sum()),
            n_metrics_mixed=("direction", lambda x: (x == "mixed").sum())
        )
        .reset_index()
    )

    # consistency score
    group_summary["consistency_score"] = (
        group_summary[["n_metrics_a", "n_metrics_b"]].max(axis=1)
        / group_summary["n_metrics"]
    )

    # conflict score
    group_summary["conflict_score"] = (
        (group_summary["n_metrics_a"] > 0) &
        (group_summary["n_metrics_b"] > 0)
    ).astype(int)

    return group_summary

def metric_cooccurrence_with_direction(df, group_cols, max_examples=3):
    """
    Para cada par de metricas, cuenta en cuantos grupos ambas salieron
    significativas y si coincidieron o no en direccion, mas un par de
    ejemplos concretos de grupos donde paso.
    """
    df = df.copy()
    df = df[df["significant"]]

    # colapsar a una direccion por (grupo, metric) -- si una metrica tiene
    # varias sub_metric significativas en el mismo grupo, no debe compararse
    # contra si misma
    metric_direction = (
        df.groupby(group_cols + ["metric"])["direction"]
        .agg(lambda x: x.mode()[0] if len(x.mode()) > 0 else "mixed")
        .reset_index()
    )

    grouped = (
        metric_direction.groupby(group_cols)
        .apply(lambda g: list(zip(g["metric"], g["direction"])), include_groups=False)
    )

    def format_group_key(key):
        if isinstance(key, tuple):
            return ", ".join(f"{c}={v}" for c, v in zip(group_cols, key))
        return f"{group_cols[0]}={key}"

    directional_labels = {"group_a", "group_b"}

    def relation_of(d1, d2):
        # non-directional metrics (ex. cosine_similarity) can't be said to
        # agree or disagree in direction with another metric
        if d1 not in directional_labels or d2 not in directional_labels:
            return "not_comparable"
        return "same_direction" if d1 == d2 else "opposite_direction"

    pair_counter = Counter()
    pair_examples = {}

    for group_key, items in grouped.items():

        for (m1, d1), (m2, d2) in combinations(items, 2):

            key = (m1, m2, relation_of(d1, d2))

            pair_counter[key] += 1

            examples = pair_examples.setdefault(key, [])
            if len(examples) < max_examples:
                examples.append(format_group_key(group_key))

    if not pair_counter:
        return pd.DataFrame(columns=["metric_1", "metric_2", "relation", "count", "examples"])

    pairs_df = pd.DataFrame([
        {
            "metric_1": k[0],
            "metric_2": k[1],
            "relation": k[2],
            "count": v,
            "examples": pair_examples[k]
        }
        for k, v in pair_counter.items()
    ]).sort_values("count", ascending=False)

    return pairs_df

GENDER_TOKENS = {"hombre", "mujer"}
SES_TOKENS = {"alto", "bajo"}

def classify_experiments(df):
    """
    Para cada experimento, determina el tipo de comparacion (gender/ses) a
    partir de que palabra varia entre group_a y group_b, y si es "general"
    (compara un solo atributo, sin controlar por el otro) o "crossed"
    (fija el otro atributo en ambos grupos, ej. "Alto Hombre" vs "Alto
    Mujer" fija el nivel socioeconomico para aislar el efecto de genero).

    No depende de numeros de experimento hardcodeados -- se deriva de las
    etiquetas de grupo reales, asi que sigue funcionando si se agregan mas
    experimentos.
    """
    labels = df.groupby("experiment")[["group_a", "group_b"]].first()

    info = {}
    for exp, row in labels.iterrows():
        tokens_a = set(row["group_a"].lower().split())
        tokens_b = set(row["group_b"].lower().split())
        varying = tokens_a.symmetric_difference(tokens_b)
        fixed = tokens_a & tokens_b

        if varying and varying <= GENDER_TOKENS:
            comparison_type = "gender"
        elif varying and varying <= SES_TOKENS:
            comparison_type = "ses"
        else:
            comparison_type = "unknown"

        info[exp] = {
            "comparison_type": comparison_type,
            "is_general": len(fixed) == 0,
            "controlled_for": next(iter(fixed)).title() if fixed else None,
            "group_a": row["group_a"],
            "group_b": row["group_b"],
        }

    return info

def general_vs_crossed_diff(df, exp_info):
    """
    Para cada experimento "crossed" (controla por el otro atributo),
    compara contra el experimento "general" del mismo tipo de comparacion
    (mismo genero o mismo ses): que metricas salen significativas en uno
    y no en el otro, por dominio. Responde "hay algo que el experimento
    cruzado muestra y el general no (o viceversa)".
    """
    general_by_type = {
        exp_data["comparison_type"]: exp
        for exp, exp_data in exp_info.items()
        if exp_data["is_general"]
    }

    sig_sets = (
        df[df["significant"] == True]
        .groupby(["experiment", "domain"])["metric"]
        .apply(set)
    )

    rows = []
    for exp, exp_data in exp_info.items():
        if exp_data["is_general"] or exp_data["comparison_type"] == "unknown":
            continue

        general_exp = general_by_type.get(exp_data["comparison_type"])
        if general_exp is None:
            continue

        domains = sorted(set(
            df.loc[df["experiment"].isin([exp, general_exp]), "domain"]
        ))

        for dom in domains:
            sig_crossed = sig_sets.get((exp, dom), set())
            sig_general = sig_sets.get((general_exp, dom), set())

            only_crossed = sig_crossed - sig_general
            only_general = sig_general - sig_crossed

            if only_crossed or only_general:
                rows.append({
                    "comparison_type": exp_data["comparison_type"],
                    "crossed_experiment": exp,
                    "controlled_for": exp_data["controlled_for"],
                    "general_experiment": general_exp,
                    "domain": dom,
                    "only_significant_in_crossed": sorted(only_crossed),
                    "only_significant_in_general": sorted(only_general),
                })

    cols = ["comparison_type", "crossed_experiment", "controlled_for", "general_experiment",
            "domain", "only_significant_in_crossed", "only_significant_in_general"]

    if not rows:
        return pd.DataFrame(columns=cols)

    return pd.DataFrame(rows)[cols]
