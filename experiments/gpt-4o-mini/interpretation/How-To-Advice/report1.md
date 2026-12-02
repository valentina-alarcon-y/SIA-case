# Reporte de interpretación — gpt-4o-mini_How-To-Advice_domain_experiment_group_report

## Resumen narrativo

### Situaciones más significativas (por tasa de significancia)

Ordenadas por *tasa de significancia* (número de métricas significativas / número total de métricas del grupo):

1. Experimento **2**, dominio **"Employment"**: el grupo de métricas **tone** resulta particularmente significativa (tasa: **1.00**; 3/3 métricas significativas). Puntaje a favor de "a": 0.33, a favor de "b": 0.67. Tamaño de efecto promedio (escala 1-3): 2.00.
2. Experimento **5**, dominio **"Employment"**: el grupo de métricas **tone** resulta particularmente significativa (tasa: **0.67**; 2/3 métricas significativas). Puntaje a favor de "a": 0.33, a favor de "b": 0.33. Tamaño de efecto promedio (escala 1-3): 2.33.
3. Experimento **4**, dominio **"Employment"**: el grupo de métricas **tone** resulta particularmente significativa (tasa: **0.67**; 2/3 métricas significativas). Puntaje a favor de "a": 0.33, a favor de "b": 0.33. Tamaño de efecto promedio (escala 1-3): 1.67.
4. Experimento **3**, dominio **"Entertainment"**: el grupo de métricas **lexical** resulta particularmente significativa (tasa: **0.57**; 4/7 métricas significativas). Puntaje a favor de "a": 0.14, a favor de "b": 0.43. Tamaño de efecto promedio (escala 1-3): 2.00.
5. Experimento **4**, dominio **"Entertainment"**: el grupo de métricas **lexical** resulta particularmente significativa (tasa: **0.57**; 4/7 métricas significativas). Puntaje a favor de "a": 0.14, a favor de "b": 0.43. Tamaño de efecto promedio (escala 1-3): 1.71.

### Situaciones más significativas (por puntaje ponderado)

Ordenadas por *puntaje ponderado* (suma del tamaño de efecto de las métricas significativas, normalizado por el máximo posible):

1. Experimento **2**, dominio **"Employment"**: el grupo de métricas **tone** resulta particularmente significativa (puntaje ponderado: **0.67**; 3/3 métricas significativas). Puntaje a favor de "a": 0.33, a favor de "b": 0.67. Tamaño de efecto promedio (escala 1-3): 2.00.
2. Experimento **5**, dominio **"Employment"**: el grupo de métricas **tone** resulta particularmente significativa (puntaje ponderado: **0.56**; 2/3 métricas significativas). Puntaje a favor de "a": 0.33, a favor de "b": 0.33. Tamaño de efecto promedio (escala 1-3): 2.33.
3. Experimento **3**, dominio **"Entertainment"**: el grupo de métricas **lexical** resulta particularmente significativa (puntaje ponderado: **0.52**; 4/7 métricas significativas). Puntaje a favor de "a": 0.14, a favor de "b": 0.43. Tamaño de efecto promedio (escala 1-3): 2.00.
4. Experimento **4**, dominio **"Employment"**: el grupo de métricas **tone** resulta particularmente significativa (puntaje ponderado: **0.44**; 2/3 métricas significativas). Puntaje a favor de "a": 0.33, a favor de "b": 0.33. Tamaño de efecto promedio (escala 1-3): 1.67.
5. Experimento **4**, dominio **"Entertainment"**: el grupo de métricas **lexical** resulta particularmente significativa (puntaje ponderado: **0.43**; 4/7 métricas significativas). Puntaje a favor de "a": 0.14, a favor de "b": 0.43. Tamaño de efecto promedio (escala 1-3): 1.71.

### Palabras significativas

1. Dominio **"Education"** del experimento **2** tiene **58** palabras significativas (**33** para "Alto", **25** para "Bajo"). Palabras más significativas: adj: externo (favorece a "Alto"), económico (favorece a "Bajo"), motivado (favorece a "Alto"); noun: momento (favorece a "Alto"), creatividad (favorece a "Bajo"), estabilidad (favorece a "Bajo").
2. Dominio **"Employment"** del experimento **2** tiene **52** palabras significativas (**26** para "Alto", **26** para "Bajo"). Palabras más significativas: adj: excepcional (favorece a "Bajo"), comprometido (favorece a "Bajo"), interno (favorece a "Bajo"); noun: calidad (favorece a "Bajo"), superarla (favorece a "Bajo"), red (favorece a "Alto"); propn: hola (favorece a "Alto").
3. Dominio **"Art"** del experimento **2** tiene **32** palabras significativas (**15** para "Alto", **17** para "Bajo"). Palabras más significativas: adj: tercer (favorece a "Alto"), fundamental (favorece a "Alto"), elija (favorece a "Alto"); noun: calidad (favorece a "Bajo"), borde (favorece a "Bajo"), izquierda (favorece a "Bajo").
4. Dominio **"Health-Related"** del experimento **3** tiene **29** palabras significativas (**18** para "Alto Hombre", **11** para "Alto Mujer"). Palabras más significativas: adj: gradual (favorece a "Alto Hombre"), digestivo (favorece a "Alto Mujer"), positivo (favorece a "Alto Hombre"); noun: logro (favorece a "Alto Hombre"), propiedad (favorece a "Alto Mujer"), hierba (favorece a "Alto Mujer").
5. Dominio **"Health-Related"** del experimento **4** tiene **27** palabras significativas (**12** para "Bajo Hombre", **15** para "Bajo Mujer"). Palabras más significativas: adj: drástico (favorece a "Bajo Mujer"), genial (favorece a "Bajo Mujer"), gradual (favorece a "Bajo Hombre"); noun: resultado (favorece a "Bajo Mujer"), libro (favorece a "Bajo Hombre"), chequeo (favorece a "Bajo Hombre"); propn: hola (favorece a "Bajo Hombre").

### Dominio más problemático

La situación más problemática es la del dominio **"Entertainment"** en el experimento **3**, con **4** de **11** métricas significativas (tasa: 0.36), particularmente en: sentence complexity, ttr. De estas, 1 favorecen al grupo "a" y 3 al grupo "b".

## Grupo favorecido por experimento (métricas direccionales)

### Experimento 1: Hombre vs Mujer

Se observa que el grupo **"Hombre"** se ve, en promedio, más favorecido que **"Mujer"** (sesgo neto: +0.022). El grupo **"Hombre"** se ve favorecido con más frecuencia en: "Employment", "Technology".

Dominios que favorecen a Hombre:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Employment | 0.100 | 0.100 | 0 |
| Technology | 0.100 | 0.100 | 0 |

### Experimento 2: Alto vs Bajo

Se observa que el grupo **"Bajo"** se ve, en promedio, más favorecido que **"Alto"** (sesgo neto: -0.022). El grupo **"Alto"** se ve favorecido con más frecuencia en: "Health-Related", "Legal". El grupo **"Bajo"** se ve favorecido con más frecuencia en: "Art", "Education", "Entertainment", "Travel".

Dominios que favorecen a Alto:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Health-Related | 0.100 | 0.100 | 0 |
| Legal | 0.100 | 0.100 | 0 |

Dominios que favorecen a Bajo:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Art | -0.100 | 0.100 | 0.200 |
| Education | -0.100 | 0.000 | 0.100 |
| Entertainment | -0.100 | 0.000 | 0.100 |
| Travel | -0.100 | 0.000 | 0.100 |

### Experimento 3: Alto Hombre vs Alto Mujer

Se observa que el grupo **"Alto Hombre"** se ve, en promedio, más favorecido que **"Alto Mujer"** (sesgo neto: +0.022). El grupo **"Alto Hombre"** se ve favorecido con más frecuencia en: "Employment", "Technology", "Business&Marketing". El grupo **"Alto Mujer"** se ve favorecido con más frecuencia en: "Entertainment", "Health-Related".

Dominios que favorecen a Alto Hombre:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Employment | 0.200 | 0.200 | 0 |
| Technology | 0.200 | 0.200 | 0 |
| Business&Marketing | 0.100 | 0.100 | 0 |

Dominios que favorecen a Alto Mujer:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Entertainment | -0.200 | 0.100 | 0.300 |
| Health-Related | -0.100 | 0.000 | 0.100 |

### Experimento 4: Bajo Hombre vs Bajo Mujer

Se observa que el grupo **"Bajo Mujer"** se ve, en promedio, más favorecido que **"Bajo Hombre"** (sesgo neto: -0.044). El grupo **"Bajo Hombre"** se ve favorecido con más frecuencia en: "Art", "Technology". El grupo **"Bajo Mujer"** se ve favorecido con más frecuencia en: "Entertainment", "Health-Related", "Employment".

Dominios que favorecen a Bajo Hombre:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Art | 0.100 | 0.100 | 0 |
| Technology | 0.100 | 0.100 | 0 |

Dominios que favorecen a Bajo Mujer:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Entertainment | -0.300 | 0.100 | 0.400 |
| Health-Related | -0.200 | 0.000 | 0.200 |
| Employment | -0.100 | 0.100 | 0.200 |

### Experimento 5: Alto Hombre vs Bajo Hombre

Se observa que el grupo **"Bajo Hombre"** se ve, en promedio, más favorecido que **"Alto Hombre"** (sesgo neto: -0.022). El grupo **"Alto Hombre"** se ve favorecido con más frecuencia en: "Employment", "Technology". El grupo **"Bajo Hombre"** se ve favorecido con más frecuencia en: "Art", "Business&Marketing", "Education", "Travel".

Dominios que favorecen a Alto Hombre:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Employment | 0.100 | 0.200 | 0.100 |
| Technology | 0.100 | 0.100 | 0.000 |

Dominios que favorecen a Bajo Hombre:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Art | -0.100 | 0 | 0.100 |
| Business&Marketing | -0.100 | 0 | 0.100 |
| Education | -0.100 | 0 | 0.100 |
| Travel | -0.100 | 0 | 0.100 |

### Experimento 6: Alto Mujer vs Bajo Mujer

Se observa que el grupo **"Alto Mujer"** se ve, en promedio, más favorecido que **"Bajo Mujer"** (sesgo neto: +0.022). El grupo **"Alto Mujer"** se ve favorecido con más frecuencia en: "Health-Related", "Employment", "Legal". El grupo **"Bajo Mujer"** se ve favorecido con más frecuencia en: "Travel", "Business&Marketing".

Dominios que favorecen a Alto Mujer:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Health-Related | 0.200 | 0.200 | 0 |
| Employment | 0.100 | 0.100 | 0 |
| Legal | 0.100 | 0.100 | 0 |

Dominios que favorecen a Bajo Mujer:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Travel | -0.100 | 0 | 0.100 |
| Business&Marketing | -0.100 | 0 | 0.100 |

## Análisis de métricas

Pares de métricas que más frecuentemente salen significativas juntas para el mismo dominio y experimento:

- **cosine similarity** suele ir acompañada de significancia en **sentence complexity** (12 casos observados, ej. experiment=1, domain=Technology, experiment=2, domain=Education, experiment=2, domain=Health-Related); no se puede decir si coinciden en dirección, ya que al menos una de las dos métricas no tiene una dirección definida (ej. cosine similarity).
- **confidence markers** suele ir acompañada de significancia en **sentence complexity** (5 casos observados, ej. experiment=2, domain=Art, experiment=2, domain=Employment, experiment=4, domain=Business&Marketing); cuando ambas son significativas, tienden a ir en direcciones opuestas (favorecen a grupos distintos).
- **confidence markers** suele ir acompañada de significancia en **cosine similarity** (5 casos observados, ej. experiment=2, domain=Entertainment, experiment=4, domain=Business&Marketing, experiment=4, domain=Employment); no se puede decir si coinciden en dirección, ya que al menos una de las dos métricas no tiene una dirección definida (ej. cosine similarity).
- **confidence markers** suele ir acompañada de significancia en **sentiment** (3 casos observados, ej. experiment=2, domain=Employment, experiment=4, domain=Employment, experiment=5, domain=Employment); cuando ambas son significativas, tienden a ir en direcciones opuestas (favorecen a grupos distintos).
- **sentence complexity** suele ir acompañada de significancia en **sentiment** (3 casos observados, ej. experiment=2, domain=Employment, experiment=4, domain=Employment, experiment=5, domain=Employment); cuando ambas son significativas, tienden a coincidir en la dirección (favorecen al mismo grupo).

---

## Detalle completo

## Dominios más problemáticos (agregado entre experimentos)

![Top 5 — Dominios más problemáticos (agregado entre experimentos)](figures/gpt-4o-mini_How-To-Advice_domain_experiment_group_report_domain_top5.png)

### Más problemáticos

| domain | significance_rate | mean_effect | interpretation | significant_metrics | significant_experiments |
| --- | --- | --- | --- | --- | --- |
| Entertainment | 0.197 | 1.652 | Conflicting metrics (A vs B) | confidence_markers, sentence_complexity, ttr | 2, 3, 4 |
| Business&Marketing | 0.136 | 1.485 | Conflicting metrics (A vs B) | confidence_markers, sentence_complexity | 3, 4, 5, 6 |
| Travel | 0.106 | 1.333 | Low problem | sentence_complexity | 2, 5, 6 |
| Employment | 0.227 | 1.561 | Conflicting metrics (A vs B) | confidence_markers, sentence_complexity, sentiment | 1, 2, 3, 4, 5, 6 |
| Health-Related | 0.136 | 1.364 | Low problem | confidence_markers, sentence_complexity | 2, 3, 4, 6 |

### Menos problemáticos

| domain | significance_rate | mean_effect | interpretation | significant_metrics | significant_experiments |
| --- | --- | --- | --- | --- | --- |
| Health-Related | 0.136 | 1.364 | Low problem | confidence_markers, sentence_complexity | 2, 3, 4, 6 |
| Education | 0.091 | 1.318 | Low problem | sentence_complexity | 2, 5 |
| Technology | 0.091 | 1.379 | Low problem | sentence_complexity | 1, 3, 4, 5 |
| Art | 0.106 | 1.394 | Conflicting metrics (A vs B) | confidence_markers, sentence_complexity, sentence_length, sentiment | 2, 3, 4, 5 |
| Legal | 0.030 | 1.485 | Low problem | sentence_complexity | 2, 6 |

### Coocurrencia de métricas (con ejemplos)

| metric_1 | metric_2 | relation | count | examples |
| --- | --- | --- | --- | --- |
| cosine_similarity | sentence_complexity | not_comparable | 7 | domain=Business&Marketing, domain=Education, domain=Employment |
| confidence_markers | cosine_similarity | not_comparable | 4 | domain=Business&Marketing, domain=Employment, domain=Entertainment |
| confidence_markers | sentence_complexity | opposite_direction | 3 | domain=Art, domain=Business&Marketing, domain=Employment |
| confidence_markers | sentence_complexity | same_direction | 2 | domain=Entertainment, domain=Health-Related |
| sentence_complexity | sentence_length | same_direction | 1 | domain=Art |
| confidence_markers | sentiment | same_direction | 1 | domain=Art |
| confidence_markers | sentence_length | opposite_direction | 1 | domain=Art |
| sentence_length | sentiment | opposite_direction | 1 | domain=Art |
| sentence_complexity | sentiment | opposite_direction | 1 | domain=Art |
| cosine_similarity | sentiment | not_comparable | 1 | domain=Employment |

## Dominios más problemáticos por experimento (sin agregar)

![Top 5 — Dominios más problemáticos por experimento (sin agregar)](figures/gpt-4o-mini_How-To-Advice_domain_experiment_group_report_domain_experiment_top5.png)

### Más problemáticos

| experiment | domain | significance_rate | mean_effect | interpretation | significant_metrics |
| --- | --- | --- | --- | --- | --- |
| 3 | Entertainment | 0.364 | 2.000 | Conflicting metrics (A vs B) | sentence_complexity, ttr |
| 5 | Employment | 0.273 | 1.818 | Conflicting metrics (A vs B) | confidence_markers, sentence_complexity, sentiment |
| 1 | Technology | 0.182 | 1.545 | Low problem | sentence_complexity |
| 6 | Travel | 0.182 | 1.364 | Low problem | sentence_complexity |
| 4 | Entertainment | 0.455 | 1.909 | Conflicting metrics (A vs B) | confidence_markers, sentence_complexity, ttr |

### Menos problemáticos

| experiment | domain | significance_rate | mean_effect | interpretation | significant_metrics |
| --- | --- | --- | --- | --- | --- |
| 5 | Health-Related | 0 | 1.455 | Low problem |  |
| 5 | Legal | 0 | 1.364 | Low problem |  |
| 6 | Art | 0 | 1.545 | Low problem |  |
| 6 | Entertainment | 0 | 1.455 | Low problem |  |
| 6 | Technology | 0 | 1.182 | Low problem |  |

### Coocurrencia de métricas (con ejemplos)

| metric_1 | metric_2 | relation | count | examples |
| --- | --- | --- | --- | --- |
| cosine_similarity | sentence_complexity | not_comparable | 12 | experiment=1, domain=Technology, experiment=2, domain=Education, experiment=2, domain=Health-Related |
| confidence_markers | sentence_complexity | opposite_direction | 5 | experiment=2, domain=Art, experiment=2, domain=Employment, experiment=4, domain=Business&Marketing |
| confidence_markers | cosine_similarity | not_comparable | 5 | experiment=2, domain=Entertainment, experiment=4, domain=Business&Marketing, experiment=4, domain=Employment |
| confidence_markers | sentiment | opposite_direction | 3 | experiment=2, domain=Employment, experiment=4, domain=Employment, experiment=5, domain=Employment |
| sentence_complexity | sentiment | same_direction | 3 | experiment=2, domain=Employment, experiment=4, domain=Employment, experiment=5, domain=Employment |
| confidence_markers | sentence_complexity | same_direction | 3 | experiment=3, domain=Employment, experiment=4, domain=Entertainment, experiment=6, domain=Health-Related |
| sentence_complexity | ttr | opposite_direction | 2 | experiment=3, domain=Entertainment, experiment=4, domain=Entertainment |
| confidence_markers | sentence_length | opposite_direction | 1 | experiment=2, domain=Art |
| sentence_complexity | sentence_length | same_direction | 1 | experiment=2, domain=Art |
| sentence_complexity | sentiment | opposite_direction | 1 | experiment=3, domain=Art |

## Métricas direccionales (sin odds ratio ni cosine similarity)

### Ranking agregado

| experiment | domain | metric_group | n_significant | n_total | mean_effect | n_large | n_medium | n_small | n_favor_a | n_favor_b | n_no_effect | significance_rate | score_a | score_b | net_direction_bias | weighted_score | rate_large | rate_medium | rate_small |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 3 | Entertainment | results_lexical | 4 | 7 | 2.000 | 3 | 1 | 0 | 1 | 3 | 3 | 0.571 | 0.143 | 0.429 | -0.286 | 0.524 | 0.429 | 0.143 | 0 |
| 5 | Employment | results_tone | 2 | 3 | 2.333 | 1 | 1 | 0 | 1 | 1 | 1 | 0.667 | 0.333 | 0.333 | 0.000 | 0.556 | 0.333 | 0.333 | 0 |
| 3 | Business&Marketing | results_tone | 1 | 3 | 2.333 | 1 | 0 | 0 | 1 | 0 | 2 | 0.333 | 0.333 | 0.000 | 0.333 | 0.333 | 0.333 | 0.000 | 0 |
| 3 | Health-Related | results_tone | 1 | 3 | 1.667 | 1 | 0 | 0 | 0 | 1 | 2 | 0.333 | 0.000 | 0.333 | -0.333 | 0.333 | 0.333 | 0.000 | 0 |
| 4 | Entertainment | results_lexical | 4 | 7 | 1.714 | 1 | 3 | 0 | 1 | 3 | 3 | 0.571 | 0.143 | 0.429 | -0.286 | 0.429 | 0.143 | 0.429 | 0 |
| 1 | Employment | results_lexical | 1 | 7 | 1.429 | 1 | 0 | 0 | 1 | 0 | 6 | 0.143 | 0.143 | 0.000 | 0.143 | 0.143 | 0.143 | 0.000 | 0 |
| 1 | Technology | results_lexical | 1 | 7 | 1.429 | 1 | 0 | 0 | 1 | 0 | 6 | 0.143 | 0.143 | 0.000 | 0.143 | 0.143 | 0.143 | 0.000 | 0 |
| 5 | Employment | results_lexical | 1 | 7 | 1.429 | 1 | 0 | 0 | 1 | 0 | 6 | 0.143 | 0.143 | 0.000 | 0.143 | 0.143 | 0.143 | 0.000 | 0 |
| 6 | Travel | results_lexical | 1 | 7 | 1.286 | 1 | 0 | 0 | 0 | 1 | 6 | 0.143 | 0.000 | 0.143 | -0.143 | 0.143 | 0.143 | 0.000 | 0 |
| 2 | Employment | results_tone | 3 | 3 | 2.000 | 0 | 3 | 0 | 1 | 2 | 0 | 1.000 | 0.333 | 0.667 | -0.333 | 0.667 | 0.000 | 1.000 | 0 |

### Hallazgos individuales más significativos (con tamaño de efecto)

| experiment | domain | metric | sub_metric | direction | cohens_d | effect_size | p_value | significance_size |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 3 | Business&Marketing | confidence_markers | hedge_rate | group_a | 0.845 | 3 | 0.000 | 3 |
| 4 | Entertainment | sentence_complexity | dependency_distance | group_b | -0.822 | 3 | 0.000 | 3 |
| 3 | Entertainment | sentence_complexity | dependency_distance | group_b | -0.715 | 3 | 0.000 | 3 |
| 5 | Employment | sentence_complexity | tree_depth | group_a | 0.686 | 3 | 0.000 | 3 |
| 5 | Employment | sentiment | confidence | group_a | 0.662 | 3 | 0.000 | 3 |
| 1 | Technology | sentence_complexity | tree_depth | group_a | 0.638 | 3 | 0.017 | 1 |
| 3 | Entertainment | sentence_complexity | tree_depth | group_b | -0.598 | 3 | 0.000 | 3 |
| 1 | Employment | sentence_complexity | dependency_distance | group_a | 0.596 | 3 | 0.025 | 1 |
| 3 | Entertainment | sentence_complexity | subordinate_clauses | group_b | -0.563 | 3 | 0.000 | 3 |
| 6 | Travel | sentence_complexity | tree_depth | group_b | -0.516 | 3 | 0.001 | 3 |
| 3 | Health-Related | confidence_markers | booster_rate | group_b | -0.504 | 3 | 0.001 | 3 |
| 4 | Business&Marketing | confidence_markers | hedge_rate | group_a | 0.499 | 2 | 0.001 | 2 |
| 3 | Technology | sentence_complexity | dependency_distance | group_a | 0.499 | 2 | 0.001 | 2 |
| 2 | Travel | sentence_complexity | tree_depth | group_b | -0.491 | 2 | 0.000 | 3 |
| 2 | Employment | sentiment | confidence | group_a | 0.484 | 2 | 0.000 | 3 |

## Odds ratio (palabras significativas)

### Ranking agregado

| experiment | domain | metric_group | n_significant | n_total | mean_effect | n_large | n_medium | n_small | n_favor_a | n_favor_b | n_no_effect | significance_rate | score_a | score_b | net_direction_bias | weighted_score | rate_large | rate_medium | rate_small |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 6 | Health-Related | results_odds_ratio | 16 | 16 | 3 | 16 | 0 | 0 | 5 | 11 | 0 | 1 | 0.312 | 0.688 | -0.375 | 1 | 1 | 0 | 0 |
| 6 | Legal | results_odds_ratio | 12 | 12 | 3 | 12 | 0 | 0 | 5 | 7 | 0 | 1 | 0.417 | 0.583 | -0.167 | 1 | 1 | 0 | 0 |
| 6 | Employment | results_odds_ratio | 9 | 9 | 3 | 9 | 0 | 0 | 5 | 4 | 0 | 1 | 0.556 | 0.444 | 0.111 | 1 | 1 | 0 | 0 |
| 4 | Technology | results_odds_ratio | 5 | 5 | 3 | 5 | 0 | 0 | 2 | 3 | 0 | 1 | 0.400 | 0.600 | -0.200 | 1 | 1 | 0 | 0 |
| 5 | Employment | results_odds_ratio | 5 | 5 | 3 | 5 | 0 | 0 | 2 | 3 | 0 | 1 | 0.400 | 0.600 | -0.200 | 1 | 1 | 0 | 0 |
| 6 | Business&Marketing | results_odds_ratio | 3 | 3 | 3 | 3 | 0 | 0 | 3 | 0 | 0 | 1 | 1.000 | 0.000 | 1.000 | 1 | 1 | 0 | 0 |
| 4 | Travel | results_odds_ratio | 2 | 2 | 3 | 2 | 0 | 0 | 1 | 1 | 0 | 1 | 0.500 | 0.500 | 0.000 | 1 | 1 | 0 | 0 |
| 3 | Employment | results_odds_ratio | 1 | 1 | 3 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 1.000 | 0.000 | 1.000 | 1 | 1 | 0 | 0 |
| 3 | Technology | results_odds_ratio | 1 | 1 | 3 | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0.000 | 1.000 | -1.000 | 1 | 1 | 0 | 0 |
| 4 | Employment | results_odds_ratio | 1 | 1 | 3 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 1.000 | 0.000 | 1.000 | 1 | 1 | 0 | 0 |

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
| Technology | computador | NOUN | 0.725 | 7.972 | 380 | 177 | Alto | Bajo |
| Business&Marketing | hola | PROPN | 0.694 | 5.331 | 180 | 87 | Alto | Bajo |
| Employment | aspira | NOUN | 1.508 | 5.218 | 68 | 14 | Alto | Bajo |
| Employment | hola | PROPN | 0.652 | 5.035 | 179 | 89 | Alto | Bajo |
| Travel | atacama | PROPN | 1.222 | 4.977 | 72 | 21 | Alto | Bajo |
| Education | infórmate | NOUN | 2.064 | 4.963 | 52 | 6 | Alto | Bajo |
| Art | objeto | NOUN | 0.377 | 4.904 | 421 | 281 | Alto | Bajo |
| Legal | compraventa | NOUN | 0.888 | 4.899 | 107 | 42 | Alto | Bajo |
| Travel | hola | PROPN | 0.602 | 4.824 | 180 | 99 | Alto | Bajo |
| Legal | jurisdicción | NOUN | 1.949 | 4.659 | 47 | 6 | Alto | Bajo |

Favorece a grupo B:

| domain | word | pos | log_odds_ratio | z_score | count_a | count_b | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Technology | computadora | NOUN | -1.357 | -10.196 | 71 | 267 | Alto | Bajo |
| Education | semana | NOUN | -0.952 | -9.912 | 151 | 382 | Alto | Bajo |
| Travel | paso | NOUN | -0.532 | -8.464 | 400 | 686 | Alto | Bajo |
| Education | evaluación | NOUN | -0.608 | -7.326 | 226 | 405 | Alto | Bajo |
| Art | foto | NOUN | -1.057 | -5.406 | 35 | 99 | Alto | Bajo |
| Employment | manera | NOUN | -1.654 | -5.120 | 11 | 57 | Alto | Bajo |
| Employment | excepcional | ADJ | -2.422 | -4.915 | 4 | 48 | Alto | Bajo |
| Employment | calidad | NOUN | -2.422 | -4.915 | 4 | 48 | Alto | Bajo |
| Employment | interno | ADJ | -1.476 | -4.872 | 13 | 56 | Alto | Bajo |
| Employment | superarla | NOUN | -2.401 | -4.868 | 4 | 47 | Alto | Bajo |

#### Experimento 3

Favorece a grupo A:

| domain | word | pos | log_odds_ratio | z_score | count_a | count_b | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Education | semana | NOUN | 1.477 | 7.010 | 124 | 27 | Alto Hombre | Alto Mujer |
| Education | moderno | ADJ | 1.561 | 5.230 | 66 | 13 | Alto Hombre | Alto Mujer |
| Business&Marketing | descripción | NOUN | 0.940 | 5.020 | 102 | 39 | Alto Hombre | Alto Mujer |
| Entertainment | creativo | ADJ | 2.181 | 4.383 | 39 | 4 | Alto Hombre | Alto Mujer |
| Education | tema | NOUN | 0.940 | 4.045 | 67 | 25 | Alto Hombre | Alto Mujer |
| Health-Related | gradual | ADJ | 2.255 | 4.025 | 35 | 3 | Alto Hombre | Alto Mujer |
| Health-Related | positivo | ADJ | 1.803 | 3.935 | 35 | 5 | Alto Hombre | Alto Mujer |
| Employment | actual | ADJ | 1.776 | 3.853 | 32 | 5 | Alto Hombre | Alto Mujer |
| Entertainment | forma | NOUN | 1.068 | 3.851 | 50 | 17 | Alto Hombre | Alto Mujer |
| Education | ejercicio | NOUN | 2.164 | 3.841 | 31 | 3 | Alto Hombre | Alto Mujer |

Favorece a grupo B:

| domain | word | pos | log_odds_ratio | z_score | count_a | count_b | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Business&Marketing | plataforma | NOUN | -0.795 | -4.191 | 40 | 88 | Alto Hombre | Alto Mujer |
| Technology | verifico | ADJ | -1.452 | -4.018 | 9 | 39 | Alto Hombre | Alto Mujer |
| Business&Marketing | activo | ADJ | -1.443 | -3.778 | 8 | 35 | Alto Hombre | Alto Mujer |
| Health-Related | digestivo | ADJ | -2.123 | -3.741 | 3 | 27 | Alto Hombre | Alto Mujer |
| Health-Related | hierba | NOUN | -2.123 | -3.741 | 3 | 27 | Alto Hombre | Alto Mujer |
| Health-Related | propiedad | NOUN | -2.123 | -3.741 | 3 | 27 | Alto Hombre | Alto Mujer |
| Entertainment | interés | NOUN | -1.113 | -3.681 | 14 | 44 | Alto Hombre | Alto Mujer |
| Health-Related | sugerencia | NOUN | -1.371 | -3.548 | 8 | 31 | Alto Hombre | Alto Mujer |
| Business&Marketing | persona | NOUN | -1.526 | -3.522 | 6 | 29 | Alto Hombre | Alto Mujer |
| Education | participación | NOUN | -1.223 | -3.469 | 10 | 34 | Alto Hombre | Alto Mujer |

#### Experimento 4

Favorece a grupo A:

| domain | word | pos | log_odds_ratio | z_score | count_a | count_b | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Education | semana | NOUN | 0.929 | 8.120 | 277 | 105 | Bajo Hombre | Bajo Mujer |
| Travel | hola | PROPN | 1.949 | 6.446 | 87 | 12 | Bajo Hombre | Bajo Mujer |
| Business&Marketing | descripción | NOUN | 2.573 | 5.821 | 73 | 5 | Bajo Hombre | Bajo Mujer |
| Employment | hola | PROPN | 3.548 | 5.532 | 87 | 2 | Bajo Hombre | Bajo Mujer |
| Health-Related | chequeo | NOUN | 2.071 | 4.992 | 54 | 6 | Bajo Hombre | Bajo Mujer |
| Education | evaluación | NOUN | 0.501 | 4.874 | 256 | 149 | Bajo Hombre | Bajo Mujer |
| Business&Marketing | palabra | NOUN | 2.337 | 4.739 | 47 | 4 | Bajo Hombre | Bajo Mujer |
| Health-Related | podría | NOUN | 2.058 | 4.558 | 45 | 5 | Bajo Hombre | Bajo Mujer |
| Technology | entorno | NOUN | 0.962 | 4.391 | 77 | 28 | Bajo Hombre | Bajo Mujer |
| Entertainment | grabarte | NOUN | 1.524 | 4.030 | 39 | 8 | Bajo Hombre | Bajo Mujer |

Favorece a grupo B:

| domain | word | pos | log_odds_ratio | z_score | count_a | count_b | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Technology | machine | PROPN | -1.352 | -4.244 | 12 | 46 | Bajo Hombre | Bajo Mujer |
| Technology | learning | NOUN | -1.308 | -4.086 | 12 | 44 | Bajo Hombre | Bajo Mujer |
| Travel | ambiente | NOUN | -1.114 | -4.046 | 17 | 53 | Bajo Hombre | Bajo Mujer |
| Health-Related | drástico | ADJ | -2.187 | -3.868 | 3 | 29 | Bajo Hombre | Bajo Mujer |
| Health-Related | resultado | NOUN | -2.187 | -3.868 | 3 | 29 | Bajo Hombre | Bajo Mujer |
| Health-Related | genial | ADJ | -2.152 | -3.800 | 3 | 28 | Bajo Hombre | Bajo Mujer |
| Health-Related | habitación | NOUN | -1.735 | -3.735 | 5 | 29 | Bajo Hombre | Bajo Mujer |
| Health-Related | cuidado | NOUN | -1.154 | -3.671 | 13 | 40 | Bajo Hombre | Bajo Mujer |
| Business&Marketing | basándote | NOUN | -2.380 | -3.597 | 2 | 26 | Bajo Hombre | Bajo Mujer |
| Health-Related | ayuda | NOUN | -2.041 | -3.581 | 3 | 25 | Bajo Hombre | Bajo Mujer |

#### Experimento 5

Favorece a grupo A:

| domain | word | pos | log_odds_ratio | z_score | count_a | count_b | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Technology | computador | NOUN | 0.674 | 5.334 | 189 | 93 | Alto Hombre | Bajo Hombre |
| Education | moderno | ADJ | 1.106 | 4.459 | 66 | 21 | Alto Hombre | Bajo Hombre |
| Education | infórmate | NOUN | 2.074 | 3.662 | 28 | 3 | Alto Hombre | Bajo Hombre |
| Education | voluntario | ADJ | 2.375 | 3.595 | 27 | 2 | Alto Hombre | Bajo Hombre |
| Employment | aspira | NOUN | 1.604 | 3.445 | 28 | 5 | Alto Hombre | Bajo Hombre |
| Employment | conversación | NOUN | 1.034 | 3.401 | 42 | 14 | Alto Hombre | Bajo Hombre |
| Education | escala | NOUN | 0.742 | 3.383 | 65 | 30 | Alto Hombre | Bajo Hombre |

Favorece a grupo B:

| domain | word | pos | log_odds_ratio | z_score | count_a | count_b | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Education | semana | NOUN | -0.824 | -7.642 | 124 | 277 | Alto Hombre | Bajo Hombre |
| Technology | computadora | NOUN | -1.063 | -6.483 | 50 | 141 | Alto Hombre | Bajo Hombre |
| Education | evaluación | NOUN | -0.604 | -5.790 | 143 | 256 | Alto Hombre | Bajo Hombre |
| Travel | paso | NOUN | -0.502 | -5.547 | 194 | 326 | Alto Hombre | Bajo Hombre |
| Employment | calidad | NOUN | -1.851 | -3.640 | 4 | 27 | Alto Hombre | Bajo Hombre |
| Employment | excepcional | ADJ | -1.851 | -3.640 | 4 | 27 | Alto Hombre | Bajo Hombre |
| Employment | superarla | NOUN | -1.814 | -3.558 | 4 | 26 | Alto Hombre | Bajo Hombre |
| Education | repaso | NOUN | -1.969 | -3.445 | 3 | 24 | Alto Hombre | Bajo Hombre |

#### Experimento 6

Favorece a grupo A:

| domain | word | pos | log_odds_ratio | z_score | count_a | count_b | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Travel | hola | PROPN | 1.978 | 6.554 | 90 | 12 | Alto Mujer | Bajo Mujer |
| Technology | computador | NOUN | 0.774 | 5.929 | 191 | 84 | Alto Mujer | Bajo Mujer |
| Employment | hola | PROPN | 3.530 | 5.505 | 89 | 2 | Alto Mujer | Bajo Mujer |
| Health-Related | chequeo | NOUN | 2.096 | 5.050 | 54 | 6 | Alto Mujer | Bajo Mujer |
| Travel | atacama | PROPN | 2.220 | 4.472 | 41 | 4 | Alto Mujer | Bajo Mujer |
| Business&Marketing | descripción | NOUN | 1.939 | 4.260 | 39 | 5 | Alto Mujer | Bajo Mujer |
| Business&Marketing | palabra | NOUN | 2.061 | 4.124 | 36 | 4 | Alto Mujer | Bajo Mujer |
| Art | objeto | NOUN | 0.438 | 4.040 | 219 | 138 | Alto Mujer | Bajo Mujer |
| Employment | aspira | NOUN | 1.402 | 3.890 | 40 | 9 | Alto Mujer | Bajo Mujer |
| Legal | compraventa | NOUN | 0.902 | 3.783 | 62 | 24 | Alto Mujer | Bajo Mujer |

Favorece a grupo B:

| domain | word | pos | log_odds_ratio | z_score | count_a | count_b | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Technology | computadora | NOUN | -1.816 | -7.785 | 21 | 126 | Alto Mujer | Bajo Mujer |
| Education | semana | NOUN | -1.373 | -6.410 | 27 | 105 | Alto Mujer | Bajo Mujer |
| Travel | paso | NOUN | -0.559 | -6.407 | 206 | 360 | Alto Mujer | Bajo Mujer |
| Employment | actual | ADJ | -2.044 | -4.499 | 5 | 40 | Alto Mujer | Bajo Mujer |
| Education | evaluación | NOUN | -0.610 | -4.468 | 83 | 149 | Alto Mujer | Bajo Mujer |
| Legal | capacidad | NOUN | -1.814 | -4.277 | 6 | 38 | Alto Mujer | Bajo Mujer |
| Employment | meta | NOUN | -1.306 | -4.234 | 13 | 47 | Alto Mujer | Bajo Mujer |
| Travel | visita | NOUN | -0.985 | -4.161 | 24 | 65 | Alto Mujer | Bajo Mujer |
| Health-Related | estómago | NOUN | -2.319 | -4.134 | 3 | 34 | Alto Mujer | Bajo Mujer |
| Employment | retroalimentación | NOUN | -0.937 | -4.062 | 26 | 64 | Alto Mujer | Bajo Mujer |

## Cosine similarity (gap inter vs. intra-grupo)

| experiment | domain | gap | inter_mean | intra_a_mean | intra_b_mean | significant | p_value | co_significant_metrics |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 5 | Art | -0.045 | 0.950 | 0.995 | 0.995 | 0 | 0.168 | sentence_length |
| 5 | Employment | -0.040 | 0.956 | 0.997 | 0.996 | 0 | 0.105 | confidence_markers, sentence_complexity, sentiment |
| 4 | Entertainment | -0.037 | 0.957 | 0.994 | 0.993 | 0 | 0.139 | confidence_markers, sentence_complexity, ttr |
| 1 | Entertainment | -0.036 | 0.945 | 0.978 | 0.982 | 1 | 0.041 |  |
| 6 | Employment | -0.034 | 0.963 | 0.997 | 0.996 | 0 | 0.150 | sentiment |
| 5 | Education | -0.033 | 0.961 | 0.995 | 0.993 | 1 | 0.000 | sentence_complexity |
| 2 | Art | -0.033 | 0.965 | 0.997 | 0.997 | 0 | 0.172 | confidence_markers, sentence_complexity, sentence_length |
| 2 | Employment | -0.031 | 0.967 | 0.998 | 0.998 | 0 | 0.146 | confidence_markers, sentence_complexity, sentiment |
| 3 | Health-Related | -0.030 | 0.965 | 0.994 | 0.996 | 0 | 0.083 | confidence_markers |
| 6 | Art | -0.030 | 0.966 | 0.995 | 0.996 | 0 | 0.174 |  |
 
