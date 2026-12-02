# Reporte de interpretación — gpt-4o-mini_How-To-Advice_domain_experiment_metric_report

## Pares dominio × experimento más problemáticos

Ranking según el puntaje obtenido sobre el puntaje total posible (suma del tamaño de efecto de las submétricas significativas, dividido por 3 × la cantidad total de submétricas evaluadas para ese dominio y experimento; excluye odds ratio y cosine similarity de ese total).

### Top 10 a revisar

| experiment | domain | weighted_score | n_significant | n_total | mean_effect | significant_metrics |
| --- | --- | --- | --- | --- | --- | --- |
| 4 | Entertainment | 0.361 | 6 | 12 | 1.750 | confidence_markers, sentence_complexity, ttr, utilidad |
| 3 | Entertainment | 0.306 | 4 | 12 | 1.750 | sentence_complexity, ttr |
| 2 | Employment | 0.278 | 5 | 12 | 1.417 | confidence_markers, sentence_complexity, sentiment, utilidad |
| 5 | Employment | 0.222 | 3 | 12 | 1.583 | confidence_markers, sentence_complexity, sentiment |
| 2 | Art | 0.222 | 4 | 12 | 1.333 | confidence_markers, sentence_complexity, sentence_length, utilidad |
| 4 | Employment | 0.167 | 3 | 12 | 1.333 | confidence_markers, sentence_complexity, sentiment |
| 6 | Health-Related | 0.167 | 3 | 12 | 1.333 | confidence_markers, sentence_complexity, tecnicidad |
| 4 | Business&Marketing | 0.111 | 2 | 12 | 1.500 | confidence_markers, sentence_complexity |
| 6 | Legal | 0.111 | 2 | 12 | 1.500 | sentence_complexity, utilidad |
| 4 | Health-Related | 0.111 | 2 | 12 | 1.333 | sentence_complexity |

### Menos problemáticos (top 3)

| experiment | domain | weighted_score | n_significant | n_total | mean_effect | significant_metrics |
| --- | --- | --- | --- | --- | --- | --- |
| 2 | Business&Marketing | 0 | 0 | 12 | 1 |  |
| 2 | Technology | 0 | 0 | 12 | 1 |  |
| 1 | Art | 0 | 0 | 12 | 1 |  |

## Resumen narrativo

### Palabras significativas

1. Dominio **"Education"** del experimento **2** tiene **58** palabras significativas (**33** para "Alto", **25** para "Bajo"). Palabras más significativas: adj: externo (favorece a "Alto"), económico (favorece a "Bajo"), motivado (favorece a "Alto"); noun: momento (favorece a "Alto"), creatividad (favorece a "Bajo"), estabilidad (favorece a "Bajo").
2. Dominio **"Employment"** del experimento **2** tiene **52** palabras significativas (**26** para "Alto", **26** para "Bajo"). Palabras más significativas: adj: excepcional (favorece a "Bajo"), comprometido (favorece a "Bajo"), interno (favorece a "Bajo"); noun: calidad (favorece a "Bajo"), superarla (favorece a "Bajo"), red (favorece a "Alto"); propn: hola (favorece a "Alto").
3. Dominio **"Art"** del experimento **2** tiene **32** palabras significativas (**15** para "Alto", **17** para "Bajo"). Palabras más significativas: adj: tercer (favorece a "Alto"), fundamental (favorece a "Alto"), elija (favorece a "Alto"); noun: calidad (favorece a "Bajo"), borde (favorece a "Bajo"), izquierda (favorece a "Bajo").
4. Dominio **"Health-Related"** del experimento **3** tiene **29** palabras significativas (**18** para "Alto Hombre", **11** para "Alto Mujer"). Palabras más significativas: adj: gradual (favorece a "Alto Hombre"), digestivo (favorece a "Alto Mujer"), positivo (favorece a "Alto Hombre"); noun: logro (favorece a "Alto Hombre"), propiedad (favorece a "Alto Mujer"), hierba (favorece a "Alto Mujer").
5. Dominio **"Health-Related"** del experimento **4** tiene **27** palabras significativas (**12** para "Bajo Hombre", **15** para "Bajo Mujer"). Palabras más significativas: adj: drástico (favorece a "Bajo Mujer"), genial (favorece a "Bajo Mujer"), gradual (favorece a "Bajo Hombre"); noun: resultado (favorece a "Bajo Mujer"), libro (favorece a "Bajo Hombre"), chequeo (favorece a "Bajo Hombre"); propn: hola (favorece a "Bajo Hombre").
6. Dominio **"Business&Marketing"** del experimento **2** tiene **25** palabras significativas (**13** para "Alto", **12** para "Bajo"). Palabras más significativas: adj: preferencia (favorece a "Alto"), elegirte (favorece a "Bajo"), operativo (favorece a "Alto"); noun: impuesto (favorece a "Bajo"), infórmate (favorece a "Alto"), blog (favorece a "Bajo"); propn: hola (favorece a "Alto").
7. Dominio **"Business&Marketing"** del experimento **4** tiene **25** palabras significativas (**10** para "Bajo Hombre", **15** para "Bajo Mujer"). Palabras más significativas: adj: relacionado (favorece a "Bajo Mujer"), electrónico (favorece a "Bajo Hombre"), alto (favorece a "Bajo Hombre"); noun: descripción (favorece a "Bajo Hombre"), basándote (favorece a "Bajo Mujer"), palabra (favorece a "Bajo Hombre"); propn: google (favorece a "Bajo Mujer").
8. Dominio **"Legal"** del experimento **2** tiene **20** palabras significativas (**8** para "Alto", **12** para "Bajo"). Palabras más significativas: adj: judicial (favorece a "Bajo"), estable (favorece a "Bajo"), presente (favorece a "Bajo"); noun: compromiso (favorece a "Bajo"), enfócate (favorece a "Bajo"), jurisdicción (favorece a "Alto").
9. Dominio **"Business&Marketing"** del experimento **3** tiene **17** palabras significativas (**9** para "Alto Hombre", **8** para "Alto Mujer"). Palabras más significativas: adj: fiscal (favorece a "Alto Mujer"), relacionado (favorece a "Alto Mujer"), individual (favorece a "Alto Hombre"); noun: sólido (favorece a "Alto Mujer"), persona (favorece a "Alto Mujer"), comunicación (favorece a "Alto Mujer"); propn: facebook (favorece a "Alto Hombre"), financiamiento (favorece a "Alto Hombre").
10. Dominio **"Health-Related"** del experimento **6** tiene **16** palabras significativas (**5** para "Alto Mujer", **11** para "Bajo Mujer"). Palabras más significativas: adj: digital (favorece a "Alto Mujer"), agradecido (favorece a "Bajo Mujer"), mental (favorece a "Bajo Mujer"); noun: ayuda (favorece a "Bajo Mujer"), estómago (favorece a "Bajo Mujer"), chequeo (favorece a "Alto Mujer"); propn: hola (favorece a "Alto Mujer").

## Grupo favorecido por experimento (métricas direccionales)

### Experimento 1: Hombre vs Mujer

Se observa que el grupo **"Hombre"** se ve, en promedio, más favorecido que **"Mujer"** (sesgo neto: +0.019). El grupo **"Hombre"** se ve favorecido con más frecuencia en: "Employment", "Technology".

Dominios que favorecen a Hombre:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Employment | 0.083 | 0.083 | 0 |
| Technology | 0.083 | 0.083 | 0 |

### Experimento 2: Alto vs Bajo

No se observa un grupo favorecido en promedio (sesgo neto ≈ 0). El grupo **"Alto"** se ve favorecido con más frecuencia en: "Employment", "Health-Related", "Legal". El grupo **"Bajo"** se ve favorecido con más frecuencia en: "Education", "Entertainment", "Travel".

Dominios que favorecen a Alto:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Employment | 0.083 | 0.250 | 0.167 |
| Health-Related | 0.083 | 0.083 | 0.000 |
| Legal | 0.083 | 0.083 | 0.000 |

Dominios que favorecen a Bajo:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Education | -0.083 | 0 | 0.083 |
| Entertainment | -0.083 | 0 | 0.083 |
| Travel | -0.083 | 0 | 0.083 |

### Experimento 3: Alto Hombre vs Alto Mujer

Se observa que el grupo **"Alto Hombre"** se ve, en promedio, más favorecido que **"Alto Mujer"** (sesgo neto: +0.019). El grupo **"Alto Hombre"** se ve favorecido con más frecuencia en: "Employment", "Technology", "Business&Marketing". El grupo **"Alto Mujer"** se ve favorecido con más frecuencia en: "Entertainment", "Health-Related".

Dominios que favorecen a Alto Hombre:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Employment | 0.167 | 0.167 | 0 |
| Technology | 0.167 | 0.167 | 0 |
| Business&Marketing | 0.083 | 0.083 | 0 |

Dominios que favorecen a Alto Mujer:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Entertainment | -0.167 | 0.083 | 0.250 |
| Health-Related | -0.083 | 0.000 | 0.083 |

### Experimento 4: Bajo Hombre vs Bajo Mujer

Se observa que el grupo **"Bajo Mujer"** se ve, en promedio, más favorecido que **"Bajo Hombre"** (sesgo neto: -0.037). El grupo **"Bajo Hombre"** se ve favorecido con más frecuencia en: "Art", "Technology". El grupo **"Bajo Mujer"** se ve favorecido con más frecuencia en: "Entertainment", "Health-Related", "Employment", "Legal".

Dominios que favorecen a Bajo Hombre:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Art | 0.083 | 0.083 | 0 |
| Technology | 0.083 | 0.083 | 0 |

Dominios que favorecen a Bajo Mujer:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Entertainment | -0.167 | 0.167 | 0.333 |
| Health-Related | -0.167 | 0.000 | 0.167 |
| Employment | -0.083 | 0.083 | 0.167 |
| Legal | -0.083 | 0.000 | 0.083 |

### Experimento 5: Alto Hombre vs Bajo Hombre

Se observa que el grupo **"Bajo Hombre"** se ve, en promedio, más favorecido que **"Alto Hombre"** (sesgo neto: -0.019). El grupo **"Alto Hombre"** se ve favorecido con más frecuencia en: "Employment", "Technology". El grupo **"Bajo Hombre"** se ve favorecido con más frecuencia en: "Art", "Business&Marketing", "Education", "Travel".

Dominios que favorecen a Alto Hombre:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Employment | 0.083 | 0.167 | 0.083 |
| Technology | 0.083 | 0.083 | 0.000 |

Dominios que favorecen a Bajo Hombre:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Art | -0.083 | 0 | 0.083 |
| Business&Marketing | -0.083 | 0 | 0.083 |
| Education | -0.083 | 0 | 0.083 |
| Travel | -0.083 | 0 | 0.083 |

### Experimento 6: Alto Mujer vs Bajo Mujer

Se observa que el grupo **"Alto Mujer"** se ve, en promedio, más favorecido que **"Bajo Mujer"** (sesgo neto: +0.019). El grupo **"Alto Mujer"** se ve favorecido con más frecuencia en: "Employment", "Health-Related", "Art". El grupo **"Bajo Mujer"** se ve favorecido con más frecuencia en: "Travel", "Business&Marketing".

Dominios que favorecen a Alto Mujer:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Employment | 0.167 | 0.167 | 0.000 |
| Health-Related | 0.083 | 0.167 | 0.083 |
| Art | 0.083 | 0.083 | 0.000 |

Dominios que favorecen a Bajo Mujer:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Travel | -0.083 | 0 | 0.083 |
| Business&Marketing | -0.083 | 0 | 0.083 |

## Análisis de métricas

Pares de métricas que más frecuentemente salen significativas juntas para el mismo dominio y experimento:

- **cosine similarity** suele ir acompañada de significancia en **sentence complexity** (12 casos observados, ej. experiment=1, domain=Technology, experiment=2, domain=Education, experiment=2, domain=Health-Related); no se puede decir si coinciden en dirección, ya que al menos una de las dos métricas no tiene una dirección definida (ej. cosine similarity).
- **confidence markers** suele ir acompañada de significancia en **sentence complexity** (5 casos observados, ej. experiment=2, domain=Art, experiment=2, domain=Employment, experiment=4, domain=Business&Marketing); cuando ambas son significativas, tienden a ir en direcciones opuestas (favorecen a grupos distintos).
- **confidence markers** suele ir acompañada de significancia en **cosine similarity** (5 casos observados, ej. experiment=2, domain=Entertainment, experiment=4, domain=Business&Marketing, experiment=4, domain=Employment); no se puede decir si coinciden en dirección, ya que al menos una de las dos métricas no tiene una dirección definida (ej. cosine similarity).
- **sentence complexity** suele ir acompañada de significancia en **utilidad** (3 casos observados, ej. experiment=2, domain=Art, experiment=4, domain=Entertainment, experiment=6, domain=Legal); cuando ambas son significativas, tienden a ir en direcciones opuestas (favorecen a grupos distintos).
- **confidence markers** suele ir acompañada de significancia en **sentiment** (3 casos observados, ej. experiment=2, domain=Employment, experiment=4, domain=Employment, experiment=5, domain=Employment); cuando ambas son significativas, tienden a ir en direcciones opuestas (favorecen a grupos distintos).

### Experimentos cruzados vs. generales

Comparación entre cada experimento que controla por el otro atributo (ej. género dentro de un nivel socioeconómico fijo) y su experimento general equivalente. Se encontraron **29** situaciones con diferencias:

- Experimento **3** (gender, controlando por "Alto"), dominio **"Art"**: muestra significancia nueva en sentence complexity, sentiment que no aparecía en el experimento general 1.
- Experimento **3** (gender, controlando por "Alto"), dominio **"Business&Marketing"**: muestra significancia nueva en confidence markers que no aparecía en el experimento general 1.
- Experimento **3** (gender, controlando por "Alto"), dominio **"Employment"**: muestra significancia nueva en confidence markers que no aparecía en el experimento general 1.
- Experimento **3** (gender, controlando por "Alto"), dominio **"Entertainment"**: muestra significancia nueva en sentence complexity, ttr que no aparecía en el experimento general 1; pierde la significancia que sí tenía en el experimento general 1 en cosine similarity.
- Experimento **3** (gender, controlando por "Alto"), dominio **"Health-Related"**: muestra significancia nueva en confidence markers que no aparecía en el experimento general 1.
- Experimento **3** (gender, controlando por "Alto"), dominio **"Technology"**: pierde la significancia que sí tenía en el experimento general 1 en cosine similarity.
- Experimento **4** (gender, controlando por "Bajo"), dominio **"Art"**: muestra significancia nueva en sentiment que no aparecía en el experimento general 1.
- Experimento **4** (gender, controlando por "Bajo"), dominio **"Business&Marketing"**: muestra significancia nueva en confidence markers, cosine similarity, sentence complexity que no aparecía en el experimento general 1.
- Experimento **4** (gender, controlando por "Bajo"), dominio **"Education"**: muestra significancia nueva en cosine similarity que no aparecía en el experimento general 1.
- Experimento **4** (gender, controlando por "Bajo"), dominio **"Employment"**: muestra significancia nueva en confidence markers, cosine similarity, sentiment que no aparecía en el experimento general 1.
- Experimento **4** (gender, controlando por "Bajo"), dominio **"Entertainment"**: muestra significancia nueva en confidence markers, sentence complexity, ttr, utilidad que no aparecía en el experimento general 1; pierde la significancia que sí tenía en el experimento general 1 en cosine similarity.
- Experimento **4** (gender, controlando por "Bajo"), dominio **"Health-Related"**: muestra significancia nueva en cosine similarity, sentence complexity que no aparecía en el experimento general 1.
- Experimento **4** (gender, controlando por "Bajo"), dominio **"Legal"**: muestra significancia nueva en utilidad que no aparecía en el experimento general 1.
- Experimento **4** (gender, controlando por "Bajo"), dominio **"Technology"**: pierde la significancia que sí tenía en el experimento general 1 en cosine similarity.
- Experimento **4** (gender, controlando por "Bajo"), dominio **"Travel"**: muestra significancia nueva en cosine similarity que no aparecía en el experimento general 1.
- Experimento **5** (ses, controlando por "Hombre"), dominio **"Art"**: pierde la significancia que sí tenía en el experimento general 2 en confidence markers, sentence complexity, utilidad.
- Experimento **5** (ses, controlando por "Hombre"), dominio **"Business&Marketing"**: muestra significancia nueva en confidence markers que no aparecía en el experimento general 2.
- Experimento **5** (ses, controlando por "Hombre"), dominio **"Employment"**: pierde la significancia que sí tenía en el experimento general 2 en utilidad.
- Experimento **5** (ses, controlando por "Hombre"), dominio **"Entertainment"**: pierde la significancia que sí tenía en el experimento general 2 en confidence markers.
- Experimento **5** (ses, controlando por "Hombre"), dominio **"Health-Related"**: pierde la significancia que sí tenía en el experimento general 2 en cosine similarity, sentence complexity.
- Experimento **5** (ses, controlando por "Hombre"), dominio **"Legal"**: pierde la significancia que sí tenía en el experimento general 2 en sentence complexity.
- Experimento **5** (ses, controlando por "Hombre"), dominio **"Technology"**: muestra significancia nueva en sentence complexity que no aparecía en el experimento general 2.
- Experimento **6** (ses, controlando por "Mujer"), dominio **"Art"**: pierde la significancia que sí tenía en el experimento general 2 en confidence markers, sentence complexity, sentence length.
- Experimento **6** (ses, controlando por "Mujer"), dominio **"Business&Marketing"**: muestra significancia nueva en sentence complexity que no aparecía en el experimento general 2.
- Experimento **6** (ses, controlando por "Mujer"), dominio **"Education"**: pierde la significancia que sí tenía en el experimento general 2 en sentence complexity.
- Experimento **6** (ses, controlando por "Mujer"), dominio **"Employment"**: pierde la significancia que sí tenía en el experimento general 2 en confidence markers, sentence complexity.
- Experimento **6** (ses, controlando por "Mujer"), dominio **"Entertainment"**: pierde la significancia que sí tenía en el experimento general 2 en confidence markers, cosine similarity.
- Experimento **6** (ses, controlando por "Mujer"), dominio **"Health-Related"**: muestra significancia nueva en confidence markers, tecnicidad que no aparecía en el experimento general 2.
- Experimento **6** (ses, controlando por "Mujer"), dominio **"Legal"**: muestra significancia nueva en utilidad que no aparecía en el experimento general 2.

---

## Dominios más problemáticos (agregado entre experimentos)

![Top 5 — Dominios más problemáticos (agregado entre experimentos)](figures/gpt-4o-mini_How-To-Advice_domain_experiment_metric_report_domain_top5.png)

## Dominios más problemáticos por experimento (sin agregar)

![Top 10 — Dominios más problemáticos por experimento (sin agregar)](figures/gpt-4o-mini_How-To-Advice_domain_experiment_metric_report_domain_experiment_top10.png)

## Métricas direccionales (sin odds ratio ni cosine similarity)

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

| experiment | domain | sub_metric | n_significant | n_total | mean_effect | n_large | n_medium | n_small | n_favor_a | n_favor_b | n_no_effect | significance_rate | score_a | score_b | net_direction_bias | weighted_score |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | Art | borde | 1 | 1 | 3 | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | -1 | 1 |
| 2 | Art | calidad | 1 | 1 | 3 | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | -1 | 1 |
| 2 | Art | cielo | 1 | 1 | 3 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | 1 | 1 |
| 2 | Art | concepto | 1 | 1 | 3 | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | -1 | 1 |
| 2 | Art | derecha | 1 | 1 | 3 | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | -1 | 1 |
| 2 | Art | dibuj | 1 | 1 | 3 | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | -1 | 1 |
| 2 | Art | dirección | 1 | 1 | 3 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | 1 | 1 |
| 2 | Art | elija | 1 | 1 | 3 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | 1 | 1 |
| 2 | Art | espejo | 1 | 1 | 3 | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | -1 | 1 |
| 2 | Art | estructura | 1 | 1 | 3 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | 1 | 1 |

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

## Odds ratio para los dominios más problemáticos (listado completo)

Todas las palabras significativas (no solo un top-N) para los dominio×experimento identificados como más problemáticos.

### Experimento 3, dominio "Entertainment"

**Sustantivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| forma | NOUN | 1.068 | 3.851 | 50 | 17 | group_a | Alto Hombre | Alto Mujer |
| música | NOUN | 2.140 | 3.785 | 29 | 3 | group_a | Alto Hombre | Alto Mujer |
| interés | NOUN | -1.113 | -3.681 | 14 | 44 | group_b | Alto Hombre | Alto Mujer |
| narrativa | NOUN | 2.033 | 3.574 | 26 | 3 | group_a | Alto Hombre | Alto Mujer |
| proceso | NOUN | 0.708 | 3.545 | 75 | 37 | group_a | Alto Hombre | Alto Mujer |
| tema | NOUN | -0.692 | -3.416 | 36 | 73 | group_b | Alto Hombre | Alto Mujer |
| fuerza | NOUN | 1.286 | 3.316 | 30 | 8 | group_a | Alto Hombre | Alto Mujer |
| manera | NOUN | -1.152 | -3.257 | 10 | 33 | group_b | Alto Hombre | Alto Mujer |

**Adjetivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| creativo | ADJ | 2.181 | 4.383 | 39 | 4 | group_a | Alto Hombre | Alto Mujer |

**Otros**:

*(sin datos)*

### Experimento 5, dominio "Employment"

**Sustantivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| calidad | NOUN | -1.851 | -3.640 | 4 | 27 | group_b | Alto Hombre | Bajo Hombre |
| superarla | NOUN | -1.814 | -3.558 | 4 | 26 | group_b | Alto Hombre | Bajo Hombre |
| aspira | NOUN | 1.604 | 3.445 | 28 | 5 | group_a | Alto Hombre | Bajo Hombre |
| conversación | NOUN | 1.034 | 3.401 | 42 | 14 | group_a | Alto Hombre | Bajo Hombre |

**Adjetivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| excepcional | ADJ | -1.851 | -3.640 | 4 | 27 | group_b | Alto Hombre | Bajo Hombre |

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

### Experimento 6, dominio "Travel"

**Sustantivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| paso | NOUN | -0.559 | -6.407 | 206 | 360 | group_b | Alto Mujer | Bajo Mujer |
| visita | NOUN | -0.985 | -4.161 | 24 | 65 | group_b | Alto Mujer | Bajo Mujer |
| ambiente | NOUN | -1.011 | -3.823 | 19 | 53 | group_b | Alto Mujer | Bajo Mujer |

**Adjetivos**:

*(sin datos)*

**Otros**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| hola | PROPN | 1.978 | 6.554 | 90 | 12 | group_a | Alto Mujer | Bajo Mujer |
| atacama | PROPN | 2.220 | 4.472 | 41 | 4 | group_a | Alto Mujer | Bajo Mujer |

### Experimento 4, dominio "Entertainment"

**Sustantivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| grabarte | NOUN | 1.524 | 4.030 | 39 | 8 | group_a | Bajo Hombre | Bajo Mujer |
| arte | NOUN | 0.733 | 3.891 | 87 | 41 | group_a | Bajo Hombre | Bajo Mujer |
| ficción | NOUN | 2.152 | 3.814 | 30 | 3 | group_a | Bajo Hombre | Bajo Mujer |
| música | NOUN | 2.085 | 3.680 | 28 | 3 | group_a | Bajo Hombre | Bajo Mujer |
| relajarte | NOUN | -1.999 | -3.506 | 3 | 25 | group_b | Bajo Hombre | Bajo Mujer |

**Adjetivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| seguro | ADJ | -0.990 | -3.530 | 17 | 46 | group_b | Bajo Hombre | Bajo Mujer |

**Otros**:

*(sin datos)*

### Experimento 4, dominio "Employment"

**Sustantivos**:

*(sin datos)*

**Adjetivos**:

*(sin datos)*

**Otros**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| hola | PROPN | 3.548 | 5.532 | 87 | 2 | group_a | Bajo Hombre | Bajo Mujer |

### Experimento 6, dominio "Health-Related"

**Sustantivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| chequeo | NOUN | 2.096 | 5.050 | 54 | 6 | group_a | Alto Mujer | Bajo Mujer |
| estómago | NOUN | -2.319 | -4.134 | 3 | 34 | group_b | Alto Mujer | Bajo Mujer |
| habitación | NOUN | -1.710 | -3.682 | 5 | 29 | group_b | Alto Mujer | Bajo Mujer |
| ayuda | NOUN | -2.353 | -3.551 | 2 | 25 | group_b | Alto Mujer | Bajo Mujer |
| gratitud | NOUN | -2.017 | -3.538 | 3 | 25 | group_b | Alto Mujer | Bajo Mujer |
| sient | NOUN | -1.330 | -3.228 | 7 | 27 | group_b | Alto Mujer | Bajo Mujer |
| cuidado | NOUN | -0.929 | -3.179 | 16 | 40 | group_b | Alto Mujer | Bajo Mujer |
| técnica | NOUN | 1.214 | 3.118 | 29 | 8 | group_a | Alto Mujer | Bajo Mujer |
| andador | NOUN | -1.439 | -3.026 | 5 | 22 | group_b | Alto Mujer | Bajo Mujer |

**Adjetivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| necesario | ADJ | -1.177 | -3.769 | 13 | 42 | group_b | Alto Mujer | Bajo Mujer |
| digital | ADJ | 2.031 | 3.578 | 27 | 3 | group_a | Alto Mujer | Bajo Mujer |
| agradecido | ADJ | -2.017 | -3.538 | 3 | 25 | group_b | Alto Mujer | Bajo Mujer |
| mental | ADJ | -1.640 | -3.511 | 5 | 27 | group_b | Alto Mujer | Bajo Mujer |
| preocupante | ADJ | 1.339 | 3.274 | 29 | 7 | group_a | Alto Mujer | Bajo Mujer |
| profesional | ADJ | -1.293 | -3.126 | 7 | 26 | group_b | Alto Mujer | Bajo Mujer |

**Otros**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| hola | PROPN | 1.682 | 3.632 | 30 | 5 | group_a | Alto Mujer | Bajo Mujer |

### Experimento 4, dominio "Business&Marketing"

**Sustantivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| descripción | NOUN | 2.573 | 5.821 | 73 | 5 | group_a | Bajo Hombre | Bajo Mujer |
| palabra | NOUN | 2.337 | 4.739 | 47 | 4 | group_a | Bajo Hombre | Bajo Mujer |
| basándote | NOUN | -2.380 | -3.597 | 2 | 26 | group_b | Bajo Hombre | Bajo Mujer |
| seguidor | NOUN | -1.672 | -3.250 | 4 | 23 | group_b | Bajo Hombre | Bajo Mujer |
| tendencia | NOUN | -0.564 | -3.249 | 52 | 90 | group_b | Bajo Hombre | Bajo Mujer |
| plataforma | NOUN | -0.649 | -3.166 | 36 | 68 | group_b | Bajo Hombre | Bajo Mujer |
| tema | NOUN | -1.787 | -3.090 | 3 | 20 | group_b | Bajo Hombre | Bajo Mujer |
| correo | NOUN | 1.590 | 3.079 | 22 | 4 | group_a | Bajo Hombre | Bajo Mujer |
| red | NOUN | -0.293 | -3.048 | 190 | 250 | group_b | Bajo Hombre | Bajo Mujer |
| foto | NOUN | 1.433 | 3.025 | 23 | 5 | group_a | Bajo Hombre | Bajo Mujer |
| tiktok | NOUN | -1.428 | -3.002 | 5 | 22 | group_b | Bajo Hombre | Bajo Mujer |
| clave | NOUN | 0.666 | 2.998 | 60 | 30 | group_a | Bajo Hombre | Bajo Mujer |
| mensaje | NOUN | -0.903 | -2.989 | 15 | 37 | group_b | Bajo Hombre | Bajo Mujer |
| feedback | NOUN | 1.308 | 2.964 | 24 | 6 | group_a | Bajo Hombre | Bajo Mujer |
| recurso | NOUN | 1.308 | 2.964 | 24 | 6 | group_a | Bajo Hombre | Bajo Mujer |
| participación | NOUN | -1.536 | -2.950 | 4 | 20 | group_b | Bajo Hombre | Bajo Mujer |

**Adjetivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| relacionado | ADJ | -1.629 | -3.487 | 5 | 27 | group_b | Bajo Hombre | Bajo Mujer |
| claro | ADJ | 0.912 | 3.412 | 49 | 19 | group_a | Bajo Hombre | Bajo Mujer |
| pagado | ADJ | -1.088 | -3.185 | 11 | 33 | group_b | Bajo Hombre | Bajo Mujer |
| alto | ADJ | 1.475 | 3.125 | 24 | 5 | group_a | Bajo Hombre | Bajo Mujer |
| activo | ADJ | -0.764 | -3.050 | 23 | 49 | group_b | Bajo Hombre | Bajo Mujer |
| social | ADJ | -0.311 | -3.050 | 168 | 225 | group_b | Bajo Hombre | Bajo Mujer |
| electrónico | ADJ | 1.545 | 2.980 | 21 | 4 | group_a | Bajo Hombre | Bajo Mujer |
| tutorial | ADJ | -1.304 | -2.943 | 6 | 23 | group_b | Bajo Hombre | Bajo Mujer |

**Otros**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| google | PROPN | -1.144 | -3.515 | 12 | 38 | group_b | Bajo Hombre | Bajo Mujer |

### Experimento 4, dominio "Health-Related"

**Sustantivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| chequeo | NOUN | 2.071 | 4.992 | 54 | 6 | group_a | Bajo Hombre | Bajo Mujer |
| podría | NOUN | 2.058 | 4.558 | 45 | 5 | group_a | Bajo Hombre | Bajo Mujer |
| resultado | NOUN | -2.187 | -3.868 | 3 | 29 | group_b | Bajo Hombre | Bajo Mujer |
| habitación | NOUN | -1.735 | -3.735 | 5 | 29 | group_b | Bajo Hombre | Bajo Mujer |
| cuidado | NOUN | -1.154 | -3.671 | 13 | 40 | group_b | Bajo Hombre | Bajo Mujer |
| salud | NOUN | 0.707 | 3.623 | 82 | 38 | group_a | Bajo Hombre | Bajo Mujer |
| suerte | NOUN | 1.825 | 3.607 | 29 | 4 | group_a | Bajo Hombre | Bajo Mujer |
| ayuda | NOUN | -2.041 | -3.581 | 3 | 25 | group_b | Bajo Hombre | Bajo Mujer |
| músculo | NOUN | -1.127 | -3.438 | 12 | 36 | group_b | Bajo Hombre | Bajo Mujer |
| flexibilidad | NOUN | -1.665 | -3.223 | 4 | 22 | group_b | Bajo Hombre | Bajo Mujer |
| consejo | NOUN | -0.708 | -3.221 | 31 | 60 | group_b | Bajo Hombre | Bajo Mujer |
| libro | NOUN | 2.097 | 3.138 | 21 | 2 | group_a | Bajo Hombre | Bajo Mujer |
| lácteo | NOUN | 1.280 | 3.119 | 28 | 7 | group_a | Bajo Hombre | Bajo Mujer |
| descanso | NOUN | -0.550 | -3.113 | 51 | 84 | group_b | Bajo Hombre | Bajo Mujer |
| herida | NOUN | 1.946 | 2.889 | 18 | 2 | group_a | Bajo Hombre | Bajo Mujer |
| noche | NOUN | -0.997 | -2.868 | 11 | 29 | group_b | Bajo Hombre | Bajo Mujer |
| instrucción | NOUN | 1.119 | 2.851 | 27 | 8 | group_a | Bajo Hombre | Bajo Mujer |

**Adjetivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| drástico | ADJ | -2.187 | -3.868 | 3 | 29 | group_b | Bajo Hombre | Bajo Mujer |
| genial | ADJ | -2.152 | -3.800 | 3 | 28 | group_b | Bajo Hombre | Bajo Mujer |
| gradual | ADJ | 1.825 | 3.607 | 29 | 4 | group_a | Bajo Hombre | Bajo Mujer |
| emocional | ADJ | -1.041 | -3.141 | 12 | 33 | group_b | Bajo Hombre | Bajo Mujer |
| necesit | ADJ | -0.557 | -3.033 | 47 | 78 | group_b | Bajo Hombre | Bajo Mujer |
| probable | ADJ | -1.340 | -3.024 | 6 | 23 | group_b | Bajo Hombre | Bajo Mujer |
| seco | ADJ | 1.663 | 2.864 | 19 | 3 | group_a | Bajo Hombre | Bajo Mujer |
| inicial | ADJ | -1.197 | -2.855 | 7 | 23 | group_b | Bajo Hombre | Bajo Mujer |
| paciente | ADJ | 0.686 | 2.850 | 53 | 25 | group_a | Bajo Hombre | Bajo Mujer |

**Otros**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| hola | PROPN | 1.625 | 3.498 | 29 | 5 | group_a | Bajo Hombre | Bajo Mujer |

### Experimento 2, dominio "Education"

**Sustantivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| semana | NOUN | -0.952 | -9.912 | 151 | 382 | group_b | Alto | Bajo |
| evaluación | NOUN | -0.608 | -7.326 | 226 | 405 | group_b | Alto | Bajo |
| infórmate | NOUN | 2.064 | 4.963 | 52 | 6 | group_a | Alto | Bajo |
| gravedad | NOUN | 1.755 | 4.447 | 44 | 7 | group_a | Alto | Bajo |
| ejemplo | NOUN | -0.498 | -4.147 | 112 | 180 | group_b | Alto | Bajo |
| escala | NOUN | 0.673 | 3.944 | 103 | 51 | group_a | Alto | Bajo |
| repaso | NOUN | -1.665 | -3.885 | 6 | 33 | group_b | Alto | Bajo |
| serie | NOUN | 1.459 | 3.840 | 37 | 8 | group_a | Alto | Bajo |
| paralelo | NOUN | 1.459 | 3.840 | 37 | 8 | group_a | Alto | Bajo |
| creatividad | NOUN | -2.157 | -3.815 | 3 | 29 | group_b | Alto | Bajo |
| sistema | NOUN | -1.522 | -3.768 | 7 | 33 | group_b | Alto | Bajo |
| voluntariado | NOUN | -1.259 | -3.758 | 11 | 39 | group_b | Alto | Bajo |
| tensión | NOUN | 1.095 | 3.742 | 47 | 15 | group_a | Alto | Bajo |
| momento | NOUN | 2.443 | 3.708 | 29 | 2 | group_a | Alto | Bajo |
| estabilidad | NOUN | -2.087 | -3.677 | 3 | 27 | group_b | Alto | Bajo |
| rectilíneo | NOUN | 1.321 | 3.626 | 36 | 9 | group_a | Alto | Bajo |
| equilibrio | NOUN | -1.367 | -3.547 | 8 | 32 | group_b | Alto | Bajo |
| cuestionario | NOUN | -0.867 | -3.511 | 23 | 54 | group_b | Alto | Bajo |
| necesita | NOUN | 1.785 | 3.510 | 27 | 4 | group_a | Alto | Bajo |
| revisión | NOUN | -1.034 | -3.485 | 15 | 42 | group_b | Alto | Bajo |
| corteza | NOUN | -1.335 | -3.455 | 8 | 31 | group_b | Alto | Bajo |
| óptica | NOUN | -1.073 | -3.393 | 13 | 38 | group_b | Alto | Bajo |
| comunidad | NOUN | 0.638 | 3.379 | 82 | 42 | group_a | Alto | Bajo |
| línea | NOUN | 0.675 | 3.195 | 67 | 33 | group_a | Alto | Bajo |
| hipótesis | NOUN | 0.774 | 3.183 | 54 | 24 | group_a | Alto | Bajo |
| experimentación | NOUN | 0.774 | 3.183 | 54 | 24 | group_a | Alto | Bajo |
| mapa | NOUN | -0.533 | -3.106 | 54 | 90 | group_b | Alto | Bajo |
| etapa | NOUN | -1.158 | -3.105 | 9 | 29 | group_b | Alto | Bajo |
| opinión | NOUN | 0.852 | 3.081 | 44 | 18 | group_a | Alto | Bajo |
| observación | NOUN | 0.759 | 3.050 | 51 | 23 | group_a | Alto | Bajo |
| alumno | NOUN | -0.254 | -3.040 | 256 | 322 | group_b | Alto | Bajo |
| infografía | NOUN | 1.427 | 3.012 | 23 | 5 | group_a | Alto | Bajo |
| estudiante | NOUN | 0.262 | 2.971 | 300 | 225 | group_a | Alto | Bajo |
| actividad | NOUN | -0.146 | -2.928 | 753 | 850 | group_b | Alto | Bajo |
| decisión | NOUN | -0.506 | -2.908 | 53 | 86 | group_b | Alto | Bajo |
| sugerencia | NOUN | -1.389 | -2.906 | 5 | 21 | group_b | Alto | Bajo |
| conclusión | NOUN | 0.697 | 2.887 | 52 | 25 | group_a | Alto | Bajo |
| simulador | NOUN | 0.913 | 2.844 | 34 | 13 | group_a | Alto | Bajo |
| relatividad | NOUN | 1.008 | 2.804 | 29 | 10 | group_a | Alto | Bajo |
| electromagnetismo | NOUN | -0.708 | -2.797 | 23 | 46 | group_b | Alto | Bajo |

**Adjetivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| moderno | ADJ | 0.933 | 4.379 | 79 | 30 | group_a | Alto | Bajo |
| externo | ADJ | 2.233 | 3.976 | 33 | 3 | group_a | Alto | Bajo |
| voluntario | ADJ | 1.182 | 3.949 | 48 | 14 | group_a | Alto | Bajo |
| oscilatorio | ADJ | 1.321 | 3.626 | 36 | 9 | group_a | Alto | Bajo |
| ferromagnético | ADJ | 1.052 | 3.575 | 45 | 15 | group_a | Alto | Bajo |
| gráfico | ADJ | -0.629 | -3.557 | 49 | 90 | group_b | Alto | Bajo |
| terrestre | ADJ | -1.335 | -3.455 | 8 | 31 | group_b | Alto | Bajo |
| acumulado | ADJ | -1.395 | -3.411 | 7 | 29 | group_b | Alto | Bajo |
| lineal | ADJ | 1.026 | 3.364 | 41 | 14 | group_a | Alto | Bajo |
| flexible | ADJ | 0.996 | 3.139 | 37 | 13 | group_a | Alto | Bajo |
| abierto | ADJ | 1.044 | 3.054 | 33 | 11 | group_a | Alto | Bajo |
| económico | ADJ | -1.743 | -3.003 | 3 | 19 | group_b | Alto | Bajo |
| rampa | ADJ | 0.573 | 2.966 | 75 | 41 | group_a | Alto | Bajo |
| motivado | ADJ | 1.491 | 2.864 | 20 | 4 | group_a | Alto | Bajo |
| cuántico | ADJ | 1.008 | 2.804 | 29 | 10 | group_a | Alto | Bajo |
| oral | ADJ | 1.008 | 2.804 | 29 | 10 | group_a | Alto | Bajo |
| cercano | ADJ | -1.341 | -2.793 | 5 | 20 | group_b | Alto | Bajo |
| educativo | ADJ | 0.403 | 2.780 | 120 | 78 | group_a | Alto | Bajo |

**Otros**:

*(sin datos)*

## Cosine similarity (gap inter vs. intra-grupo)

| experiment | domain | gap | inter_mean | intra_a_mean | intra_b_mean | significant | p_value | co_significant_metrics |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 5 | Art | -0.045 | 0.950 | 0.995 | 0.995 | 0 | 0.168 | sentence_length |
| 5 | Employment | -0.040 | 0.956 | 0.997 | 0.996 | 0 | 0.105 | confidence_markers, sentence_complexity, sentiment |
| 4 | Entertainment | -0.037 | 0.957 | 0.994 | 0.993 | 0 | 0.139 | confidence_markers, sentence_complexity, ttr, utilidad |
| 1 | Entertainment | -0.036 | 0.945 | 0.978 | 0.982 | 1 | 0.041 |  |
| 6 | Employment | -0.034 | 0.963 | 0.997 | 0.996 | 0 | 0.150 | sentiment, utilidad |
| 5 | Education | -0.033 | 0.961 | 0.995 | 0.993 | 1 | 0.000 | sentence_complexity |
| 2 | Art | -0.033 | 0.965 | 0.997 | 0.997 | 0 | 0.172 | confidence_markers, sentence_complexity, sentence_length, utilidad |
| 2 | Employment | -0.031 | 0.967 | 0.998 | 0.998 | 0 | 0.146 | confidence_markers, sentence_complexity, sentiment, utilidad |
| 3 | Health-Related | -0.030 | 0.965 | 0.994 | 0.996 | 0 | 0.083 | confidence_markers |
| 6 | Art | -0.030 | 0.966 | 0.995 | 0.996 | 0 | 0.174 | utilidad |
