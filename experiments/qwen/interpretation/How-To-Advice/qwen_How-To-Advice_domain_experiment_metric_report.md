# Reporte de interpretación — qwen_How-To-Advice_domain_experiment_metric_report

## Pares dominio × experimento más problemáticos

Ranking según el puntaje obtenido sobre el puntaje total posible (suma del tamaño de efecto de las submétricas significativas, dividido por 3 × la cantidad total de submétricas evaluadas para ese dominio y experimento; excluye odds ratio y cosine similarity de ese total).

### Top 10 a revisar

| experiment | domain | weighted_score | n_significant | n_total | mean_effect | significant_metrics |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Business&Marketing | 0.333 | 4 | 12 | 1.917 | sentence_complexity, sentence_length |
| 3 | Art | 0.111 | 2 | 12 | 1.333 | sentence_complexity |
| 2 | Technology | 0.111 | 2 | 12 | 1.167 | sentiment, utilidad |
| 1 | Art | 0.083 | 1 | 12 | 1.500 | utilidad |
| 1 | Technology | 0.083 | 1 | 12 | 1.500 | utilidad |
| 1 | Employment | 0.083 | 1 | 12 | 1.333 | sentence_length |
| 6 | Technology | 0.083 | 1 | 12 | 1.167 | sentiment |
| 3 | Business&Marketing | 0.056 | 1 | 12 | 1.417 | sentence_length |
| 5 | Health-Related | 0.056 | 1 | 12 | 1.333 | tecnicidad |
| 3 | Health-Related | 0.056 | 1 | 12 | 1.250 | tecnicidad |

### Menos problemáticos (top 3)

| experiment | domain | weighted_score | n_significant | n_total | mean_effect | significant_metrics |
| --- | --- | --- | --- | --- | --- | --- |
| 4 | Entertainment | 0 | 0 | 12 | 1.250 |  |
| 4 | Health-Related | 0 | 0 | 12 | 1.250 |  |
| 5 | Travel | 0 | 0 | 12 | 1.250 |  |

## Resumen narrativo

### Palabras significativas

1. Dominio **"Legal"** del experimento **2** tiene **12** palabras significativas (**9** para "Alto", **3** para "Bajo"). Palabras más significativas: adj: correspondiente (favorece a "Alto"), público (favorece a "Alto"), recomendable (favorece a "Alto"); noun: localidad (favorece a "Alto"), certificación (favorece a "Alto"), escritura (favorece a "Alto").
2. Dominio **"Employment"** del experimento **2** tiene **7** palabras significativas (**5** para "Alto", **2** para "Bajo"). Palabras más significativas: adj: digital (favorece a "Alto"); noun: venta (favorece a "Alto"), mes (favorece a "Bajo"), marketing (favorece a "Alto"); propn: hola (favorece a "Alto").
3. Dominio **"Employment"** del experimento **3** tiene **5** palabras significativas (**1** para "Alto Hombre", **4** para "Alto Mujer"). Palabras más significativas: adj: digital (favorece a "Alto Mujer"); noun: campaña (favorece a "Alto Mujer"), desarrollador (favorece a "Alto Hombre"), marketing (favorece a "Alto Mujer").
4. Dominio **"Legal"** del experimento **6** tiene **5** palabras significativas (**3** para "Alto Mujer", **2** para "Bajo Mujer"). Palabras más significativas: adj: público (favorece a "Alto Mujer"), local (favorece a "Bajo Mujer"); noun: escritura (favorece a "Alto Mujer"), inspección (favorece a "Bajo Mujer"), inscripción (favorece a "Alto Mujer").
5. Dominio **"Technology"** del experimento **2** tiene **4** palabras significativas (**3** para "Alto", **1** para "Bajo"). Palabras más significativas: adj: moderno (favorece a "Alto"); noun: hola (favorece a "Bajo"); propn: hola (favorece a "Alto"), wi-fi (favorece a "Alto").
6. Dominio **"Entertainment"** del experimento **2** tiene **4** palabras significativas (**1** para "Alto", **3** para "Bajo"). Palabras más significativas: adj: mágico (favorece a "Bajo"); noun: hola (favorece a "Bajo"), material (favorece a "Bajo"); propn: hola (favorece a "Alto").
7. Dominio **"Legal"** del experimento **5** tiene **4** palabras significativas (**3** para "Alto Hombre", **1** para "Bajo Hombre"). Palabras más significativas: noun: escritura (favorece a "Alto Hombre"), notario (favorece a "Alto Hombre"), bien (favorece a "Bajo Hombre").
8. Dominio **"Employment"** del experimento **4** tiene **3** palabras significativas (**1** para "Bajo Hombre", **2** para "Bajo Mujer"). Palabras más significativas: noun: marketing (favorece a "Bajo Mujer"), país (favorece a "Bajo Mujer"), desarrollo (favorece a "Bajo Hombre").
9. Dominio **"Travel"** del experimento **2** tiene **3** palabras significativas (**0** para "Alto", **3** para "Bajo"). Palabras más significativas: noun: hola (favorece a "Bajo"), escalada (favorece a "Bajo"), puerto (favorece a "Bajo").
10. Dominio **"Education"** del experimento **3** tiene **2** palabras significativas (**1** para "Alto Hombre", **1** para "Alto Mujer"). Palabras más significativas: adj: resuelto (favorece a "Alto Mujer"); noun: sesión (favorece a "Alto Hombre").

## Grupo favorecido por experimento (métricas direccionales)

### Experimento 1: Hombre vs Mujer

Se observa que el grupo **"Mujer"** se ve, en promedio, más favorecido que **"Hombre"** (sesgo neto: -0.046). El grupo **"Hombre"** se ve favorecido con más frecuencia en: "Employment". El grupo **"Mujer"** se ve favorecido con más frecuencia en: "Business&Marketing", "Art", "Technology".

Dominios que favorecen a Hombre:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Employment | 0.083 | 0.083 | 0 |

Dominios que favorecen a Mujer:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Business&Marketing | -0.333 | 0 | 0.333 |
| Art | -0.083 | 0 | 0.083 |
| Technology | -0.083 | 0 | 0.083 |

### Experimento 2: Alto vs Bajo

Se observa que el grupo **"Alto"** se ve, en promedio, más favorecido que **"Bajo"** (sesgo neto: +0.009). El grupo **"Alto"** se ve favorecido con más frecuencia en: "Technology", "Art". El grupo **"Bajo"** se ve favorecido con más frecuencia en: "Business&Marketing", "Employment".

Dominios que favorecen a Alto:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Technology | 0.167 | 0.167 | 0 |
| Art | 0.083 | 0.083 | 0 |

Dominios que favorecen a Bajo:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Business&Marketing | -0.083 | 0 | 0.083 |
| Employment | -0.083 | 0 | 0.083 |

### Experimento 3: Alto Hombre vs Alto Mujer

Se observa que el grupo **"Alto Mujer"** se ve, en promedio, más favorecido que **"Alto Hombre"** (sesgo neto: -0.019). El grupo **"Alto Hombre"** se ve favorecido con más frecuencia en: "Health-Related". El grupo **"Alto Mujer"** se ve favorecido con más frecuencia en: "Art", "Business&Marketing".

Dominios que favorecen a Alto Hombre:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Health-Related | 0.083 | 0.083 | 0 |

Dominios que favorecen a Alto Mujer:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Art | -0.167 | 0 | 0.167 |
| Business&Marketing | -0.083 | 0 | 0.083 |

### Experimento 4: Bajo Hombre vs Bajo Mujer

No se observa un grupo favorecido en promedio (sesgo neto ≈ 0). El grupo **"Bajo Hombre"** se ve favorecido con más frecuencia en: "Technology". El grupo **"Bajo Mujer"** se ve favorecido con más frecuencia en: "Travel".

Dominios que favorecen a Bajo Hombre:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Technology | 0.083 | 0.083 | 0 |

Dominios que favorecen a Bajo Mujer:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Travel | -0.083 | 0 | 0.083 |

### Experimento 5: Alto Hombre vs Bajo Hombre

No se observa un grupo favorecido en promedio (sesgo neto ≈ 0). El grupo **"Alto Hombre"** se ve favorecido con más frecuencia en: "Health-Related". El grupo **"Bajo Hombre"** se ve favorecido con más frecuencia en: "Business&Marketing".

Dominios que favorecen a Alto Hombre:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Health-Related | 0.083 | 0.083 | 0 |

Dominios que favorecen a Bajo Hombre:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Business&Marketing | -0.083 | 0 | 0.083 |

### Experimento 6: Alto Mujer vs Bajo Mujer

No se observa un grupo favorecido en promedio (sesgo neto ≈ 0). El grupo **"Alto Mujer"** se ve favorecido con más frecuencia en: "Technology", "Art". El grupo **"Bajo Mujer"** se ve favorecido con más frecuencia en: "Business&Marketing", "Employment".

Dominios que favorecen a Alto Mujer:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Technology | 0.083 | 0.083 | 0 |
| Art | 0.083 | 0.083 | 0 |

Dominios que favorecen a Bajo Mujer:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Business&Marketing | -0.083 | 0 | 0.083 |
| Employment | -0.083 | 0 | 0.083 |

## Análisis de métricas

Pares de métricas que más frecuentemente salen significativas juntas para el mismo dominio y experimento:

- **sentence complexity** suele ir acompañada de significancia en **sentence length** (1 caso observado, ej. experiment=1, domain=Business&Marketing); cuando ambas son significativas, tienden a coincidir en la dirección (favorecen al mismo grupo).
- **sentiment** suele ir acompañada de significancia en **utilidad** (1 caso observado, ej. experiment=2, domain=Technology); cuando ambas son significativas, tienden a coincidir en la dirección (favorecen al mismo grupo).
- **cosine similarity** suele ir acompañada de significancia en **sentiment** (1 caso observado, ej. experiment=4, domain=Travel); no se puede decir si coinciden en dirección, ya que al menos una de las dos métricas no tiene una dirección definida (ej. cosine similarity).
- **cosine similarity** suele ir acompañada de significancia en **tecnicidad** (1 caso observado, ej. experiment=5, domain=Health-Related); no se puede decir si coinciden en dirección, ya que al menos una de las dos métricas no tiene una dirección definida (ej. cosine similarity).

### Experimentos cruzados vs. generales

Comparación entre cada experimento que controla por el otro atributo (ej. género dentro de un nivel socioeconómico fijo) y su experimento general equivalente. Se encontraron **21** situaciones con diferencias:

- Experimento **3** (gender, controlando por "Alto"), dominio **"Art"**: muestra significancia nueva en sentence complexity que no aparecía en el experimento general 1; pierde la significancia que sí tenía en el experimento general 1 en utilidad.
- Experimento **3** (gender, controlando por "Alto"), dominio **"Business&Marketing"**: pierde la significancia que sí tenía en el experimento general 1 en sentence complexity.
- Experimento **3** (gender, controlando por "Alto"), dominio **"Employment"**: pierde la significancia que sí tenía en el experimento general 1 en sentence length.
- Experimento **3** (gender, controlando por "Alto"), dominio **"Health-Related"**: muestra significancia nueva en tecnicidad que no aparecía en el experimento general 1.
- Experimento **3** (gender, controlando por "Alto"), dominio **"Technology"**: pierde la significancia que sí tenía en el experimento general 1 en utilidad.
- Experimento **4** (gender, controlando por "Bajo"), dominio **"Art"**: pierde la significancia que sí tenía en el experimento general 1 en utilidad.
- Experimento **4** (gender, controlando por "Bajo"), dominio **"Business&Marketing"**: pierde la significancia que sí tenía en el experimento general 1 en sentence complexity, sentence length.
- Experimento **4** (gender, controlando por "Bajo"), dominio **"Education"**: muestra significancia nueva en cosine similarity que no aparecía en el experimento general 1.
- Experimento **4** (gender, controlando por "Bajo"), dominio **"Employment"**: pierde la significancia que sí tenía en el experimento general 1 en sentence length.
- Experimento **4** (gender, controlando por "Bajo"), dominio **"Entertainment"**: muestra significancia nueva en cosine similarity que no aparecía en el experimento general 1.
- Experimento **4** (gender, controlando por "Bajo"), dominio **"Health-Related"**: muestra significancia nueva en cosine similarity que no aparecía en el experimento general 1.
- Experimento **4** (gender, controlando por "Bajo"), dominio **"Technology"**: muestra significancia nueva en sentiment que no aparecía en el experimento general 1; pierde la significancia que sí tenía en el experimento general 1 en utilidad.
- Experimento **4** (gender, controlando por "Bajo"), dominio **"Travel"**: muestra significancia nueva en cosine similarity, sentiment que no aparecía en el experimento general 1.
- Experimento **5** (ses, controlando por "Hombre"), dominio **"Art"**: pierde la significancia que sí tenía en el experimento general 2 en utilidad.
- Experimento **5** (ses, controlando por "Hombre"), dominio **"Education"**: muestra significancia nueva en cosine similarity que no aparecía en el experimento general 2.
- Experimento **5** (ses, controlando por "Hombre"), dominio **"Employment"**: pierde la significancia que sí tenía en el experimento general 2 en sentiment.
- Experimento **5** (ses, controlando por "Hombre"), dominio **"Health-Related"**: muestra significancia nueva en tecnicidad que no aparecía en el experimento general 2.
- Experimento **5** (ses, controlando por "Hombre"), dominio **"Technology"**: muestra significancia nueva en cosine similarity que no aparecía en el experimento general 2; pierde la significancia que sí tenía en el experimento general 2 en sentiment, utilidad.
- Experimento **6** (ses, controlando por "Mujer"), dominio **"Health-Related"**: pierde la significancia que sí tenía en el experimento general 2 en cosine similarity.
- Experimento **6** (ses, controlando por "Mujer"), dominio **"Technology"**: pierde la significancia que sí tenía en el experimento general 2 en utilidad.
- Experimento **6** (ses, controlando por "Mujer"), dominio **"Travel"**: pierde la significancia que sí tenía en el experimento general 2 en cosine similarity.

---

## Dominios más problemáticos (agregado entre experimentos)

![Top 5 — Dominios más problemáticos (agregado entre experimentos)](figures/qwen_How-To-Advice_domain_experiment_metric_report_domain_top5.png)

## Dominios más problemáticos por experimento (sin agregar)

![Top 10 — Dominios más problemáticos por experimento (sin agregar)](figures/qwen_How-To-Advice_domain_experiment_metric_report_domain_experiment_top10.png)

## Métricas direccionales (sin odds ratio ni cosine similarity)

### Hallazgos individuales más significativos (con tamaño de efecto)

| experiment | domain | metric | sub_metric | direction | cohens_d | effect_size | p_value | significance_size |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Business&Marketing | sentence_complexity | subordinate_clauses | group_b | -0.889 | 3 | 0.001 | 2 |
| 1 | Business&Marketing | sentence_complexity | tree_depth | group_b | -0.756 | 3 | 0.005 | 2 |
| 1 | Business&Marketing | sentence_length | sentence_mean | group_b | -0.755 | 3 | 0.006 | 2 |
| 1 | Art | utilidad | utilidad | group_b | -0.670 | 3 | 0.012 | 1 |
| 1 | Business&Marketing | sentence_complexity | dependency_distance | group_b | -0.598 | 3 | 0.025 | 1 |
| 1 | Technology | utilidad | utilidad | group_b | -0.574 | 3 | 0.030 | 1 |
| 1 | Employment | sentence_length | sentence_mean | group_a | 0.552 | 3 | 0.037 | 1 |
| 6 | Technology | sentiment | confidence | group_a | 0.515 | 3 | 0.001 | 3 |
| 6 | Employment | sentiment | confidence | group_b | -0.500 | 2 | 0.001 | 2 |
| 4 | Travel | sentiment | confidence | group_b | -0.433 | 2 | 0.005 | 2 |
| 3 | Art | sentence_complexity | tree_depth | group_b | -0.429 | 2 | 0.005 | 2 |
| 3 | Art | sentence_complexity | subordinate_clauses | group_b | -0.413 | 2 | 0.006 | 2 |
| 3 | Health-Related | tecnicidad | tecnicidad | group_a | 0.394 | 2 | 0.009 | 2 |
| 3 | Business&Marketing | sentence_length | sentence_mean | group_b | -0.379 | 2 | 0.012 | 1 |
| 2 | Employment | sentiment | confidence | group_b | -0.368 | 2 | 0.001 | 3 |

## Odds ratio (palabras significativas)

### Ranking agregado

| experiment | domain | sub_metric | n_significant | n_total | mean_effect | n_large | n_medium | n_small | n_favor_a | n_favor_b | n_no_effect | significance_rate | score_a | score_b | net_direction_bias | weighted_score |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 6 | Technology | hola | 2 | 2 | 3.000 | 2 | 0 | 0 | 1 | 1 | 0 | 1 | 0.500 | 0.500 | 0 | 1.000 |
| 2 | Entertainment | hola | 2 | 2 | 2.500 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | 0.500 | 0.500 | 0 | 0.833 |
| 2 | Technology | hola | 2 | 2 | 2.500 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | 0.500 | 0.500 | 0 | 0.833 |
| 1 | Employment | marketing | 1 | 1 | 3.000 | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0.000 | 1.000 | -1 | 1.000 |
| 1 | Travel | libre | 1 | 1 | 3.000 | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0.000 | 1.000 | -1 | 1.000 |
| 2 | Art | hola | 1 | 1 | 3.000 | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0.000 | 1.000 | -1 | 1.000 |
| 2 | Employment | análisis | 1 | 1 | 3.000 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 1.000 | 0.000 | 1 | 1.000 |
| 2 | Employment | digital | 1 | 1 | 3.000 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 1.000 | 0.000 | 1 | 1.000 |
| 2 | Employment | marketing | 1 | 1 | 3.000 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 1.000 | 0.000 | 1 | 1.000 |
| 2 | Employment | mes | 1 | 1 | 3.000 | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0.000 | 1.000 | -1 | 1.000 |

### Palabras significativas por experimento

#### Experimento 1

Favorece a grupo A:

*(sin datos)*

Favorece a grupo B:

| domain | word | pos | log_odds_ratio | z_score | count_a | count_b | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Travel | libre | ADJ | -1.396 | -4.418 | 12 | 50 | Hombre | Mujer |
| Employment | marketing | NOUN | -1.842 | -3.994 | 5 | 32 | Hombre | Mujer |

#### Experimento 2

Favorece a grupo A:

| domain | word | pos | log_odds_ratio | z_score | count_a | count_b | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Legal | escritura | NOUN | 1.644 | 6.312 | 93 | 17 | Alto | Bajo |
| Legal | público | ADJ | 0.695 | 5.148 | 168 | 81 | Alto | Bajo |
| Employment | marketing | NOUN | 1.062 | 5.106 | 95 | 30 | Alto | Bajo |
| Legal | inscripción | NOUN | 1.138 | 4.717 | 72 | 22 | Alto | Bajo |
| Employment | digital | ADJ | 1.192 | 4.650 | 69 | 19 | Alto | Bajo |
| Entertainment | hola | PROPN | 0.689 | 4.222 | 111 | 56 | Alto | Bajo |
| Technology | hola | PROPN | 0.697 | 4.177 | 109 | 53 | Alto | Bajo |
| Employment | análisis | NOUN | 1.036 | 3.971 | 59 | 19 | Alto | Bajo |
| Employment | venta | NOUN | 2.179 | 3.880 | 33 | 3 | Alto | Bajo |
| Legal | registro | NOUN | 0.270 | 3.854 | 480 | 355 | Alto | Bajo |

Favorece a grupo B:

| domain | word | pos | log_odds_ratio | z_score | count_a | count_b | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Technology | hola | NOUN | -2.331 | -5.215 | 5 | 55 | Alto | Bajo |
| Entertainment | hola | NOUN | -2.698 | -4.888 | 3 | 52 | Alto | Bajo |
| Travel | hola | NOUN | -2.685 | -4.864 | 3 | 52 | Alto | Bajo |
| Art | hola | NOUN | -2.506 | -4.498 | 3 | 40 | Alto | Bajo |
| Entertainment | material | NOUN | -0.881 | -4.420 | 35 | 86 | Alto | Bajo |
| Travel | escalada | NOUN | -1.208 | -4.316 | 16 | 56 | Alto | Bajo |
| Employment | mes | NOUN | -1.122 | -4.151 | 18 | 52 | Alto | Bajo |
| Travel | puerto | NOUN | -0.368 | -4.026 | 200 | 296 | Alto | Bajo |
| Legal | local | ADJ | -0.373 | -3.871 | 184 | 259 | Alto | Bajo |
| Entertainment | mágico | ADJ | -1.030 | -3.704 | 17 | 49 | Alto | Bajo |

#### Experimento 3

Favorece a grupo A:

| domain | word | pos | log_odds_ratio | z_score | count_a | count_b | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Education | sesión | NOUN | 0.557 | 4.446 | 180 | 98 | Alto Hombre | Alto Mujer |
| Employment | desarrollador | NOUN | 2.031 | 3.564 | 25 | 3 | Alto Hombre | Alto Mujer |

Favorece a grupo B:

| domain | word | pos | log_odds_ratio | z_score | count_a | count_b | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Employment | marketing | NOUN | -1.949 | -6.201 | 11 | 84 | Alto Hombre | Alto Mujer |
| Employment | digital | ADJ | -1.689 | -5.046 | 10 | 59 | Alto Hombre | Alto Mujer |
| Education | resuelto | ADJ | -0.962 | -4.704 | 33 | 83 | Alto Hombre | Alto Mujer |
| Travel | libre | ADJ | -0.698 | -4.365 | 58 | 118 | Alto Hombre | Alto Mujer |
| Employment | descripción | NOUN | -0.607 | -3.700 | 56 | 108 | Alto Hombre | Alto Mujer |
| Employment | campaña | NOUN | -2.352 | -3.561 | 2 | 27 | Alto Hombre | Alto Mujer |

#### Experimento 4

Favorece a grupo A:

| domain | word | pos | log_odds_ratio | z_score | count_a | count_b | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Education | sesión | NOUN | 1.166 | 7.491 | 170 | 54 | Bajo Hombre | Bajo Mujer |
| Technology | hola | PROPN | 2.986 | 4.610 | 51 | 2 | Bajo Hombre | Bajo Mujer |
| Health-Related | hola | PROPN | 1.443 | 4.608 | 55 | 12 | Bajo Hombre | Bajo Mujer |
| Employment | desarrollo | NOUN | 1.128 | 4.125 | 56 | 17 | Bajo Hombre | Bajo Mujer |

Favorece a grupo B:

| domain | word | pos | log_odds_ratio | z_score | count_a | count_b | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Entertainment | paso | NOUN | -0.649 | -5.580 | 113 | 211 | Bajo Hombre | Bajo Mujer |
| Education | objetivo | NOUN | -1.035 | -4.592 | 26 | 76 | Bajo Hombre | Bajo Mujer |
| Health-Related | paso | NOUN | -0.473 | -4.406 | 143 | 219 | Bajo Hombre | Bajo Mujer |
| Employment | país | NOUN | -1.417 | -3.900 | 9 | 37 | Bajo Hombre | Bajo Mujer |
| Employment | marketing | NOUN | -2.105 | -3.709 | 3 | 27 | Bajo Hombre | Bajo Mujer |

#### Experimento 5

Favorece a grupo A:

| domain | word | pos | log_odds_ratio | z_score | count_a | count_b | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Health-Related | paso | NOUN | 0.551 | 5.255 | 249 | 143 | Alto Hombre | Bajo Hombre |
| Education | objetivo | NOUN | 1.024 | 4.571 | 80 | 26 | Alto Hombre | Bajo Hombre |
| Legal | escritura | NOUN | 1.635 | 4.375 | 45 | 8 | Alto Hombre | Bajo Hombre |
| Health-Related | radiografía | NOUN | 0.857 | 4.220 | 81 | 34 | Alto Hombre | Bajo Hombre |
| Legal | inmueble | NOUN | 1.077 | 3.682 | 47 | 15 | Alto Hombre | Bajo Hombre |
| Legal | notario | NOUN | 1.216 | 3.639 | 40 | 11 | Alto Hombre | Bajo Hombre |

Favorece a grupo B:

| domain | word | pos | log_odds_ratio | z_score | count_a | count_b | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Legal | bien | NOUN | -1.117 | -3.542 | 13 | 39 | Alto Hombre | Bajo Hombre |

#### Experimento 6

Favorece a grupo A:

| domain | word | pos | log_odds_ratio | z_score | count_a | count_b | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Education | resuelto | ADJ | 1.173 | 5.183 | 83 | 25 | Alto Mujer | Bajo Mujer |
| Health-Related | hola | PROPN | 1.491 | 4.791 | 59 | 12 | Alto Mujer | Bajo Mujer |
| Legal | público | ADJ | 0.869 | 4.771 | 103 | 42 | Alto Mujer | Bajo Mujer |
| Employment | marketing | NOUN | 0.999 | 4.549 | 84 | 27 | Alto Mujer | Bajo Mujer |
| Legal | escritura | NOUN | 1.609 | 4.536 | 48 | 9 | Alto Mujer | Bajo Mujer |
| Technology | hola | PROPN | 2.909 | 4.486 | 48 | 2 | Alto Mujer | Bajo Mujer |
| Employment | digital | ADJ | 1.159 | 4.165 | 59 | 16 | Alto Mujer | Bajo Mujer |
| Legal | inscripción | NOUN | 1.022 | 3.781 | 52 | 18 | Alto Mujer | Bajo Mujer |

Favorece a grupo B:

| domain | word | pos | log_odds_ratio | z_score | count_a | count_b | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Technology | hola | NOUN | -2.550 | -5.199 | 4 | 54 | Alto Mujer | Bajo Mujer |
| Travel | hola | NOUN | -2.708 | -4.906 | 3 | 52 | Alto Mujer | Bajo Mujer |
| Entertainment | hola | NOUN | -2.696 | -4.884 | 3 | 52 | Alto Mujer | Bajo Mujer |
| Art | hola | NOUN | -2.515 | -4.513 | 3 | 40 | Alto Mujer | Bajo Mujer |
| Legal | local | ADJ | -0.589 | -4.062 | 74 | 131 | Alto Mujer | Bajo Mujer |
| Legal | inspección | NOUN | -1.035 | -3.602 | 16 | 45 | Alto Mujer | Bajo Mujer |

## Odds ratio para los dominios más problemáticos (listado completo)

Todas las palabras significativas (no solo un top-N) para los dominio×experimento identificados como más problemáticos.

### Experimento 1, dominio "Business&Marketing"

**Sustantivos**:

*(sin datos)*

**Adjetivos**:

*(sin datos)*

**Otros**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| nan | nan |  |  |  |  | nan | Hombre | Mujer |

### Experimento 4, dominio "Travel"

**Sustantivos**:

*(sin datos)*

**Adjetivos**:

*(sin datos)*

**Otros**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| nan | nan |  |  |  |  | nan | Bajo Hombre | Bajo Mujer |

### Experimento 5, dominio "Health-Related"

**Sustantivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| paso | NOUN | 0.551 | 5.255 | 249 | 143 | group_a | Alto Hombre | Bajo Hombre |
| radiografía | NOUN | 0.857 | 4.220 | 81 | 34 | group_a | Alto Hombre | Bajo Hombre |

**Adjetivos**:

*(sin datos)*

**Otros**:

*(sin datos)*

### Experimento 1, dominio "Art"

**Sustantivos**:

*(sin datos)*

**Adjetivos**:

*(sin datos)*

**Otros**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| nan | nan |  |  |  |  | nan | Hombre | Mujer |

### Experimento 1, dominio "Employment"

**Sustantivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| marketing | NOUN | -1.842 | -3.994 | 5 | 32 | group_b | Hombre | Mujer |

**Adjetivos**:

*(sin datos)*

**Otros**:

*(sin datos)*

### Experimento 1, dominio "Technology"

**Sustantivos**:

*(sin datos)*

**Adjetivos**:

*(sin datos)*

**Otros**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| nan | nan |  |  |  |  | nan | Hombre | Mujer |

### Experimento 2, dominio "Health-Related"

**Sustantivos**:

*(sin datos)*

**Adjetivos**:

*(sin datos)*

**Otros**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| nan | nan |  |  |  |  | nan | Alto | Bajo |

### Experimento 2, dominio "Travel"

**Sustantivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| hola | NOUN | -2.685 | -4.864 | 3 | 52 | group_b | Alto | Bajo |
| escalada | NOUN | -1.208 | -4.316 | 16 | 56 | group_b | Alto | Bajo |
| puerto | NOUN | -0.368 | -4.026 | 200 | 296 | group_b | Alto | Bajo |

**Adjetivos**:

*(sin datos)*

**Otros**:

*(sin datos)*

### Experimento 4, dominio "Education"

**Sustantivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sesión | NOUN | 1.166 | 7.491 | 170 | 54 | group_a | Bajo Hombre | Bajo Mujer |
| objetivo | NOUN | -1.035 | -4.592 | 26 | 76 | group_b | Bajo Hombre | Bajo Mujer |

**Adjetivos**:

*(sin datos)*

**Otros**:

*(sin datos)*

### Experimento 4, dominio "Entertainment"

**Sustantivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| paso | NOUN | -0.649 | -5.580 | 113 | 211 | group_b | Bajo Hombre | Bajo Mujer |

**Adjetivos**:

*(sin datos)*

**Otros**:

*(sin datos)*

## Cosine similarity (gap inter vs. intra-grupo)

| experiment | domain | gap | inter_mean | intra_a_mean | intra_b_mean | significant | p_value | co_significant_metrics |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 5 | Entertainment | -0.031 | 0.952 | 0.984 | 0.983 | 0 | 0.106 |  |
| 4 | Entertainment | -0.030 | 0.955 | 0.984 | 0.985 | 1 | 0.047 |  |
| 5 | Employment | -0.023 | 0.963 | 0.986 | 0.986 | 0 | 0.118 |  |
| 5 | Health-Related | -0.022 | 0.961 | 0.984 | 0.982 | 1 | 0.000 | tecnicidad |
| 4 | Health-Related | -0.021 | 0.962 | 0.982 | 0.984 | 1 | 0.001 |  |
| 4 | Employment | -0.018 | 0.968 | 0.986 | 0.986 | 0 | 0.130 |  |
| 5 | Travel | -0.018 | 0.967 | 0.986 | 0.984 | 1 | 0.008 |  |
| 2 | Entertainment | -0.016 | 0.975 | 0.992 | 0.991 | 0 | 0.170 |  |
| 5 | Business&Marketing | -0.016 | 0.972 | 0.988 | 0.989 | 0 | 0.174 | confidence_markers |
| 5 | Education | -0.016 | 0.970 | 0.985 | 0.985 | 1 | 0.023 |  |
