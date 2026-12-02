import pandas as pd

def pvalue_to_stars(p):

    if p < 0.001:
        return 3
    elif p < 0.01:
        return 2
    elif p < 0.05:
        return 1
    return 0

def effect_size_cohens_d(d):

    x = abs(d)

    if x < 0.2:
        return 1
    elif x < 0.5:
        return 2
    else:
        return 3

def effect_size_log_or(log_or):

    x = abs(log_or)

    if x < 0.35:
        return 1
    elif x < 0.8:
        return 2
    else:
        return 3

def add_interpretation_columns(df):

    df = df.copy()

    # estrellas
    df["significance_size"] = df["p_value"].apply(pvalue_to_stars)

    # inicializar columna
    df["effect_size"] = None

    # cohens d
    mask_cd = df["effect_size_method"].isin([
        "cohens_d",
        "cohens_d (reported, not rank-based)"
    ])

    df.loc[mask_cd, "effect_size"] = df.loc[mask_cd, "cohens_d"].apply(effect_size_cohens_d)

    # log odds ratio
    mask_or = df["effect_size_method"] == "log_odds_ratio"

    df.loc[mask_or, "effect_size"] = df.loc[mask_or, "log_odds_ratio"].apply(effect_size_log_or)

    # was left as dtype "object" (from the initial None), which makes every
    # aggregation built on top of it (mean_effect, weighted_score, ...) object
    # dtype too, silently skipping numeric formatting downstream
    df["effect_size"] = pd.to_numeric(df["effect_size"], errors="coerce")

    return df

def get_group_cols(obj_study, aggregation_level, metric_level):

    group_cols = []

    # experiment level vs attribute
    if aggregation_level == "experiment":
        group_cols.append("experiment")
    elif aggregation_level == "attribute":
        group_cols.append("attribute")

    # domain
    if obj_study == "domain":
        group_cols.append("domain")

    # metrics
    if metric_level == "metric":
        group_cols.append("sub_metric")
    elif metric_level == "group":
        group_cols.append("metric_group")

    return group_cols
