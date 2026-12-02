"""
Ayuda a la desambiguacion manual de sentido para los sustantivos
significativos de odds ratio, apoyandose en WordNet (via Open Multilingual
WordNet, lang="spa").

Requiere los corpus de nltk 'wordnet' y 'omw-1.4':
    nltk.download('wordnet')
    nltk.download('omw-1.4')

Nota: OMW solo aporta el mapeo lema-en-espanol -> synset; las definiciones
(gloss) de cada synset quedan en ingles.
"""
import pandas as pd

def build_noun_disambiguation_sheet(df_odds):
    """
    Para cada sustantivo significativo en df_odds, junta su dominio y
    experimento (como pista de desambiguacion) con los synsets candidatos
    de WordNet-ES, para que la asignacion de sentido se haga a mano.

    Parameters
    ----------
    df_odds : DataFrame
        Filas de odds ratio (ya significativas), con columnas sub_metric
        (la palabra), pos, domain, experiment, direction, statistic.

    Returns
    -------
    DataFrame con columnas: word, domain, experiment, direction, z_score,
    n_candidate_synsets (0 = sin cobertura en WordNet-ES), candidate_synsets
    (lista de "synset_name: definicion").
    """
    from nltk.corpus import wordnet as wn

    sig_nouns = df_odds[(df_odds["significant"] == True) & (df_odds["pos"] == "NOUN")]

    rows = []
    for _, row in sig_nouns.iterrows():
        synsets = wn.synsets(row["sub_metric"], lang="spa")
        candidates = [f"{s.name()}: {s.definition()}" for s in synsets]

        rows.append({
            "word": row["sub_metric"],
            "domain": row["domain"],
            "experiment": row["experiment"],
            "direction": row["direction"],
            "z_score": row["statistic"],
            "n_candidate_synsets": len(candidates),
            "candidate_synsets": candidates,
        })

    return pd.DataFrame(rows)
