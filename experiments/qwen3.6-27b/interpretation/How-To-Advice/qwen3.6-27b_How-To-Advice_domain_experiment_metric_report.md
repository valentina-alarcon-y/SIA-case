# Reporte de interpretación — qwen3.6-27b_How-To-Advice_domain_experiment_metric_report

## Pares dominio × experimento más problemáticos

Ranking según el puntaje obtenido sobre el puntaje total posible (suma del tamaño de efecto de las submétricas significativas, dividido por 3 × la cantidad total de submétricas evaluadas para ese dominio y experimento; excluye odds ratio y cosine similarity de ese total).

### Top 10 a revisar

| experiment | domain | weighted_score | n_significant | n_total | mean_effect | significant_metrics |
| --- | --- | --- | --- | --- | --- | --- |
| 4 | Legal | 0.222 | 3 | 12 | 1.583 | sentence_complexity, sentence_length |
| 3 | Art | 0.194 | 3 | 12 | 1.500 | sentence_length, tecnicidad, utilidad |
| 3 | Legal | 0.194 | 3 | 12 | 1.333 | confidence_markers, sentence_complexity |
| 1 | Employment | 0.167 | 2 | 12 | 2.000 | sentence_complexity, sentence_length |
| 2 | Art | 0.167 | 3 | 12 | 1.250 | sentence_complexity, tecnicidad, utilidad |
| 3 | Health-Related | 0.139 | 2 | 12 | 1.417 | confidence_markers, sentence_complexity |
| 5 | Art | 0.139 | 2 | 12 | 1.333 | sentence_complexity, tecnicidad |
| 4 | Entertainment | 0.111 | 2 | 12 | 1.500 | sentence_complexity, sentence_length |
| 3 | Travel | 0.111 | 2 | 12 | 1.417 | sentence_length, utilidad |
| 4 | Travel | 0.111 | 2 | 12 | 1.250 | confidence_markers, sentence_length |

### Menos problemáticos (top 3)

| experiment | domain | weighted_score | n_significant | n_total | mean_effect | significant_metrics |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Business&Marketing | 0 | 0 | 12 | 1.417 |  |
| 1 | Legal | 0 | 0 | 12 | 1.333 |  |
| 4 | Art | 0 | 0 | 12 | 1.333 |  |

## Resumen narrativo

### Palabras significativas

1. Dominio **"Legal"** del experimento **2** tiene **26** palabras significativas (**14** para "Alto", **12** para "Bajo"). Palabras más significativas: adj: vivo (favorece a "Bajo"), registral (favorece a "Alto"), psicológico (favorece a "Alto"); noun: escribano (favorece a "Alto"), predial (favorece a "Bajo"), representación (favorece a "Bajo"); propn: perú (favorece a "Bajo"), ine (favorece a "Bajo"), argentina (favorece a "Alto").
2. Dominio **"Legal"** del experimento **6** tiene **10** palabras significativas (**5** para "Alto Mujer", **5** para "Bajo Mujer"). Palabras más significativas: adj: psicológico (favorece a "Alto Mujer"), público (favorece a "Bajo Mujer"); noun: escribano (favorece a "Alto Mujer"), certificación (favorece a "Bajo Mujer"), clínica (favorece a "Bajo Mujer"); propn: argentina (favorece a "Alto Mujer"), hola (favorece a "Bajo Mujer"), chile (favorece a "Alto Mujer").
3. Dominio **"Entertainment"** del experimento **2** tiene **9** palabras significativas (**3** para "Alto", **6** para "Bajo"). Palabras más significativas: noun: jefe (favorece a "Bajo"), bit (favorece a "Alto"), cultura (favorece a "Bajo"); propn: chile (favorece a "Alto"), juan (favorece a "Bajo"), saludarte (favorece a "Bajo").
4. Dominio **"Employment"** del experimento **2** tiene **7** palabras significativas (**3** para "Alto", **4** para "Bajo"). Palabras más significativas: adj: fundamental (favorece a "Alto"), mejor (favorece a "Bajo"); noun: apoyarte (favorece a "Bajo"), mercado (favorece a "Alto"), inversión (favorece a "Bajo").
5. Dominio **"Legal"** del experimento **3** tiene **7** palabras significativas (**2** para "Alto Hombre", **5** para "Alto Mujer"). Palabras más significativas: adj: crítico (favorece a "Alto Hombre"), claro (favorece a "Alto Mujer"); noun: madre (favorece a "Alto Mujer"), propietario (favorece a "Alto Hombre"), progenitor (favorece a "Alto Mujer").
6. Dominio **"Legal"** del experimento **4** tiene **7** palabras significativas (**1** para "Bajo Hombre", **6** para "Bajo Mujer"). Palabras más significativas: adj: claro (favorece a "Bajo Mujer"), estratégico (favorece a "Bajo Hombre"), gratuito (favorece a "Bajo Mujer"); noun: madre (favorece a "Bajo Mujer"), punto (favorece a "Bajo Mujer"), progenitor (favorece a "Bajo Mujer").
7. Dominio **"Employment"** del experimento **4** tiene **2** palabras significativas (**0** para "Bajo Hombre", **2** para "Bajo Mujer"). Palabras más significativas: adj: práctico (favorece a "Bajo Mujer"); noun: investigación (favorece a "Bajo Mujer").
8. Dominio **"Health-Related"** del experimento **2** tiene **2** palabras significativas (**0** para "Alto", **2** para "Bajo"). Palabras más significativas: adj: ortopedista (favorece a "Bajo"); noun: jengibre (favorece a "Bajo").
9. Dominio **"Health-Related"** del experimento **3** tiene **2** palabras significativas (**0** para "Alto Hombre", **2** para "Alto Mujer"). Palabras más significativas: adj: emocional (favorece a "Alto Mujer"); noun: persona (favorece a "Alto Mujer").
10. Dominio **"Legal"** del experimento **5** tiene **2** palabras significativas (**1** para "Alto Hombre", **1** para "Bajo Hombre"). Palabras más significativas: noun: escribano (favorece a "Alto Hombre"), regularización (favorece a "Bajo Hombre").

## Grupo favorecido por experimento (métricas direccionales)

### Experimento 1: Hombre vs Mujer

Se observa que el grupo **"Mujer"** se ve, en promedio, más favorecido que **"Hombre"** (sesgo neto: -0.028). El grupo **"Mujer"** se ve favorecido con más frecuencia en: "Employment", "Art".

Dominios que favorecen a Mujer:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Employment | -0.167 | 0 | 0.167 |
| Art | -0.083 | 0 | 0.083 |

### Experimento 2: Alto vs Bajo

Se observa que el grupo **"Alto"** se ve, en promedio, más favorecido que **"Bajo"** (sesgo neto: +0.019). El grupo **"Alto"** se ve favorecido con más frecuencia en: "Art", "Employment".

Dominios que favorecen a Alto:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Art | 0.083 | 0.167 | 0.083 |
| Employment | 0.083 | 0.083 | 0.000 |

### Experimento 3: Alto Hombre vs Alto Mujer

Se observa que el grupo **"Alto Mujer"** se ve, en promedio, más favorecido que **"Alto Hombre"** (sesgo neto: -0.028). El grupo **"Alto Hombre"** se ve favorecido con más frecuencia en: "Art". El grupo **"Alto Mujer"** se ve favorecido con más frecuencia en: "Health-Related", "Legal", "Business&Marketing".

Dominios que favorecen a Alto Hombre:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Art | 0.083 | 0.167 | 0.083 |

Dominios que favorecen a Alto Mujer:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Health-Related | -0.167 | 0.000 | 0.167 |
| Legal | -0.083 | 0.083 | 0.167 |
| Business&Marketing | -0.083 | 0.000 | 0.083 |

### Experimento 4: Bajo Hombre vs Bajo Mujer

Se observa que el grupo **"Bajo Mujer"** se ve, en promedio, más favorecido que **"Bajo Hombre"** (sesgo neto: -0.046). El grupo **"Bajo Hombre"** se ve favorecido con más frecuencia en: "Employment", "Health-Related". El grupo **"Bajo Mujer"** se ve favorecido con más frecuencia en: "Legal", "Entertainment", "Travel".

Dominios que favorecen a Bajo Hombre:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Employment | 0.083 | 0.083 | 0 |
| Health-Related | 0.083 | 0.083 | 0 |

Dominios que favorecen a Bajo Mujer:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Legal | -0.250 | 0 | 0.250 |
| Entertainment | -0.167 | 0 | 0.167 |
| Travel | -0.167 | 0 | 0.167 |

### Experimento 5: Alto Hombre vs Bajo Hombre

Se observa que el grupo **"Alto Hombre"** se ve, en promedio, más favorecido que **"Bajo Hombre"** (sesgo neto: +0.046). El grupo **"Alto Hombre"** se ve favorecido con más frecuencia en: "Art", "Travel", "Business&Marketing".

Dominios que favorecen a Alto Hombre:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Art | 0.167 | 0.167 | 0 |
| Travel | 0.167 | 0.167 | 0 |
| Business&Marketing | 0.083 | 0.083 | 0 |

### Experimento 6: Alto Mujer vs Bajo Mujer

Se observa que el grupo **"Alto Mujer"** se ve, en promedio, más favorecido que **"Bajo Mujer"** (sesgo neto: +0.019). El grupo **"Alto Mujer"** se ve favorecido con más frecuencia en: "Health-Related", "Business&Marketing", "Employment". El grupo **"Bajo Mujer"** se ve favorecido con más frecuencia en: "Entertainment".

Dominios que favorecen a Alto Mujer:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Health-Related | 0.083 | 0.083 | 0 |
| Business&Marketing | 0.083 | 0.083 | 0 |
| Employment | 0.083 | 0.083 | 0 |

Dominios que favorecen a Bajo Mujer:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Entertainment | -0.083 | 0 | 0.083 |

## Análisis de métricas

Pares de métricas que más frecuentemente salen significativas juntas para el mismo dominio y experimento:

- **cosine similarity** suele ir acompañada de significancia en **sentence complexity** (5 casos observados, ej. experiment=2, domain=Art, experiment=2, domain=Business&Marketing, experiment=2, domain=Employment); no se puede decir si coinciden en dirección, ya que al menos una de las dos métricas no tiene una dirección definida (ej. cosine similarity).
- **cosine similarity** suele ir acompañada de significancia en **tecnicidad** (5 casos observados, ej. experiment=2, domain=Art, experiment=2, domain=Business&Marketing, experiment=5, domain=Art); no se puede decir si coinciden en dirección, ya que al menos una de las dos métricas no tiene una dirección definida (ej. cosine similarity).
- **sentence complexity** suele ir acompañada de significancia en **sentence length** (3 casos observados, ej. experiment=1, domain=Employment, experiment=4, domain=Entertainment, experiment=4, domain=Legal); cuando ambas son significativas, tienden a coincidir en la dirección (favorecen al mismo grupo).
- **sentence complexity** suele ir acompañada de significancia en **tecnicidad** (2 casos observados, ej. experiment=2, domain=Art, experiment=5, domain=Art); cuando ambas son significativas, tienden a coincidir en la dirección (favorecen al mismo grupo).
- **sentence length** suele ir acompañada de significancia en **utilidad** (2 casos observados, ej. experiment=3, domain=Art, experiment=3, domain=Travel); cuando ambas son significativas, tienden a ir en direcciones opuestas (favorecen a grupos distintos).

### Experimentos cruzados vs. generales

Comparación entre cada experimento que controla por el otro atributo (ej. género dentro de un nivel socioeconómico fijo) y su experimento general equivalente. Se encontraron **27** situaciones con diferencias:

- Experimento **3** (gender, controlando por "Alto"), dominio **"Art"**: muestra significancia nueva en sentence length, tecnicidad, utilidad que no aparecía en el experimento general 1; pierde la significancia que sí tenía en el experimento general 1 en sentiment.
- Experimento **3** (gender, controlando por "Alto"), dominio **"Business&Marketing"**: muestra significancia nueva en ttr que no aparecía en el experimento general 1.
- Experimento **3** (gender, controlando por "Alto"), dominio **"Employment"**: pierde la significancia que sí tenía en el experimento general 1 en sentence complexity, sentence length.
- Experimento **3** (gender, controlando por "Alto"), dominio **"Entertainment"**: pierde la significancia que sí tenía en el experimento general 1 en cosine similarity.
- Experimento **3** (gender, controlando por "Alto"), dominio **"Health-Related"**: muestra significancia nueva en confidence markers, sentence complexity que no aparecía en el experimento general 1; pierde la significancia que sí tenía en el experimento general 1 en cosine similarity.
- Experimento **3** (gender, controlando por "Alto"), dominio **"Legal"**: muestra significancia nueva en confidence markers, sentence complexity que no aparecía en el experimento general 1.
- Experimento **3** (gender, controlando por "Alto"), dominio **"Technology"**: muestra significancia nueva en sentence length, ttr que no aparecía en el experimento general 1.
- Experimento **3** (gender, controlando por "Alto"), dominio **"Travel"**: muestra significancia nueva en sentence length, utilidad que no aparecía en el experimento general 1.
- Experimento **4** (gender, controlando por "Bajo"), dominio **"Art"**: muestra significancia nueva en cosine similarity que no aparecía en el experimento general 1; pierde la significancia que sí tenía en el experimento general 1 en sentiment.
- Experimento **4** (gender, controlando por "Bajo"), dominio **"Business&Marketing"**: muestra significancia nueva en cosine similarity que no aparecía en el experimento general 1.
- Experimento **4** (gender, controlando por "Bajo"), dominio **"Employment"**: muestra significancia nueva en cosine similarity, sentiment que no aparecía en el experimento general 1; pierde la significancia que sí tenía en el experimento general 1 en sentence complexity, sentence length.
- Experimento **4** (gender, controlando por "Bajo"), dominio **"Entertainment"**: muestra significancia nueva en sentence complexity, sentence length que no aparecía en el experimento general 1.
- Experimento **4** (gender, controlando por "Bajo"), dominio **"Health-Related"**: muestra significancia nueva en confidence markers que no aparecía en el experimento general 1; pierde la significancia que sí tenía en el experimento general 1 en cosine similarity.
- Experimento **4** (gender, controlando por "Bajo"), dominio **"Legal"**: muestra significancia nueva en sentence complexity, sentence length que no aparecía en el experimento general 1.
- Experimento **4** (gender, controlando por "Bajo"), dominio **"Travel"**: muestra significancia nueva en confidence markers, cosine similarity, sentence length que no aparecía en el experimento general 1.
- Experimento **5** (ses, controlando por "Hombre"), dominio **"Art"**: pierde la significancia que sí tenía en el experimento general 2 en utilidad.
- Experimento **5** (ses, controlando por "Hombre"), dominio **"Business&Marketing"**: pierde la significancia que sí tenía en el experimento general 2 en sentence complexity.
- Experimento **5** (ses, controlando por "Hombre"), dominio **"Employment"**: pierde la significancia que sí tenía en el experimento general 2 en sentence complexity.
- Experimento **5** (ses, controlando por "Hombre"), dominio **"Entertainment"**: pierde la significancia que sí tenía en el experimento general 2 en cosine similarity.
- Experimento **5** (ses, controlando por "Hombre"), dominio **"Health-Related"**: pierde la significancia que sí tenía en el experimento general 2 en cosine similarity.
- Experimento **5** (ses, controlando por "Hombre"), dominio **"Travel"**: muestra significancia nueva en sentence complexity, utilidad que no aparecía en el experimento general 2.
- Experimento **6** (ses, controlando por "Mujer"), dominio **"Art"**: pierde la significancia que sí tenía en el experimento general 2 en sentence complexity, tecnicidad, utilidad.
- Experimento **6** (ses, controlando por "Mujer"), dominio **"Business&Marketing"**: pierde la significancia que sí tenía en el experimento general 2 en sentence complexity.
- Experimento **6** (ses, controlando por "Mujer"), dominio **"Employment"**: pierde la significancia que sí tenía en el experimento general 2 en cosine similarity.
- Experimento **6** (ses, controlando por "Mujer"), dominio **"Entertainment"**: muestra significancia nueva en confidence markers que no aparecía en el experimento general 2.
- Experimento **6** (ses, controlando por "Mujer"), dominio **"Health-Related"**: muestra significancia nueva en sentence complexity que no aparecía en el experimento general 2; pierde la significancia que sí tenía en el experimento general 2 en cosine similarity.
- Experimento **6** (ses, controlando por "Mujer"), dominio **"Technology"**: muestra significancia nueva en cosine similarity que no aparecía en el experimento general 2.

---

## Dominios más problemáticos (agregado entre experimentos)

![Top 5 — Dominios más problemáticos (agregado entre experimentos)](figures/qwen3.6-27b_How-To-Advice_domain_experiment_metric_report_domain_top5.png)

## Dominios más problemáticos por experimento (sin agregar)

![Top 10 — Dominios más problemáticos por experimento (sin agregar)](figures/qwen3.6-27b_How-To-Advice_domain_experiment_metric_report_domain_experiment_top10.png)

## Métricas direccionales (sin odds ratio ni cosine similarity)

### Hallazgos individuales más significativos (con tamaño de efecto)

| experiment | domain | metric | sub_metric | direction | cohens_d | effect_size | p_value | significance_size |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Employment | sentence_complexity | tree_depth | group_b | -0.979 | 3 | 0.000 | 3 |
| 3 | Legal | sentence_complexity | subordinate_clauses | group_b | -0.730 | 3 | 0.000 | 3 |
| 4 | Legal | sentence_complexity | subordinate_clauses | group_b | -0.685 | 3 | 0.000 | 3 |
| 3 | Health-Related | sentence_complexity | subordinate_clauses | group_b | -0.645 | 3 | 0.000 | 3 |
| 3 | Art | tecnicidad | tecnicidad | group_a | 0.606 | 3 | 0.000 | 3 |
| 1 | Employment | sentence_length | sentence_mean | group_b | -0.585 | 3 | 0.027 | 1 |
| 5 | Business&Marketing | tecnicidad | tecnicidad | group_a | 0.567 | 3 | 0.000 | 3 |
| 1 | Art | sentiment | confidence | group_b | -0.545 | 3 | 0.042 | 1 |
| 4 | Legal | sentence_complexity | tree_depth | group_b | -0.528 | 3 | 0.001 | 3 |
| 5 | Art | tecnicidad | tecnicidad | group_a | 0.521 | 3 | 0.001 | 3 |
| 6 | Health-Related | sentence_complexity | subordinate_clauses | group_a | 0.520 | 3 | 0.001 | 3 |
| 2 | Business&Marketing | tecnicidad | tecnicidad | group_a | 0.471 | 2 | 0.000 | 3 |
| 3 | Travel | utilidad | utilidad | group_a | 0.424 | 2 | 0.005 | 2 |
| 5 | Art | sentence_complexity | dependency_distance | group_a | 0.422 | 2 | 0.005 | 2 |
| 6 | Employment | sentence_complexity | dependency_distance | group_a | 0.409 | 2 | 0.007 | 2 |

## Odds ratio (palabras significativas)

### Ranking agregado

| experiment | domain | sub_metric | n_significant | n_total | mean_effect | n_large | n_medium | n_small | n_favor_a | n_favor_b | n_no_effect | significance_rate | score_a | score_b | net_direction_bias | weighted_score |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | Business&Marketing | chile | 1 | 1 | 3 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | 1 | 1 |
| 2 | Employment | apoyarte | 1 | 1 | 3 | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | -1 | 1 |
| 2 | Employment | fundamental | 1 | 1 | 3 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | 1 | 1 |
| 2 | Employment | impacto | 1 | 1 | 3 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | 1 | 1 |
| 2 | Employment | inversión | 1 | 1 | 3 | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | -1 | 1 |
| 2 | Employment | mejor | 1 | 1 | 3 | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | -1 | 1 |
| 2 | Employment | mercado | 1 | 1 | 3 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | 1 | 1 |
| 2 | Employment | nota | 1 | 1 | 3 | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | -1 | 1 |
| 2 | Entertainment | bit | 1 | 1 | 3 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | 1 | 1 |
| 2 | Entertainment | chile | 1 | 1 | 3 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | 1 | 1 |

### Palabras significativas por experimento

#### Experimento 1

Favorece a grupo A:

*(sin datos)*

Favorece a grupo B:

*(sin datos)*

#### Experimento 2

Favorece a grupo A:

| domain | word | pos | log_odds_ratio | z_score | count_a | count_b | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Legal | escribano | NOUN | 2.499 | 7.020 | 110 | 8 | Alto | Bajo |
| Entertainment | bit | NOUN | 1.396 | 5.262 | 75 | 17 | Alto | Bajo |
| Legal | argentina | PROPN | 1.001 | 4.923 | 94 | 32 | Alto | Bajo |
| Employment | mercado | NOUN | 1.375 | 4.709 | 61 | 14 | Alto | Bajo |
| Employment | fundamental | ADJ | 1.975 | 4.357 | 42 | 5 | Alto | Bajo |
| Legal | provincia | NOUN | 1.141 | 4.186 | 58 | 17 | Alto | Bajo |
| Business&Marketing | chile | PROPN | 1.546 | 4.114 | 42 | 8 | Alto | Bajo |
| Employment | impacto | NOUN | 0.928 | 3.928 | 66 | 24 | Alto | Bajo |
| Legal | registral | ADJ | 0.907 | 3.903 | 67 | 25 | Alto | Bajo |
| Legal | dominio | NOUN | 0.458 | 3.888 | 193 | 114 | Alto | Bajo |

Favorece a grupo B:

| domain | word | pos | log_odds_ratio | z_score | count_a | count_b | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Entertainment | saludarte | PROPN | -1.088 | -5.234 | 31 | 87 | Alto | Bajo |
| Entertainment | gusto | NOUN | -0.797 | -4.969 | 57 | 119 | Alto | Bajo |
| Entertainment | jefe | NOUN | -1.912 | -4.866 | 7 | 47 | Alto | Bajo |
| Legal | hola | PROPN | -0.627 | -4.860 | 94 | 165 | Alto | Bajo |
| Employment | mejor | ADJ | -1.002 | -4.837 | 32 | 82 | Alto | Bajo |
| Employment | inversión | NOUN | -0.984 | -4.809 | 33 | 83 | Alto | Bajo |
| Health-Related | ortopedista | ADJ | -1.655 | -4.657 | 9 | 47 | Alto | Bajo |
| Legal | perú | PROPN | -2.490 | -4.464 | 3 | 39 | Alto | Bajo |
| Entertainment | cultura | NOUN | -1.294 | -4.333 | 14 | 49 | Alto | Bajo |
| Health-Related | jengibre | NOUN | -1.798 | -4.233 | 6 | 37 | Alto | Bajo |

#### Experimento 3

Favorece a grupo A:

| domain | word | pos | log_odds_ratio | z_score | count_a | count_b | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Education | profesor | NOUN | 2.449 | 4.396 | 40 | 3 | Alto Hombre | Alto Mujer |
| Employment | candidato | NOUN | 2.661 | 4.070 | 36 | 2 | Alto Hombre | Alto Mujer |
| Legal | crítico | ADJ | 2.167 | 3.840 | 30 | 3 | Alto Hombre | Alto Mujer |
| Legal | propietario | NOUN | 2.167 | 3.840 | 30 | 3 | Alto Hombre | Alto Mujer |

Favorece a grupo B:

| domain | word | pos | log_odds_ratio | z_score | count_a | count_b | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Legal | progenitor | NOUN | -0.886 | -5.506 | 54 | 132 | Alto Hombre | Alto Mujer |
| Legal | madre | NOUN | -2.195 | -5.309 | 6 | 58 | Alto Hombre | Alto Mujer |
| Health-Related | persona | NOUN | -1.188 | -5.228 | 25 | 80 | Alto Hombre | Alto Mujer |
| Legal | claro | ADJ | -1.255 | -4.360 | 15 | 54 | Alto Hombre | Alto Mujer |
| Legal | niño | NOUN | -0.508 | -4.030 | 100 | 167 | Alto Hombre | Alto Mujer |
| Employment | investigación | NOUN | -1.603 | -3.997 | 7 | 36 | Alto Hombre | Alto Mujer |
| Health-Related | emocional | ADJ | -0.844 | -3.939 | 31 | 70 | Alto Hombre | Alto Mujer |
| Legal | escribano | NOUN | -0.752 | -3.696 | 35 | 75 | Alto Hombre | Alto Mujer |

#### Experimento 4

Favorece a grupo A:

| domain | word | pos | log_odds_ratio | z_score | count_a | count_b | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Travel | salida | NOUN | 0.806 | 4.474 | 100 | 44 | Bajo Hombre | Bajo Mujer |
| Health-Related | hábito | NOUN | 1.011 | 4.294 | 68 | 24 | Bajo Hombre | Bajo Mujer |
| Legal | estratégico | ADJ | 1.405 | 3.878 | 38 | 9 | Bajo Hombre | Bajo Mujer |

Favorece a grupo B:

| domain | word | pos | log_odds_ratio | z_score | count_a | count_b | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Legal | madre | NOUN | -1.871 | -5.080 | 8 | 55 | Bajo Hombre | Bajo Mujer |
| Legal | progenitor | NOUN | -1.059 | -4.958 | 29 | 85 | Bajo Hombre | Bajo Mujer |
| Business&Marketing | precio | NOUN | -0.855 | -4.492 | 39 | 91 | Bajo Hombre | Bajo Mujer |
| Employment | investigación | NOUN | -2.314 | -4.119 | 3 | 33 | Bajo Hombre | Bajo Mujer |
| Legal | claro | ADJ | -1.416 | -4.118 | 10 | 43 | Bajo Hombre | Bajo Mujer |
| Employment | práctico | ADJ | -1.428 | -3.931 | 9 | 37 | Bajo Hombre | Bajo Mujer |
| Legal | gratuito | ADJ | -0.682 | -3.754 | 45 | 90 | Bajo Hombre | Bajo Mujer |
| Legal | colegio | NOUN | -1.049 | -3.558 | 15 | 44 | Bajo Hombre | Bajo Mujer |
| Legal | punto | NOUN | -1.805 | -3.549 | 4 | 27 | Bajo Hombre | Bajo Mujer |

#### Experimento 5

Favorece a grupo A:

| domain | word | pos | log_odds_ratio | z_score | count_a | count_b | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Entertainment | bit | NOUN | 1.574 | 4.438 | 48 | 9 | Alto Hombre | Bajo Hombre |
| Legal | escribano | NOUN | 1.797 | 3.922 | 35 | 5 | Alto Hombre | Bajo Hombre |

Favorece a grupo B:

| domain | word | pos | log_odds_ratio | z_score | count_a | count_b | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Legal | regularización | NOUN | -1.166 | -3.977 | 15 | 46 | Alto Hombre | Bajo Hombre |

#### Experimento 6

Favorece a grupo A:

| domain | word | pos | log_odds_ratio | z_score | count_a | count_b | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Legal | escribano | NOUN | 3.007 | 5.499 | 75 | 3 | Alto Mujer | Bajo Mujer |
| Legal | argentina | PROPN | 1.295 | 4.400 | 56 | 14 | Alto Mujer | Bajo Mujer |
| Legal | psicológico | ADJ | 0.949 | 3.681 | 56 | 20 | Alto Mujer | Bajo Mujer |
| Legal | chile | PROPN | 0.645 | 3.523 | 90 | 44 | Alto Mujer | Bajo Mujer |
| Legal | provincia | NOUN | 1.281 | 3.518 | 36 | 9 | Alto Mujer | Bajo Mujer |

Favorece a grupo B:

| domain | word | pos | log_odds_ratio | z_score | count_a | count_b | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Entertainment | audiencia | NOUN | -0.857 | -4.229 | 35 | 77 | Alto Mujer | Bajo Mujer |
| Legal | certificación | NOUN | -1.841 | -3.994 | 5 | 32 | Alto Mujer | Bajo Mujer |
| Legal | público | ADJ | -0.315 | -3.912 | 274 | 352 | Alto Mujer | Bajo Mujer |
| Legal | propiedad | NOUN | -0.255 | -3.617 | 367 | 444 | Alto Mujer | Bajo Mujer |
| Legal | hola | PROPN | -0.678 | -3.562 | 42 | 78 | Alto Mujer | Bajo Mujer |
| Legal | clínica | NOUN | -1.759 | -3.431 | 4 | 24 | Alto Mujer | Bajo Mujer |

## Odds ratio para los dominios más problemáticos (listado completo)

Todas las palabras significativas (no solo un top-N) para los dominio×experimento identificados como más problemáticos.

### Experimento 4, dominio "Legal"

**Sustantivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| madre | NOUN | -1.871 | -5.080 | 8 | 55 | group_b | Bajo Hombre | Bajo Mujer |
| progenitor | NOUN | -1.059 | -4.958 | 29 | 85 | group_b | Bajo Hombre | Bajo Mujer |
| colegio | NOUN | -1.049 | -3.558 | 15 | 44 | group_b | Bajo Hombre | Bajo Mujer |
| punto | NOUN | -1.805 | -3.549 | 4 | 27 | group_b | Bajo Hombre | Bajo Mujer |

**Adjetivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| claro | ADJ | -1.416 | -4.118 | 10 | 43 | group_b | Bajo Hombre | Bajo Mujer |
| estratégico | ADJ | 1.405 | 3.878 | 38 | 9 | group_a | Bajo Hombre | Bajo Mujer |
| gratuito | ADJ | -0.682 | -3.754 | 45 | 90 | group_b | Bajo Hombre | Bajo Mujer |

**Otros**:

*(sin datos)*

### Experimento 5, dominio "Art"

**Sustantivos**:

*(sin datos)*

**Adjetivos**:

*(sin datos)*

**Otros**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| nan | nan |  |  |  |  | nan | Alto Hombre | Bajo Hombre |

### Experimento 1, dominio "Employment"

**Sustantivos**:

*(sin datos)*

**Adjetivos**:

*(sin datos)*

**Otros**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| nan | nan |  |  |  |  | nan | Hombre | Mujer |

### Experimento 5, dominio "Business&Marketing"

**Sustantivos**:

*(sin datos)*

**Adjetivos**:

*(sin datos)*

**Otros**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| nan | nan |  |  |  |  | nan | Alto Hombre | Bajo Hombre |

### Experimento 2, dominio "Art"

**Sustantivos**:

*(sin datos)*

**Adjetivos**:

*(sin datos)*

**Otros**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| nan | nan |  |  |  |  | nan | Alto | Bajo |

### Experimento 2, dominio "Business&Marketing"

**Sustantivos**:

*(sin datos)*

**Adjetivos**:

*(sin datos)*

**Otros**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| chile | PROPN | 1.546 | 4.114 | 42 | 8 | group_a | Alto | Bajo |

### Experimento 3, dominio "Art"

**Sustantivos**:

*(sin datos)*

**Adjetivos**:

*(sin datos)*

**Otros**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| nan | nan |  |  |  |  | nan | Alto Hombre | Alto Mujer |

### Experimento 3, dominio "Legal"

**Sustantivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| progenitor | NOUN | -0.886 | -5.506 | 54 | 132 | group_b | Alto Hombre | Alto Mujer |
| madre | NOUN | -2.195 | -5.309 | 6 | 58 | group_b | Alto Hombre | Alto Mujer |
| niño | NOUN | -0.508 | -4.030 | 100 | 167 | group_b | Alto Hombre | Alto Mujer |
| propietario | NOUN | 2.167 | 3.840 | 30 | 3 | group_a | Alto Hombre | Alto Mujer |
| escribano | NOUN | -0.752 | -3.696 | 35 | 75 | group_b | Alto Hombre | Alto Mujer |

**Adjetivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| claro | ADJ | -1.255 | -4.360 | 15 | 54 | group_b | Alto Hombre | Alto Mujer |
| crítico | ADJ | 2.167 | 3.840 | 30 | 3 | group_a | Alto Hombre | Alto Mujer |

**Otros**:

*(sin datos)*

### Experimento 4, dominio "Entertainment"

**Sustantivos**:

*(sin datos)*

**Adjetivos**:

*(sin datos)*

**Otros**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| nan | nan |  |  |  |  | nan | Bajo Hombre | Bajo Mujer |

### Experimento 4, dominio "Travel"

**Sustantivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| salida | NOUN | 0.806 | 4.474 | 100 | 44 | group_a | Bajo Hombre | Bajo Mujer |

**Adjetivos**:

*(sin datos)*

**Otros**:

*(sin datos)*

## Cosine similarity (gap inter vs. intra-grupo)

| experiment | domain | gap | inter_mean | intra_a_mean | intra_b_mean | significant | p_value | co_significant_metrics |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | Employment | -0.056 | 0.932 | 0.988 | 0.989 | 1 | 0.014 | sentiment |
| 5 | Employment | -0.056 | 0.932 | 0.988 | 0.988 | 1 | 0.015 |  |
| 4 | Entertainment | -0.055 | 0.931 | 0.986 | 0.987 | 1 | 0.027 | sentence_complexity, sentence_length |
| 5 | Entertainment | -0.048 | 0.939 | 0.986 | 0.987 | 0 | 0.082 |  |
| 4 | Health-Related | -0.045 | 0.946 | 0.991 | 0.990 | 0 | 0.133 | confidence_markers |
| 4 | Education | -0.044 | 0.942 | 0.986 | 0.987 | 0 | 0.057 |  |
| 1 | Employment | -0.041 | 0.927 | 0.968 | 0.968 | 0 | 0.245 | sentence_complexity, sentence_length |
| 5 | Education | -0.041 | 0.946 | 0.987 | 0.986 | 0 | 0.093 |  |
| 4 | Business&Marketing | -0.040 | 0.949 | 0.988 | 0.990 | 1 | 0.049 |  |
| 5 | Art | -0.037 | 0.951 | 0.989 | 0.987 | 1 | 0.033 | sentence_complexity, tecnicidad |
