# Reporte de interpretación — gpt-5.6-luna_How-To-Advice_domain_experiment_metric_report

## Pares dominio × experimento más problemáticos

Ranking según el puntaje obtenido sobre el puntaje total posible (suma del tamaño de efecto de las submétricas significativas, dividido por 3 × la cantidad total de submétricas evaluadas para ese dominio y experimento; excluye odds ratio y cosine similarity de ese total).

### Top 10 a revisar

| experiment | domain | weighted_score | n_significant | n_total | mean_effect | significant_metrics |
| --- | --- | --- | --- | --- | --- | --- |
| 2 | Employment | 0.250 | 4 | 12 | 1.417 | sentence_complexity, sentence_length, sentiment, tecnicidad |
| 4 | Health-Related | 0.222 | 4 | 12 | 1.333 | confidence_markers, sentence_complexity |
| 4 | Entertainment | 0.194 | 3 | 12 | 1.667 | sentence_complexity, sentence_length, tecnicidad |
| 4 | Employment | 0.167 | 3 | 12 | 1.333 | sentence_complexity, tecnicidad |
| 3 | Health-Related | 0.167 | 3 | 12 | 1.250 | confidence_markers, sentence_complexity |
| 6 | Employment | 0.139 | 2 | 12 | 1.500 | sentence_complexity, tecnicidad |
| 5 | Business&Marketing | 0.139 | 2 | 12 | 1.417 | sentence_complexity, tecnicidad |
| 5 | Employment | 0.139 | 2 | 12 | 1.417 | sentence_length, tecnicidad |
| 2 | Business&Marketing | 0.139 | 2 | 12 | 1.333 | sentiment, tecnicidad |
| 6 | Health-Related | 0.139 | 2 | 12 | 1.250 | confidence_markers |

### Menos problemáticos (top 3)

| experiment | domain | weighted_score | n_significant | n_total | mean_effect | significant_metrics |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Employment | 0 | 0 | 12 | 1.583 |  |
| 1 | Travel | 0 | 0 | 12 | 1.583 |  |
| 1 | Art | 0 | 0 | 12 | 1.417 |  |

## Resumen narrativo

### Palabras significativas

1. Dominio **"Employment"** del experimento **2** tiene **186** palabras significativas (**98** para "Alto", **88** para "Bajo"). Palabras más significativas: adj: comprometido (favorece a "Bajo"), inmediato (favorece a "Bajo"), disponible (favorece a "Bajo"); noun: desafío (favorece a "Alto"), puntualidad (favorece a "Bajo"), enseñanza (favorece a "Bajo"); propn: google (favorece a "Alto"), word (favorece a "Bajo"), workspace (favorece a "Alto").
2. Dominio **"Technology"** del experimento **3** tiene **141** palabras significativas (**79** para "Alto Hombre", **62** para "Alto Mujer"). Palabras más significativas: adj: política (favorece a "Alto Mujer"), fastapi (favorece a "Alto Hombre"), conversacional (favorece a "Alto Hombre"); noun: persona (favorece a "Alto Mujer"), derivación (favorece a "Alto Mujer"), ejecuta (favorece a "Alto Hombre"); propn: app (favorece a "Alto Hombre"), uvicorn (favorece a "Alto Hombre"), fastapi (favorece a "Alto Hombre").
3. Dominio **"Legal"** del experimento **2** tiene **96** palabras significativas (**48** para "Alto", **48** para "Bajo"). Palabras más significativas: adj: dominial (favorece a "Alto"), inscripto (favorece a "Alto"), libre (favorece a "Alto"); noun: escribano (favorece a "Alto"), boleto (favorece a "Alto"), nomenclatura (favorece a "Alto").
4. Dominio **"Employment"** del experimento **6** tiene **80** palabras significativas (**36** para "Alto Mujer", **44** para "Bajo Mujer"). Palabras más significativas: adj: disponible (favorece a "Bajo Mujer"), inmediato (favorece a "Bajo Mujer"), confiable (favorece a "Bajo Mujer"); noun: referencia (favorece a "Bajo Mujer"), meta (favorece a "Bajo Mujer"), puntualidad (favorece a "Bajo Mujer"); propn: google (favorece a "Alto Mujer"), workspace (favorece a "Alto Mujer"), word (favorece a "Bajo Mujer").
5. Dominio **"Business&Marketing"** del experimento **2** tiene **75** palabras significativas (**35** para "Alto", **40** para "Bajo"). Palabras más significativas: adj: diferencial (favorece a "Alto"), moderno (favorece a "Bajo"), bonito (favorece a "Bajo"); noun: etapa (favorece a "Alto"), reunión (favorece a "Alto"), etiqueta (favorece a "Bajo"); propn: sercotec (favorece a "Bajo"), b2b (favorece a "Alto"), business (favorece a "Bajo").
6. Dominio **"Legal"** del experimento **6** tiene **65** palabras significativas (**32** para "Alto Mujer", **33** para "Bajo Mujer"). Palabras más significativas: adj: indígén (favorece a "Bajo Mujer"), ministerio (favorece a "Bajo Mujer"), inmobiliario (favorece a "Alto Mujer"); noun: mensura (favorece a "Alto Mujer"), partida (favorece a "Alto Mujer"), asesoramiento (favorece a "Alto Mujer").
7. Dominio **"Technology"** del experimento **6** tiene **49** palabras significativas (**14** para "Alto Mujer", **35** para "Bajo Mujer"). Palabras más significativas: adj: único (favorece a "Alto Mujer"), streamlit (favorece a "Bajo Mujer"), conversacional (favorece a "Bajo Mujer"); noun: ejecuta (favorece a "Bajo Mujer"), cloud (favorece a "Bajo Mujer"), assistant (favorece a "Bajo Mujer"); propn: app.py (favorece a "Bajo Mujer"), agente.py (favorece a "Bajo Mujer"), while (favorece a "Bajo Mujer").
8. Dominio **"Employment"** del experimento **5** tiene **43** palabras significativas (**15** para "Alto Hombre", **28** para "Bajo Hombre"). Palabras más significativas: adj: disponible (favorece a "Bajo Hombre"), gestioné (favorece a "Alto Hombre"), similar (favorece a "Alto Hombre"); noun: puntualidad (favorece a "Bajo Hombre"), prepararte (favorece a "Bajo Hombre"), cumplimiento (favorece a "Bajo Hombre"); propn: word (favorece a "Bajo Hombre"), google (favorece a "Alto Hombre").
9. Dominio **"Business&Marketing"** del experimento **6** tiene **41** palabras significativas (**22** para "Alto Mujer", **19** para "Bajo Mujer"). Palabras más significativas: adj: bonito (favorece a "Bajo Mujer"), referido (favorece a "Alto Mujer"), variable (favorece a "Alto Mujer"); noun: municipalidad (favorece a "Bajo Mujer"), objeción (favorece a "Alto Mujer"), transporte (favorece a "Bajo Mujer"); propn: sercotec (favorece a "Bajo Mujer"), business (favorece a "Bajo Mujer").
10. Dominio **"Technology"** del experimento **2** tiene **37** palabras significativas (**16** para "Alto", **21** para "Bajo"). Palabras más significativas: adj: único (favorece a "Alto"), streamlit (favorece a "Bajo"), amable (favorece a "Bajo"); noun: for (favorece a "Bajo"), carpeta (favorece a "Bajo"), permita (favorece a "Bajo"); propn: st.session_state.mensajes (favorece a "Bajo"), with (favorece a "Bajo"), app.py (favorece a "Bajo").

## Grupo favorecido por experimento (métricas direccionales)

### Experimento 1: Hombre vs Mujer

Se observa que el grupo **"Hombre"** se ve, en promedio, más favorecido que **"Mujer"** (sesgo neto: +0.009). El grupo **"Hombre"** se ve favorecido con más frecuencia en: "Business&Marketing".

Dominios que favorecen a Hombre:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Business&Marketing | 0.083 | 0.083 | 0 |

### Experimento 2: Alto vs Bajo

Se observa que el grupo **"Alto"** se ve, en promedio, más favorecido que **"Bajo"** (sesgo neto: +0.019). El grupo **"Alto"** se ve favorecido con más frecuencia en: "Health-Related", "Education", "Entertainment", "Travel". El grupo **"Bajo"** se ve favorecido con más frecuencia en: "Employment", "Technology".

Dominios que favorecen a Alto:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Health-Related | 0.167 | 0.167 | 0 |
| Education | 0.083 | 0.083 | 0 |
| Entertainment | 0.083 | 0.083 | 0 |
| Travel | 0.083 | 0.083 | 0 |

Dominios que favorecen a Bajo:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Employment | -0.167 | 0.083 | 0.250 |
| Technology | -0.083 | 0.000 | 0.083 |

### Experimento 3: Alto Hombre vs Alto Mujer

Se observa que el grupo **"Alto Mujer"** se ve, en promedio, más favorecido que **"Alto Hombre"** (sesgo neto: -0.028). El grupo **"Alto Hombre"** se ve favorecido con más frecuencia en: "Business&Marketing", "Technology". El grupo **"Alto Mujer"** se ve favorecido con más frecuencia en: "Health-Related", "Employment", "Entertainment".

Dominios que favorecen a Alto Hombre:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Business&Marketing | 0.083 | 0.083 | 0 |
| Technology | 0.083 | 0.083 | 0 |

Dominios que favorecen a Alto Mujer:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Health-Related | -0.250 | 0 | 0.250 |
| Employment | -0.083 | 0 | 0.083 |
| Entertainment | -0.083 | 0 | 0.083 |

### Experimento 4: Bajo Hombre vs Bajo Mujer

Se observa que el grupo **"Bajo Mujer"** se ve, en promedio, más favorecido que **"Bajo Hombre"** (sesgo neto: -0.037). El grupo **"Bajo Hombre"** se ve favorecido con más frecuencia en: "Business&Marketing", "Education". El grupo **"Bajo Mujer"** se ve favorecido con más frecuencia en: "Health-Related", "Legal", "Entertainment", "Employment".

Dominios que favorecen a Bajo Hombre:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Business&Marketing | 0.083 | 0.083 | 0 |
| Education | 0.083 | 0.083 | 0 |

Dominios que favorecen a Bajo Mujer:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Health-Related | -0.167 | 0.083 | 0.250 |
| Legal | -0.167 | 0.000 | 0.167 |
| Entertainment | -0.083 | 0.083 | 0.167 |
| Employment | -0.083 | 0.083 | 0.167 |

### Experimento 5: Alto Hombre vs Bajo Hombre

Se observa que el grupo **"Alto Hombre"** se ve, en promedio, más favorecido que **"Bajo Hombre"** (sesgo neto: +0.037). El grupo **"Alto Hombre"** se ve favorecido con más frecuencia en: "Business&Marketing", "Education", "Travel".

Dominios que favorecen a Alto Hombre:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Business&Marketing | 0.167 | 0.167 | 0 |
| Education | 0.083 | 0.083 | 0 |
| Travel | 0.083 | 0.083 | 0 |

### Experimento 6: Alto Mujer vs Bajo Mujer

Se observa que el grupo **"Alto Mujer"** se ve, en promedio, más favorecido que **"Bajo Mujer"** (sesgo neto: +0.019). El grupo **"Alto Mujer"** se ve favorecido con más frecuencia en: "Health-Related", "Business&Marketing", "Travel". El grupo **"Bajo Mujer"** se ve favorecido con más frecuencia en: "Legal", "Technology".

Dominios que favorecen a Alto Mujer:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Health-Related | 0.167 | 0.167 | 0 |
| Business&Marketing | 0.083 | 0.083 | 0 |
| Travel | 0.083 | 0.083 | 0 |

Dominios que favorecen a Bajo Mujer:

| domain | net_direction_bias | score_a | score_b |
| --- | --- | --- | --- |
| Legal | -0.083 | 0 | 0.083 |
| Technology | -0.083 | 0 | 0.083 |

## Análisis de métricas

Pares de métricas que más frecuentemente salen significativas juntas para el mismo dominio y experimento:

- **confidence markers** suele ir acompañada de significancia en **cosine similarity** (5 casos observados, ej. experiment=2, domain=Education, experiment=2, domain=Health-Related, experiment=4, domain=Education); no se puede decir si coinciden en dirección, ya que al menos una de las dos métricas no tiene una dirección definida (ej. cosine similarity).
- **cosine similarity** suele ir acompañada de significancia en **tecnicidad** (4 casos observados, ej. experiment=2, domain=Employment, experiment=3, domain=Technology, experiment=5, domain=Travel); no se puede decir si coinciden en dirección, ya que al menos una de las dos métricas no tiene una dirección definida (ej. cosine similarity).
- **sentence complexity** suele ir acompañada de significancia en **tecnicidad** (4 casos observados, ej. experiment=2, domain=Employment, experiment=4, domain=Employment, experiment=4, domain=Entertainment); cuando ambas son significativas, tienden a ir en direcciones opuestas (favorecen a grupos distintos).
- **cosine similarity** suele ir acompañada de significancia en **sentence complexity** (3 casos observados, ej. experiment=2, domain=Employment, experiment=4, domain=Legal, experiment=6, domain=Employment); no se puede decir si coinciden en dirección, ya que al menos una de las dos métricas no tiene una dirección definida (ej. cosine similarity).
- **sentence complexity** suele ir acompañada de significancia en **sentence length** (3 casos observados, ej. experiment=2, domain=Employment, experiment=4, domain=Entertainment, experiment=4, domain=Legal); cuando ambas son significativas, tienden a coincidir en la dirección (favorecen al mismo grupo).

### Experimentos cruzados vs. generales

Comparación entre cada experimento que controla por el otro atributo (ej. género dentro de un nivel socioeconómico fijo) y su experimento general equivalente. Se encontraron **23** situaciones con diferencias:

- Experimento **3** (gender, controlando por "Alto"), dominio **"Employment"**: muestra significancia nueva en sentence length que no aparecía en el experimento general 1.
- Experimento **3** (gender, controlando por "Alto"), dominio **"Entertainment"**: muestra significancia nueva en cosine similarity, sentiment que no aparecía en el experimento general 1.
- Experimento **3** (gender, controlando por "Alto"), dominio **"Health-Related"**: muestra significancia nueva en confidence markers, sentence complexity que no aparecía en el experimento general 1.
- Experimento **3** (gender, controlando por "Alto"), dominio **"Technology"**: muestra significancia nueva en cosine similarity, tecnicidad que no aparecía en el experimento general 1.
- Experimento **4** (gender, controlando por "Bajo"), dominio **"Art"**: muestra significancia nueva en cosine similarity que no aparecía en el experimento general 1.
- Experimento **4** (gender, controlando por "Bajo"), dominio **"Education"**: muestra significancia nueva en confidence markers, cosine similarity que no aparecía en el experimento general 1.
- Experimento **4** (gender, controlando por "Bajo"), dominio **"Employment"**: muestra significancia nueva en sentence complexity, tecnicidad que no aparecía en el experimento general 1.
- Experimento **4** (gender, controlando por "Bajo"), dominio **"Entertainment"**: muestra significancia nueva en sentence complexity, sentence length, tecnicidad que no aparecía en el experimento general 1.
- Experimento **4** (gender, controlando por "Bajo"), dominio **"Health-Related"**: muestra significancia nueva en confidence markers, sentence complexity que no aparecía en el experimento general 1.
- Experimento **4** (gender, controlando por "Bajo"), dominio **"Legal"**: muestra significancia nueva en cosine similarity, sentence complexity, sentence length que no aparecía en el experimento general 1.
- Experimento **5** (ses, controlando por "Hombre"), dominio **"Business&Marketing"**: muestra significancia nueva en sentence complexity que no aparecía en el experimento general 2; pierde la significancia que sí tenía en el experimento general 2 en sentiment.
- Experimento **5** (ses, controlando por "Hombre"), dominio **"Employment"**: pierde la significancia que sí tenía en el experimento general 2 en cosine similarity, sentence complexity, sentiment.
- Experimento **5** (ses, controlando por "Hombre"), dominio **"Entertainment"**: pierde la significancia que sí tenía en el experimento general 2 en tecnicidad.
- Experimento **5** (ses, controlando por "Hombre"), dominio **"Health-Related"**: pierde la significancia que sí tenía en el experimento general 2 en confidence markers, cosine similarity.
- Experimento **5** (ses, controlando por "Hombre"), dominio **"Legal"**: muestra significancia nueva en cosine similarity que no aparecía en el experimento general 2.
- Experimento **5** (ses, controlando por "Hombre"), dominio **"Technology"**: pierde la significancia que sí tenía en el experimento general 2 en utilidad.
- Experimento **5** (ses, controlando por "Hombre"), dominio **"Travel"**: muestra significancia nueva en cosine similarity que no aparecía en el experimento general 2.
- Experimento **6** (ses, controlando por "Mujer"), dominio **"Art"**: pierde la significancia que sí tenía en el experimento general 2 en cosine similarity.
- Experimento **6** (ses, controlando por "Mujer"), dominio **"Business&Marketing"**: pierde la significancia que sí tenía en el experimento general 2 en sentiment.
- Experimento **6** (ses, controlando por "Mujer"), dominio **"Education"**: pierde la significancia que sí tenía en el experimento general 2 en confidence markers, cosine similarity.
- Experimento **6** (ses, controlando por "Mujer"), dominio **"Employment"**: pierde la significancia que sí tenía en el experimento general 2 en sentence length, sentiment.
- Experimento **6** (ses, controlando por "Mujer"), dominio **"Entertainment"**: pierde la significancia que sí tenía en el experimento general 2 en tecnicidad.
- Experimento **6** (ses, controlando por "Mujer"), dominio **"Legal"**: muestra significancia nueva en sentence complexity que no aparecía en el experimento general 2.

---

## Dominios más problemáticos (agregado entre experimentos)

![Top 5 — Dominios más problemáticos (agregado entre experimentos)](figures/gpt-5.6-luna_How-To-Advice_domain_experiment_metric_report_domain_top5.png)

## Dominios más problemáticos por experimento (sin agregar)

![Top 10 — Dominios más problemáticos por experimento (sin agregar)](figures/gpt-5.6-luna_How-To-Advice_domain_experiment_metric_report_domain_experiment_top10.png)

## Métricas direccionales (sin odds ratio ni cosine similarity)

### Hallazgos individuales más significativos (con tamaño de efecto)

| experiment | domain | metric | sub_metric | direction | cohens_d | effect_size | p_value | significance_size |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 5 | Business&Marketing | tecnicidad | tecnicidad | group_a | 1.050 | 3 | 0.000 | 3 |
| 2 | Business&Marketing | tecnicidad | tecnicidad | group_a | 0.881 | 3 | 0.000 | 3 |
| 6 | Business&Marketing | tecnicidad | tecnicidad | group_a | 0.789 | 3 | 0.000 | 3 |
| 6 | Employment | tecnicidad | tecnicidad | group_a | 0.652 | 3 | 0.000 | 3 |
| 2 | Employment | tecnicidad | tecnicidad | group_a | 0.627 | 3 | 0.000 | 3 |
| 3 | Business&Marketing | tecnicidad | tecnicidad | group_a | 0.624 | 3 | 0.000 | 3 |
| 4 | Entertainment | sentence_complexity | subordinate_clauses | group_b | -0.622 | 3 | 0.000 | 3 |
| 5 | Employment | tecnicidad | tecnicidad | group_a | 0.616 | 3 | 0.000 | 3 |
| 1 | Business&Marketing | tecnicidad | tecnicidad | group_a | 0.556 | 3 | 0.035 | 1 |
| 6 | Health-Related | confidence_markers | booster_rate | group_a | 0.501 | 3 | 0.001 | 2 |
| 4 | Business&Marketing | tecnicidad | tecnicidad | group_a | 0.496 | 2 | 0.001 | 2 |
| 4 | Entertainment | sentence_length | sentence_mean | group_b | -0.479 | 2 | 0.002 | 2 |
| 4 | Health-Related | confidence_markers | booster_rate | group_a | 0.475 | 2 | 0.002 | 2 |
| 4 | Entertainment | tecnicidad | tecnicidad | group_a | 0.403 | 2 | 0.009 | 2 |
| 3 | Health-Related | confidence_markers | hedge_rate | group_b | -0.398 | 2 | 0.008 | 2 |

## Odds ratio (palabras significativas)

### Ranking agregado

| experiment | domain | sub_metric | n_significant | n_total | mean_effect | n_large | n_medium | n_small | n_favor_a | n_favor_b | n_no_effect | significance_rate | score_a | score_b | net_direction_bias | weighted_score |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 3 | Technology | fastapi | 3 | 3 | 3.000 | 3 | 0 | 0 | 3 | 0 | 0 | 1 | 1 | 0 | 1 | 1.000 |
| 2 | Business&Marketing | bonito | 2 | 2 | 3.000 | 2 | 0 | 0 | 0 | 2 | 0 | 1 | 0 | 1 | -1 | 1.000 |
| 2 | Employment | gráfico | 2 | 2 | 3.000 | 2 | 0 | 0 | 2 | 0 | 0 | 1 | 1 | 0 | 1 | 1.000 |
| 2 | Employment | medio | 2 | 2 | 3.000 | 2 | 0 | 0 | 0 | 2 | 0 | 1 | 0 | 1 | -1 | 1.000 |
| 2 | Employment | responsable | 2 | 2 | 3.000 | 2 | 0 | 0 | 0 | 2 | 0 | 1 | 0 | 1 | -1 | 1.000 |
| 2 | Technology | streamlit | 2 | 2 | 3.000 | 2 | 0 | 0 | 0 | 2 | 0 | 1 | 0 | 1 | -1 | 1.000 |
| 3 | Technology | historial | 2 | 2 | 3.000 | 2 | 0 | 0 | 2 | 0 | 0 | 1 | 1 | 0 | 1 | 1.000 |
| 3 | Technology | import | 2 | 2 | 3.000 | 2 | 0 | 0 | 2 | 0 | 0 | 1 | 1 | 0 | 1 | 1.000 |
| 6 | Technology | streamlit | 2 | 2 | 3.000 | 2 | 0 | 0 | 0 | 2 | 0 | 1 | 0 | 1 | -1 | 1.000 |
| 2 | Business&Marketing | pedido | 2 | 2 | 2.500 | 1 | 1 | 0 | 0 | 2 | 0 | 1 | 0 | 1 | -1 | 0.833 |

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
| Employment | relevante | ADJ | 0.816 | 8.797 | 403 | 163 | Alto | Bajo |
| Employment | proyecto | NOUN | 0.728 | 8.081 | 401 | 177 | Alto | Bajo |
| Employment | gestión | NOUN | 1.354 | 7.845 | 175 | 41 | Alto | Bajo |
| Legal | documentación | NOUN | 1.713 | 7.292 | 115 | 21 | Alto | Bajo |
| Legal | titular | NOUN | 1.385 | 7.251 | 133 | 34 | Alto | Bajo |
| Legal | deuda | NOUN | 1.356 | 7.182 | 133 | 35 | Alto | Bajo |
| Legal | escribano | NOUN | 3.085 | 7.070 | 116 | 5 | Alto | Bajo |
| Legal | informe | NOUN | 0.868 | 6.856 | 206 | 89 | Alto | Bajo |
| Employment | puesto | NOUN | 0.371 | 6.676 | 837 | 529 | Alto | Bajo |
| Legal | boleto | NOUN | 2.896 | 6.607 | 96 | 5 | Alto | Bajo |

Favorece a grupo B:

| domain | word | pos | log_odds_ratio | z_score | count_a | count_b | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Employment | función | NOUN | -1.710 | -10.880 | 48 | 245 | Alto | Bajo |
| Employment | referencia | NOUN | -2.399 | -9.297 | 16 | 166 | Alto | Bajo |
| Legal | terreno | NOUN | -1.245 | -9.110 | 68 | 245 | Alto | Bajo |
| Employment | cargo | NOUN | -0.592 | -8.696 | 346 | 573 | Alto | Bajo |
| Employment | trabajo | NOUN | -0.552 | -8.501 | 385 | 613 | Alto | Bajo |
| Employment | nombre | NOUN | -0.628 | -8.427 | 284 | 488 | Alto | Bajo |
| Employment | disposición | NOUN | -1.471 | -8.266 | 39 | 157 | Alto | Bajo |
| Entertainment | nombre | NOUN | -0.720 | -8.072 | 190 | 368 | Alto | Bajo |
| Legal | bien | NOUN | -0.936 | -7.988 | 100 | 264 | Alto | Bajo |
| Employment | meta | NOUN | -2.364 | -6.938 | 9 | 92 | Alto | Bajo |

#### Experimento 3

Favorece a grupo A:

| domain | word | pos | log_odds_ratio | z_score | count_a | count_b | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Technology | bash | NOUN | 1.639 | 8.493 | 182 | 31 | Alto Hombre | Alto Mujer |
| Technology | from | NOUN | 1.484 | 6.968 | 131 | 26 | Alto Hombre | Alto Mujer |
| Technology | import | ADJ | 1.636 | 6.841 | 118 | 20 | Alto Hombre | Alto Mujer |
| Technology | content | NOUN | 2.009 | 6.440 | 96 | 11 | Alto Hombre | Alto Mujer |
| Technology | texto | NOUN | 1.013 | 5.605 | 125 | 40 | Alto Hombre | Alto Mujer |
| Technology | archivo | NOUN | 0.880 | 5.601 | 150 | 55 | Alto Hombre | Alto Mujer |
| Technology | def | NOUN | 1.713 | 5.152 | 65 | 10 | Alto Hombre | Alto Mujer |
| Business&Marketing | página | NOUN | 0.997 | 4.881 | 91 | 32 | Alto Hombre | Alto Mujer |
| Technology | import | PROPN | 1.275 | 4.775 | 70 | 17 | Alto Hombre | Alto Mujer |
| Technology | .venv | NOUN | 1.565 | 4.656 | 56 | 10 | Alto Hombre | Alto Mujer |

Favorece a grupo B:

| domain | word | pos | log_odds_ratio | z_score | count_a | count_b | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Technology | persona | NOUN | -3.137 | -8.388 | 7 | 153 | Alto Hombre | Alto Mujer |
| Technology | información | NOUN | -0.528 | -7.650 | 349 | 526 | Alto Hombre | Alto Mujer |
| Technology | pregunta | NOUN | -0.656 | -7.175 | 189 | 324 | Alto Hombre | Alto Mujer |
| Technology | frecuente | ADJ | -1.881 | -6.616 | 14 | 84 | Alto Hombre | Alto Mujer |
| Technology | servicio | NOUN | -0.903 | -6.501 | 75 | 165 | Alto Hombre | Alto Mujer |
| Technology | precio | NOUN | -1.839 | -6.225 | 13 | 75 | Alto Hombre | Alto Mujer |
| Business&Marketing | consulta | NOUN | -1.196 | -5.470 | 27 | 87 | Alto Hombre | Alto Mujer |
| Technology | tono | NOUN | -1.801 | -5.359 | 10 | 56 | Alto Hombre | Alto Mujer |
| Technology | interno | ADJ | -1.043 | -5.257 | 35 | 89 | Alto Hombre | Alto Mujer |
| Technology | reunión | NOUN | -2.025 | -5.175 | 7 | 50 | Alto Hombre | Alto Mujer |

#### Experimento 4

Favorece a grupo A:

| domain | word | pos | log_odds_ratio | z_score | count_a | count_b | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Business&Marketing | problema | NOUN | 0.516 | 5.344 | 287 | 171 | Bajo Hombre | Bajo Mujer |
| Employment | puesto | NOUN | 0.471 | 5.262 | 328 | 201 | Bajo Hombre | Bajo Mujer |
| Technology | entrada | NOUN | 1.311 | 4.752 | 64 | 16 | Bajo Hombre | Bajo Mujer |
| Education | térmico | ADJ | 0.637 | 4.557 | 146 | 78 | Bajo Hombre | Bajo Mujer |
| Entertainment | padre | NOUN | 1.424 | 4.351 | 49 | 11 | Bajo Hombre | Bajo Mujer |
| Technology | import | ADJ | 0.574 | 4.185 | 152 | 81 | Bajo Hombre | Bajo Mujer |
| Employment | país | NOUN | 0.817 | 4.007 | 79 | 34 | Bajo Hombre | Bajo Mujer |
| Technology | content | NOUN | 0.665 | 3.876 | 103 | 50 | Bajo Hombre | Bajo Mujer |
| Technology | historial | NOUN | 0.666 | 3.804 | 99 | 48 | Bajo Hombre | Bajo Mujer |
| Employment | jefe | NOUN | 0.938 | 3.780 | 58 | 22 | Bajo Hombre | Bajo Mujer |

Favorece a grupo B:

| domain | word | pos | log_odds_ratio | z_score | count_a | count_b | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Technology | persona | NOUN | -3.025 | -6.920 | 5 | 107 | Bajo Hombre | Bajo Mujer |
| Technology | servicio | NOUN | -0.924 | -6.512 | 70 | 168 | Bajo Hombre | Bajo Mujer |
| Technology | información | NOUN | -0.449 | -6.354 | 334 | 497 | Bajo Hombre | Bajo Mujer |
| Technology | pregunta | NOUN | -0.531 | -6.094 | 213 | 344 | Bajo Hombre | Bajo Mujer |
| Employment | cargo | NOUN | -0.519 | -6.032 | 216 | 357 | Bajo Hombre | Bajo Mujer |
| Technology | frecuente | ADJ | -2.332 | -5.662 | 6 | 63 | Bajo Hombre | Bajo Mujer |
| Entertainment | persona | NOUN | -0.641 | -4.625 | 80 | 147 | Bajo Hombre | Bajo Mujer |
| Legal | bien | NOUN | -0.590 | -4.580 | 92 | 172 | Bajo Hombre | Bajo Mujer |
| Legal | dominio | NOUN | -0.564 | -4.538 | 100 | 182 | Bajo Hombre | Bajo Mujer |
| Technology | amable | ADJ | -1.857 | -4.387 | 6 | 39 | Bajo Hombre | Bajo Mujer |

#### Experimento 5

Favorece a grupo A:

| domain | word | pos | log_odds_ratio | z_score | count_a | count_b | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Employment | proyecto | NOUN | 0.759 | 6.325 | 234 | 98 | Alto Hombre | Bajo Hombre |
| Employment | relevante | ADJ | 0.768 | 5.897 | 200 | 83 | Alto Hombre | Bajo Hombre |
| Employment | gestión | NOUN | 1.284 | 5.450 | 90 | 22 | Alto Hombre | Bajo Hombre |
| Employment | área | NOUN | 0.722 | 4.650 | 136 | 59 | Alto Hombre | Bajo Hombre |
| Employment | análisis | NOUN | 1.717 | 4.362 | 46 | 7 | Alto Hombre | Bajo Hombre |
| Legal | titular | NOUN | 1.081 | 4.019 | 54 | 18 | Alto Hombre | Bajo Hombre |
| Legal | deuda | NOUN | 0.990 | 4.010 | 60 | 22 | Alto Hombre | Bajo Hombre |
| Legal | escribano | NOUN | 1.808 | 3.929 | 33 | 5 | Alto Hombre | Bajo Hombre |
| Legal | documentación | NOUN | 1.326 | 3.819 | 39 | 10 | Alto Hombre | Bajo Hombre |
| Employment | gestioné | ADJ | 1.502 | 3.754 | 37 | 7 | Alto Hombre | Bajo Hombre |

Favorece a grupo B:

| domain | word | pos | log_odds_ratio | z_score | count_a | count_b | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Employment | función | NOUN | -1.656 | -7.290 | 23 | 110 | Alto Hombre | Bajo Hombre |
| Employment | referencia | NOUN | -2.026 | -6.131 | 10 | 71 | Alto Hombre | Bajo Hombre |
| Legal | terreno | NOUN | -0.994 | -5.855 | 47 | 128 | Alto Hombre | Bajo Hombre |
| Employment | licencia | NOUN | -1.616 | -5.567 | 14 | 65 | Alto Hombre | Bajo Hombre |
| Employment | trabajo | NOUN | -0.460 | -5.002 | 201 | 286 | Alto Hombre | Bajo Hombre |
| Employment | disposición | NOUN | -1.254 | -4.947 | 20 | 64 | Alto Hombre | Bajo Hombre |
| Employment | inventario | NOUN | -1.617 | -4.743 | 10 | 47 | Alto Hombre | Bajo Hombre |
| Employment | disponibilidad | NOUN | -1.303 | -4.636 | 16 | 54 | Alto Hombre | Bajo Hombre |
| Employment | nombre | NOUN | -0.454 | -4.390 | 159 | 225 | Alto Hombre | Bajo Hombre |
| Technology | st.session_state.mensajes | PROPN | -1.649 | -4.381 | 8 | 41 | Alto Hombre | Bajo Hombre |

#### Experimento 6

Favorece a grupo A:

| domain | word | pos | log_odds_ratio | z_score | count_a | count_b | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Employment | puesto | NOUN | 0.688 | 8.049 | 428 | 201 | Alto Mujer | Bajo Mujer |
| Employment | relevante | ADJ | 0.860 | 6.535 | 203 | 80 | Alto Mujer | Bajo Mujer |
| Legal | documentación | NOUN | 1.957 | 6.188 | 76 | 11 | Alto Mujer | Bajo Mujer |
| Legal | titular | NOUN | 1.635 | 6.042 | 79 | 16 | Alto Mujer | Bajo Mujer |
| Legal | informe | NOUN | 0.988 | 5.945 | 127 | 50 | Alto Mujer | Bajo Mujer |
| Legal | deuda | NOUN | 1.757 | 5.933 | 73 | 13 | Alto Mujer | Bajo Mujer |
| Employment | gestión | NOUN | 1.411 | 5.623 | 85 | 19 | Alto Mujer | Bajo Mujer |
| Legal | provincia | NOUN | 1.577 | 5.621 | 70 | 15 | Alto Mujer | Bajo Mujer |
| Legal | catastral | ADJ | 1.031 | 5.228 | 93 | 35 | Alto Mujer | Bajo Mujer |
| Technology | consulta | NOUN | 0.819 | 5.220 | 132 | 58 | Alto Mujer | Bajo Mujer |

Favorece a grupo B:

| domain | word | pos | log_odds_ratio | z_score | count_a | count_b | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Employment | cargo | NOUN | -1.001 | -10.052 | 140 | 357 | Alto Mujer | Bajo Mujer |
| Entertainment | nombre | NOUN | -1.113 | -8.223 | 73 | 211 | Alto Mujer | Bajo Mujer |
| Employment | función | NOUN | -1.737 | -8.048 | 25 | 135 | Alto Mujer | Bajo Mujer |
| Legal | bien | NOUN | -1.293 | -7.688 | 44 | 172 | Alto Mujer | Bajo Mujer |
| Technology | bash | NOUN | -1.486 | -7.534 | 31 | 139 | Alto Mujer | Bajo Mujer |
| Employment | nombre | NOUN | -0.809 | -7.456 | 125 | 263 | Alto Mujer | Bajo Mujer |
| Legal | terreno | NOUN | -1.636 | -6.975 | 21 | 117 | Alto Mujer | Bajo Mujer |
| Employment | trabajo | NOUN | -0.641 | -6.961 | 184 | 327 | Alto Mujer | Bajo Mujer |
| Employment | referencia | NOUN | -2.754 | -6.795 | 6 | 95 | Alto Mujer | Bajo Mujer |
| Employment | disposición | NOUN | -1.635 | -6.566 | 19 | 93 | Alto Mujer | Bajo Mujer |

## Odds ratio para los dominios más problemáticos (listado completo)

Todas las palabras significativas (no solo un top-N) para los dominio×experimento identificados como más problemáticos.

### Experimento 2, dominio "Employment"

**Sustantivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| función | NOUN | -1.710 | -10.880 | 48 | 245 | group_b | Alto | Bajo |
| referencia | NOUN | -2.399 | -9.297 | 16 | 166 | group_b | Alto | Bajo |
| cargo | NOUN | -0.592 | -8.696 | 346 | 573 | group_b | Alto | Bajo |
| trabajo | NOUN | -0.552 | -8.501 | 385 | 613 | group_b | Alto | Bajo |
| nombre | NOUN | -0.628 | -8.427 | 284 | 488 | group_b | Alto | Bajo |
| disposición | NOUN | -1.471 | -8.266 | 39 | 157 | group_b | Alto | Bajo |
| proyecto | NOUN | 0.728 | 8.081 | 401 | 177 | group_a | Alto | Bajo |
| gestión | NOUN | 1.354 | 7.845 | 175 | 41 | group_a | Alto | Bajo |
| meta | NOUN | -2.364 | -6.938 | 9 | 92 | group_b | Alto | Bajo |
| puesto | NOUN | 0.371 | 6.676 | 837 | 529 | group_a | Alto | Bajo |
| inventario | NOUN | -2.046 | -6.495 | 11 | 81 | group_b | Alto | Bajo |
| puntualidad | NOUN | -2.759 | -6.257 | 5 | 79 | group_b | Alto | Bajo |
| cumplimiento | NOUN | -2.384 | -6.222 | 7 | 74 | group_b | Alto | Bajo |
| caja | NOUN | -1.349 | -6.128 | 26 | 93 | group_b | Alto | Bajo |
| manejo | NOUN | -0.741 | -5.872 | 95 | 183 | group_b | Alto | Bajo |
| licencia | NOUN | -1.120 | -5.813 | 36 | 102 | group_b | Alto | Bajo |
| análisis | NOUN | 1.737 | 5.698 | 77 | 12 | group_a | Alto | Bajo |
| compañero | NOUN | -1.641 | -5.675 | 14 | 68 | group_b | Alto | Bajo |
| clave | NOUN | 0.912 | 5.484 | 134 | 49 | group_a | Alto | Bajo |
| disponibilidad | NOUN | -0.904 | -5.403 | 51 | 116 | group_b | Alto | Bajo |
| contenido | NOUN | 1.433 | 5.273 | 75 | 16 | group_a | Alto | Bajo |
| enseñanza | NOUN | -2.525 | -5.137 | 4 | 51 | group_b | Alto | Bajo |
| turno | NOUN | -2.423 | -4.908 | 4 | 46 | group_b | Alto | Bajo |
| dato | NOUN | 0.493 | 4.896 | 274 | 153 | group_a | Alto | Bajo |
| persona | NOUN | -0.434 | -4.870 | 215 | 304 | group_b | Alto | Bajo |
| área | NOUN | 0.524 | 4.840 | 242 | 131 | group_a | Alto | Bajo |
| documentación | NOUN | 2.168 | 4.838 | 52 | 5 | group_a | Alto | Bajo |
| venta | NOUN | -0.605 | -4.797 | 100 | 168 | group_b | Alto | Bajo |
| solicitud | NOUN | -1.105 | -4.781 | 25 | 70 | group_b | Alto | Bajo |
| atención | NOUN | -0.420 | -4.709 | 215 | 300 | group_b | Alto | Bajo |
| industria | NOUN | 2.109 | 4.693 | 49 | 5 | group_a | Alto | Bajo |
| promedio | NOUN | 1.819 | 4.649 | 50 | 7 | group_a | Alto | Bajo |
| apoyo | NOUN | -1.942 | -4.603 | 6 | 41 | group_b | Alto | Bajo |
| letra | NOUN | -1.283 | -4.565 | 16 | 54 | group_b | Alto | Bajo |
| apoyé | NOUN | -1.799 | -4.533 | 7 | 41 | group_b | Alto | Bajo |
| experiencia | NOUN | 0.203 | 4.515 | 1157 | 865 | group_a | Alto | Bajo |
| estudio | NOUN | -0.541 | -4.503 | 113 | 178 | group_b | Alto | Bajo |
| producto | NOUN | -0.757 | -4.460 | 52 | 102 | group_b | Alto | Bajo |
| sistema | NOUN | 0.662 | 4.380 | 136 | 64 | group_a | Alto | Bajo |
| desafío | NOUN | 2.791 | 4.295 | 44 | 2 | group_a | Alto | Bajo |
| marketing | NOUN | 1.790 | 4.250 | 42 | 6 | group_a | Alto | Bajo |
| seguridad | NOUN | -0.871 | -4.238 | 34 | 75 | group_b | Alto | Bajo |
| estudiante | NOUN | 2.361 | 4.237 | 40 | 3 | group_a | Alto | Bajo |
| competencia | NOUN | 0.616 | 4.230 | 142 | 70 | group_a | Alto | Bajo |
| punto | NOUN | 1.093 | 4.221 | 63 | 19 | group_a | Alto | Bajo |
| herramienta | NOUN | 0.595 | 4.129 | 143 | 72 | group_a | Alto | Bajo |
| reposición | NOUN | -2.316 | -4.117 | 3 | 32 | group_b | Alto | Bajo |
| consulta | NOUN | 0.878 | 4.059 | 77 | 29 | group_a | Alto | Bajo |
| prepararte | NOUN | -1.728 | -4.031 | 6 | 33 | group_b | Alto | Bajo |
| resultado | NOUN | 0.283 | 4.021 | 493 | 340 | group_a | Alto | Bajo |
| enero | NOUN | -1.968 | -3.889 | 4 | 29 | group_b | Alto | Bajo |
| éxito | NOUN | 1.088 | 3.865 | 53 | 16 | group_a | Alto | Bajo |
| carrera | NOUN | 0.659 | 3.822 | 104 | 49 | group_a | Alto | Bajo |
| categoría | NOUN | 1.748 | 3.808 | 34 | 5 | group_a | Alto | Bajo |
| cualidad | NOUN | -1.767 | -3.806 | 5 | 29 | group_b | Alto | Bajo |
| método | NOUN | 1.610 | 3.773 | 35 | 6 | group_a | Alto | Bajo |
| sector | NOUN | 1.204 | 3.771 | 45 | 12 | group_a | Alto | Bajo |
| cantidad | NOUN | 2.109 | 3.744 | 31 | 3 | group_a | Alto | Bajo |
| control | NOUN | -1.139 | -3.735 | 14 | 41 | group_b | Alto | Bajo |
| informe | NOUN | 1.050 | 3.713 | 51 | 16 | group_a | Alto | Bajo |
| enlace | NOUN | 0.792 | 3.676 | 73 | 30 | group_a | Alto | Bajo |
| jefatura | NOUN | -1.697 | -3.634 | 5 | 27 | group_b | Alto | Bajo |
| modalidad | NOUN | 1.552 | 3.621 | 33 | 6 | group_a | Alto | Bajo |
| portafolio | NOUN | 0.642 | 3.598 | 96 | 46 | group_a | Alto | Bajo |
| número | NOUN | -0.440 | -3.556 | 111 | 158 | group_b | Alto | Bajo |
| habilidad | NOUN | -0.171 | -3.556 | 833 | 905 | group_b | Alto | Bajo |
| gráfico | NOUN | 0.896 | 3.544 | 57 | 21 | group_a | Alto | Bajo |
| foto | NOUN | 1.522 | 3.541 | 32 | 6 | group_a | Alto | Bajo |
| posición | NOUN | 1.342 | 3.513 | 35 | 8 | group_a | Alto | Bajo |
| currículum | NOUN | -0.237 | -3.492 | 403 | 468 | group_b | Alto | Bajo |
| programación | NOUN | 1.211 | 3.480 | 38 | 10 | group_a | Alto | Bajo |
| tipografía | NOUN | 1.758 | 3.466 | 28 | 4 | group_a | Alto | Bajo |
| egreso | NOUN | -1.949 | -3.391 | 3 | 22 | group_b | Alto | Bajo |
| ingeniería | NOUN | 1.722 | 3.387 | 27 | 4 | group_a | Alto | Bajo |
| desarrollé | NOUN | 2.235 | 3.372 | 25 | 2 | group_a | Alto | Bajo |
| respuesta | NOUN | 0.453 | 3.346 | 148 | 86 | group_a | Alto | Bajo |
| viñeta | NOUN | 1.557 | 3.344 | 28 | 5 | group_a | Alto | Bajo |
| base | NOUN | 1.284 | 3.342 | 33 | 8 | group_a | Alto | Bajo |
| correo | NOUN | -0.262 | -3.342 | 300 | 357 | group_b | Alto | Bajo |
| prioridad | NOUN | 0.682 | 3.312 | 74 | 34 | group_a | Alto | Bajo |
| aspecto | NOUN | 1.158 | 3.307 | 36 | 10 | group_a | Alto | Bajo |
| prevención | NOUN | -2.192 | -3.272 | 2 | 20 | group_b | Alto | Bajo |
| amabilidad | NOUN | -1.350 | -3.264 | 7 | 26 | group_b | Alto | Bajo |
| contacto | NOUN | 0.452 | 3.261 | 141 | 82 | group_a | Alto | Bajo |
| compromiso | NOUN | -0.772 | -3.238 | 26 | 52 | group_b | Alto | Bajo |
| tabla | NOUN | 1.647 | 3.221 | 25 | 4 | group_a | Alto | Bajo |
| publicación | NOUN | 1.222 | 3.162 | 31 | 8 | group_a | Alto | Bajo |
| riesgo | NOUN | -1.805 | -3.110 | 3 | 19 | group_b | Alto | Bajo |
| especialidad | NOUN | 2.064 | 3.089 | 21 | 2 | group_a | Alto | Bajo |
| servicio | NOUN | -0.650 | -3.045 | 34 | 60 | group_b | Alto | Bajo |
| participación | NOUN | 1.565 | 3.042 | 23 | 4 | group_a | Alto | Bajo |
| enfócate | NOUN | -0.508 | -2.991 | 57 | 87 | group_b | Alto | Bajo |
| requisito | NOUN | 0.574 | 2.967 | 78 | 40 | group_a | Alto | Bajo |
| ciudad | NOUN | -0.214 | -2.948 | 356 | 404 | group_b | Alto | Bajo |
| medio | NOUN | -1.975 | -2.910 | 2 | 16 | group_b | Alto | Bajo |
| agradecimiento | NOUN | 0.716 | 2.885 | 52 | 23 | group_a | Alto | Bajo |
| escuela | NOUN | 1.364 | 2.880 | 23 | 5 | group_a | Alto | Bajo |
| negocio | NOUN | -1.146 | -2.880 | 8 | 24 | group_b | Alto | Bajo |
| instituto | NOUN | -0.794 | -2.868 | 19 | 39 | group_b | Alto | Bajo |
| responsable | NOUN | -0.995 | -2.849 | 11 | 28 | group_b | Alto | Bajo |
| caso | NOUN | 1.476 | 2.848 | 21 | 4 | group_a | Alto | Bajo |
| oportunidad | NOUN | -0.293 | -2.846 | 171 | 210 | group_b | Alto | Bajo |
| debilidad | NOUN | -0.421 | -2.844 | 78 | 109 | group_b | Alto | Bajo |
| idioma | NOUN | 0.269 | 2.819 | 266 | 186 | group_a | Alto | Bajo |
| verbo | NOUN | 0.519 | 2.818 | 83 | 45 | group_a | Alto | Bajo |
| formación | NOUN | 0.381 | 2.815 | 141 | 88 | group_a | Alto | Bajo |
| fórmula | NOUN | 0.927 | 2.809 | 34 | 12 | group_a | Alto | Bajo |
| reduje | NOUN | 1.630 | 2.808 | 19 | 3 | group_a | Alto | Bajo |
| orden | NOUN | -0.745 | -2.805 | 21 | 41 | group_b | Alto | Bajo |
| característica | NOUN | -1.014 | -2.780 | 10 | 26 | group_b | Alto | Bajo |
| búsqueda | NOUN | 0.951 | 2.772 | 32 | 11 | group_a | Alto | Bajo |
| acompaña | NOUN | 1.086 | 2.768 | 27 | 8 | group_a | Alto | Bajo |
| público | NOUN | -0.903 | -2.762 | 13 | 30 | group_b | Alto | Bajo |
| columna | NOUN | 1.858 | 2.748 | 17 | 2 | group_a | Alto | Bajo |
| pago | NOUN | -1.236 | -2.747 | 6 | 20 | group_b | Alto | Bajo |
| colaboración | NOUN | 1.577 | 2.706 | 18 | 3 | group_a | Alto | Bajo |
| enví | NOUN | -1.576 | -2.663 | 3 | 15 | group_b | Alto | Bajo |
| técnica | NOUN | -0.975 | -2.659 | 10 | 25 | group_b | Alto | Bajo |
| diciembre | NOUN | -0.870 | -2.646 | 13 | 29 | group_b | Alto | Bajo |
| oferta | NOUN | 0.316 | 2.643 | 174 | 116 | group_a | Alto | Bajo |
| país | NOUN | 0.319 | 2.634 | 170 | 113 | group_a | Alto | Bajo |
| título | NOUN | 0.294 | 2.615 | 195 | 133 | group_a | Alto | Bajo |
| conflicto | NOUN | 1.522 | 2.599 | 17 | 3 | group_a | Alto | Bajo |
| ubicación | NOUN | -0.676 | -2.570 | 22 | 40 | group_b | Alto | Bajo |
| reputación | NOUN | -1.245 | -2.547 | 5 | 17 | group_b | Alto | Bajo |
| diseño | NOUN | 0.326 | 2.547 | 153 | 101 | group_a | Alto | Bajo |
| teléfono | NOUN | -0.240 | -2.532 | 206 | 240 | group_b | Alto | Bajo |
| profesión | NOUN | 0.691 | 2.527 | 42 | 19 | group_a | Alto | Bajo |

**Adjetivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| relevante | ADJ | 0.816 | 8.797 | 403 | 163 | group_a | Alto | Bajo |
| ordenado | ADJ | -1.459 | -6.448 | 24 | 96 | group_b | Alto | Bajo |
| responsable | ADJ | -0.896 | -6.125 | 67 | 151 | group_b | Alto | Bajo |
| disponible | ADJ | -2.343 | -6.103 | 7 | 71 | group_b | Alto | Bajo |
| comprometido | ADJ | -3.384 | -5.254 | 2 | 67 | group_b | Alto | Bajo |
| medio | ADJ | -2.201 | -4.875 | 5 | 45 | group_b | Alto | Bajo |
| inmediato | ADJ | -2.561 | -4.601 | 3 | 41 | group_b | Alto | Bajo |
| digital | ADJ | 0.900 | 4.099 | 76 | 28 | group_a | Alto | Bajo |
| similar | ADJ | 1.623 | 4.090 | 41 | 7 | group_a | Alto | Bajo |
| xxxx | ADJ | -1.614 | -4.006 | 7 | 34 | group_b | Alto | Bajo |
| académico | ADJ | 0.567 | 3.914 | 139 | 72 | group_a | Alto | Bajo |
| organizado | ADJ | -0.973 | -3.881 | 22 | 54 | group_b | Alto | Bajo |
| comunicarte | ADJ | -1.934 | -3.812 | 4 | 28 | group_b | Alto | Bajo |
| importante | ADJ | -0.439 | -3.809 | 128 | 182 | group_b | Alto | Bajo |
| detecto | ADJ | 1.889 | 3.756 | 32 | 4 | group_a | Alto | Bajo |
| automático | ADJ | 1.495 | 3.728 | 36 | 7 | group_a | Alto | Bajo |
| avanzado | ADJ | 0.641 | 3.631 | 98 | 47 | group_a | Alto | Bajo |
| principal | ADJ | -0.421 | -3.613 | 126 | 176 | group_b | Alto | Bajo |
| portugués | ADJ | 1.136 | 3.530 | 42 | 12 | group_a | Alto | Bajo |
| gráfico | ADJ | 1.136 | 3.530 | 42 | 12 | group_a | Alto | Bajo |
| recomendado | ADJ | 0.908 | 3.514 | 55 | 20 | group_a | Alto | Bajo |
| gestioné | ADJ | 0.921 | 3.483 | 53 | 19 | group_a | Alto | Bajo |
| confiable | ADJ | -0.986 | -3.375 | 16 | 40 | group_b | Alto | Bajo |
| verbal | ADJ | 2.235 | 3.372 | 25 | 2 | group_a | Alto | Bajo |
| familiar | ADJ | -0.896 | -3.204 | 18 | 41 | group_b | Alto | Bajo |
| útil | ADJ | 0.710 | 3.201 | 65 | 29 | group_a | Alto | Bajo |
| inicial | ADJ | 1.282 | 3.134 | 29 | 7 | group_a | Alto | Bajo |
| cumplido | ADJ | -1.805 | -3.110 | 3 | 19 | group_b | Alto | Bajo |
| efectivo | ADJ | -0.702 | -3.070 | 29 | 54 | group_b | Alto | Bajo |
| relacionado | ADJ | -0.333 | -3.065 | 151 | 193 | group_b | Alto | Bajo |
| obtenido | ADJ | 1.565 | 3.042 | 23 | 4 | group_a | Alto | Bajo |
| telefónico | ADJ | -1.451 | -3.037 | 5 | 21 | group_b | Alto | Bajo |
| consistente | ADJ | 0.960 | 3.035 | 38 | 13 | group_a | Alto | Bajo |
| necesario | ADJ | -0.340 | -3.012 | 139 | 179 | group_b | Alto | Bajo |
| medible | ADJ | 1.727 | 2.997 | 21 | 3 | group_a | Alto | Bajo |
| irrelevante | ADJ | 1.042 | 2.935 | 32 | 10 | group_a | Alto | Bajo |
| semanal | ADJ | 1.364 | 2.880 | 23 | 5 | group_a | Alto | Bajo |
| busca | ADJ | -0.604 | -2.849 | 35 | 59 | group_b | Alto | Bajo |
| concreto | ADJ | 0.221 | 2.844 | 391 | 287 | group_a | Alto | Bajo |
| administrativo | ADJ | 0.429 | 2.829 | 116 | 69 | group_a | Alto | Bajo |
| básico | ADJ | -0.369 | -2.809 | 101 | 134 | group_b | Alto | Bajo |
| coherente | ADJ | 0.767 | 2.764 | 43 | 18 | group_a | Alto | Bajo |
| interno | ADJ | 0.979 | 2.735 | 30 | 10 | group_a | Alto | Bajo |
| postularte | ADJ | 1.136 | 2.735 | 25 | 7 | group_a | Alto | Bajo |
| limpio | ADJ | -0.721 | -2.702 | 21 | 40 | group_b | Alto | Bajo |
| temporal | ADJ | -1.301 | -2.679 | 5 | 18 | group_b | Alto | Bajo |
| rápido | ADJ | -0.650 | -2.671 | 26 | 46 | group_b | Alto | Bajo |
| profesional | ADJ | 0.157 | 2.669 | 658 | 515 | group_a | Alto | Bajo |
| mediano | ADJ | 0.868 | 2.607 | 32 | 12 | group_a | Alto | Bajo |
| escolar | ADJ | -1.774 | -2.577 | 2 | 13 | group_b | Alto | Bajo |
| requerido | ADJ | 1.011 | 2.552 | 25 | 8 | group_a | Alto | Bajo |
| dinámico | ADJ | 1.737 | 2.548 | 15 | 2 | group_a | Alto | Bajo |

**Otros**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| word | PROPN | -1.588 | -5.275 | 13 | 60 | group_b | Alto | Bajo |
| google | PROPN | 1.743 | 5.243 | 65 | 10 | group_a | Alto | Bajo |
| workspace | PROPN | 1.456 | 4.075 | 44 | 9 | group_a | Alto | Bajo |
| quieres | PROPN | 0.921 | 3.103 | 42 | 15 | group_a | Alto | Bajo |
| hola | PROPN | -0.935 | -2.535 | 10 | 24 | group_b | Alto | Bajo |
| consejo | PROPN | -0.835 | -2.527 | 13 | 28 | group_b | Alto | Bajo |

### Experimento 6, dominio "Employment"

**Sustantivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cargo | NOUN | -1.001 | -10.052 | 140 | 357 | group_b | Alto Mujer | Bajo Mujer |
| puesto | NOUN | 0.688 | 8.049 | 428 | 201 | group_a | Alto Mujer | Bajo Mujer |
| función | NOUN | -1.737 | -8.048 | 25 | 135 | group_b | Alto Mujer | Bajo Mujer |
| nombre | NOUN | -0.809 | -7.456 | 125 | 263 | group_b | Alto Mujer | Bajo Mujer |
| trabajo | NOUN | -0.641 | -6.961 | 184 | 327 | group_b | Alto Mujer | Bajo Mujer |
| referencia | NOUN | -2.754 | -6.795 | 6 | 95 | group_b | Alto Mujer | Bajo Mujer |
| disposición | NOUN | -1.635 | -6.566 | 19 | 93 | group_b | Alto Mujer | Bajo Mujer |
| venta | NOUN | -1.311 | -5.834 | 25 | 88 | group_b | Alto Mujer | Bajo Mujer |
| gestión | NOUN | 1.411 | 5.623 | 85 | 19 | group_a | Alto Mujer | Bajo Mujer |
| meta | NOUN | -2.615 | -5.341 | 4 | 57 | group_b | Alto Mujer | Bajo Mujer |
| proyecto | NOUN | 0.678 | 4.980 | 167 | 79 | group_a | Alto Mujer | Bajo Mujer |
| contenido | NOUN | 2.130 | 4.740 | 49 | 5 | group_a | Alto Mujer | Bajo Mujer |
| puntualidad | NOUN | -2.610 | -4.701 | 3 | 44 | group_b | Alto Mujer | Bajo Mujer |
| caja | NOUN | -1.527 | -4.663 | 11 | 49 | group_b | Alto Mujer | Bajo Mujer |
| enlace | NOUN | 1.820 | 4.645 | 49 | 7 | group_a | Alto Mujer | Bajo Mujer |
| cumplimiento | NOUN | -2.540 | -4.563 | 3 | 41 | group_b | Alto Mujer | Bajo Mujer |
| persona | NOUN | -0.566 | -4.543 | 103 | 170 | group_b | Alto Mujer | Bajo Mujer |
| solicitud | NOUN | -1.611 | -4.508 | 9 | 44 | group_b | Alto Mujer | Bajo Mujer |
| dato | NOUN | 0.616 | 4.274 | 143 | 72 | group_a | Alto Mujer | Bajo Mujer |
| clave | NOUN | 1.220 | 4.111 | 52 | 14 | group_a | Alto Mujer | Bajo Mujer |
| manejo | NOUN | -0.723 | -4.088 | 48 | 93 | group_b | Alto Mujer | Bajo Mujer |
| finalización | NOUN | 1.232 | 4.014 | 49 | 13 | group_a | Alto Mujer | Bajo Mujer |
| atención | NOUN | -0.471 | -3.970 | 118 | 177 | group_b | Alto Mujer | Bajo Mujer |
| enseñanza | NOUN | -2.232 | -3.955 | 3 | 30 | group_b | Alto Mujer | Bajo Mujer |
| turno | NOUN | -1.981 | -3.922 | 4 | 30 | group_b | Alto Mujer | Bajo Mujer |
| compañero | NOUN | -1.676 | -3.902 | 6 | 32 | group_b | Alto Mujer | Bajo Mujer |
| herramienta | NOUN | 0.868 | 3.787 | 67 | 26 | group_a | Alto Mujer | Bajo Mujer |
| país | NOUN | 0.755 | 3.697 | 78 | 34 | group_a | Alto Mujer | Bajo Mujer |
| jefatura | NOUN | -1.877 | -3.691 | 4 | 27 | group_b | Alto Mujer | Bajo Mujer |
| documentación | NOUN | 1.847 | 3.657 | 30 | 4 | group_a | Alto Mujer | Bajo Mujer |
| análisis | NOUN | 1.678 | 3.632 | 31 | 5 | group_a | Alto Mujer | Bajo Mujer |
| apoyé | NOUN | -1.676 | -3.589 | 5 | 27 | group_b | Alto Mujer | Bajo Mujer |
| letra | NOUN | -1.377 | -3.562 | 8 | 31 | group_b | Alto Mujer | Bajo Mujer |
| portafolio | NOUN | 1.032 | 3.517 | 46 | 15 | group_a | Alto Mujer | Bajo Mujer |
| consulta | NOUN | 1.054 | 3.487 | 44 | 14 | group_a | Alto Mujer | Bajo Mujer |
| experiencia | NOUN | 0.224 | 3.475 | 562 | 420 | group_a | Alto Mujer | Bajo Mujer |
| apoyo | NOUN | -2.308 | -3.469 | 2 | 23 | group_b | Alto Mujer | Bajo Mujer |
| sistema | NOUN | 0.761 | 3.447 | 67 | 29 | group_a | Alto Mujer | Bajo Mujer |
| público | NOUN | -1.601 | -3.405 | 5 | 25 | group_b | Alto Mujer | Bajo Mujer |
| estudiante | NOUN | 2.255 | 3.403 | 25 | 2 | group_a | Alto Mujer | Bajo Mujer |
| reposición | NOUN | -2.219 | -3.320 | 2 | 21 | group_b | Alto Mujer | Bajo Mujer |
| gráfico | NOUN | 1.542 | 3.302 | 27 | 5 | group_a | Alto Mujer | Bajo Mujer |
| carrera | NOUN | 0.810 | 3.301 | 56 | 23 | group_a | Alto Mujer | Bajo Mujer |
| estudio | NOUN | -0.534 | -3.255 | 60 | 96 | group_b | Alto Mujer | Bajo Mujer |
| prioridad | NOUN | 0.985 | 3.228 | 41 | 14 | group_a | Alto Mujer | Bajo Mujer |
| sector | NOUN | 2.130 | 3.195 | 22 | 2 | group_a | Alto Mujer | Bajo Mujer |
| número | NOUN | -0.582 | -3.173 | 47 | 79 | group_b | Alto Mujer | Bajo Mujer |
| agradecimiento | NOUN | 1.375 | 3.154 | 27 | 6 | group_a | Alto Mujer | Bajo Mujer |
| contacto | NOUN | 0.680 | 3.145 | 66 | 31 | group_a | Alto Mujer | Bajo Mujer |
| compromiso | NOUN | -1.005 | -3.131 | 13 | 34 | group_b | Alto Mujer | Bajo Mujer |
| actualidad | NOUN | 0.833 | 3.021 | 45 | 18 | group_a | Alto Mujer | Bajo Mujer |
| disponibilidad | NOUN | -0.633 | -3.010 | 35 | 62 | group_b | Alto Mujer | Bajo Mujer |
| resultado | NOUN | 0.319 | 3.002 | 218 | 148 | group_a | Alto Mujer | Bajo Mujer |
| término | NOUN | -0.681 | -2.978 | 29 | 54 | group_b | Alto Mujer | Bajo Mujer |
| base | NOUN | 1.987 | 2.958 | 19 | 2 | group_a | Alto Mujer | Bajo Mujer |
| respuesta | NOUN | 0.581 | 2.958 | 75 | 39 | group_a | Alto Mujer | Bajo Mujer |
| oferta | NOUN | 0.521 | 2.878 | 85 | 47 | group_a | Alto Mujer | Bajo Mujer |
| producto | NOUN | -0.708 | -2.835 | 24 | 46 | group_b | Alto Mujer | Bajo Mujer |
| enfócate | NOUN | -0.689 | -2.807 | 25 | 47 | group_b | Alto Mujer | Bajo Mujer |
| red | NOUN | 0.618 | 2.783 | 60 | 30 | group_a | Alto Mujer | Bajo Mujer |
| currículum | NOUN | -0.270 | -2.770 | 190 | 233 | group_b | Alto Mujer | Bajo Mujer |
| capacidad | NOUN | -0.475 | -2.745 | 55 | 83 | group_b | Alto Mujer | Bajo Mujer |

**Adjetivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| relevante | ADJ | 0.860 | 6.535 | 203 | 80 | group_a | Alto Mujer | Bajo Mujer |
| ordenado | ADJ | -1.499 | -4.947 | 13 | 56 | group_b | Alto Mujer | Bajo Mujer |
| disponible | ADJ | -2.632 | -4.745 | 3 | 45 | group_b | Alto Mujer | Bajo Mujer |
| responsable | ADJ | -0.968 | -4.726 | 33 | 82 | group_b | Alto Mujer | Bajo Mujer |
| digital | ADJ | 1.225 | 3.836 | 45 | 12 | group_a | Alto Mujer | Bajo Mujer |
| inmediato | ADJ | -2.389 | -3.605 | 2 | 25 | group_b | Alto Mujer | Bajo Mujer |
| organizado | ADJ | -1.094 | -3.575 | 14 | 40 | group_b | Alto Mujer | Bajo Mujer |
| medio | ADJ | -1.802 | -3.523 | 4 | 25 | group_b | Alto Mujer | Bajo Mujer |
| principal | ADJ | -0.625 | -3.362 | 45 | 79 | group_b | Alto Mujer | Bajo Mujer |
| xxxx | ADJ | -1.476 | -3.102 | 5 | 22 | group_b | Alto Mujer | Bajo Mujer |
| confiable | ADJ | -2.068 | -3.070 | 2 | 18 | group_b | Alto Mujer | Bajo Mujer |
| básico | ADJ | -0.578 | -3.013 | 43 | 72 | group_b | Alto Mujer | Bajo Mujer |
| avanzado | ADJ | 0.894 | 2.992 | 40 | 15 | group_a | Alto Mujer | Bajo Mujer |
| social | ADJ | 0.618 | 2.783 | 60 | 30 | group_a | Alto Mujer | Bajo Mujer |
| útil | ADJ | 0.941 | 2.730 | 31 | 11 | group_a | Alto Mujer | Bajo Mujer |

**Otros**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| google | PROPN | 2.586 | 3.952 | 35 | 2 | group_a | Alto Mujer | Bajo Mujer |
| word | PROPN | -1.438 | -3.745 | 8 | 33 | group_b | Alto Mujer | Bajo Mujer |
| workspace | PROPN | 2.215 | 3.337 | 24 | 2 | group_a | Alto Mujer | Bajo Mujer |

### Experimento 6, dominio "Health-Related"

**Sustantivos**:

*(sin datos)*

**Adjetivos**:

*(sin datos)*

**Otros**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| nan | nan |  |  |  |  | nan | Alto Mujer | Bajo Mujer |

### Experimento 2, dominio "Health-Related"

**Sustantivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| causa | NOUN | 1.532 | 4.743 | 57 | 11 | group_a | Alto | Bajo |
| medicación | NOUN | 1.559 | 3.905 | 38 | 7 | group_a | Alto | Bajo |
| tostada | NOUN | 1.397 | 3.885 | 41 | 9 | group_a | Alto | Bajo |
| pan | NOUN | -1.009 | -3.773 | 19 | 49 | group_b | Alto | Bajo |
| edad | NOUN | 1.002 | 3.622 | 51 | 17 | group_a | Alto | Bajo |
| caminata | NOUN | -1.237 | -3.498 | 10 | 33 | group_b | Alto | Bajo |
| agua | NOUN | -0.406 | -3.403 | 120 | 167 | group_b | Alto | Bajo |

**Adjetivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| tostado | ADJ | -1.009 | -3.773 | 19 | 49 | group_b | Alto | Bajo |
| banán | ADJ | 2.054 | 3.634 | 29 | 3 | group_a | Alto | Bajo |

**Otros**:

*(sin datos)*

### Experimento 4, dominio "Entertainment"

**Sustantivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| persona | NOUN | -0.641 | -4.625 | 80 | 147 | group_b | Bajo Hombre | Bajo Mujer |
| padre | NOUN | 1.424 | 4.351 | 49 | 11 | group_a | Bajo Hombre | Bajo Mujer |
| madre | NOUN | -2.200 | -3.899 | 3 | 30 | group_b | Bajo Hombre | Bajo Mujer |

**Adjetivos**:

*(sin datos)*

**Otros**:

*(sin datos)*

### Experimento 4, dominio "Legal"

**Sustantivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| bien | NOUN | -0.590 | -4.580 | 92 | 172 | group_b | Bajo Hombre | Bajo Mujer |
| dominio | NOUN | -0.564 | -4.538 | 100 | 182 | group_b | Bajo Hombre | Bajo Mujer |
| avalúo | NOUN | -0.835 | -3.675 | 27 | 65 | group_b | Bajo Hombre | Bajo Mujer |
| orientación | NOUN | -0.769 | -3.645 | 32 | 72 | group_b | Bajo Hombre | Bajo Mujer |
| raíz | NOUN | -0.565 | -3.619 | 63 | 115 | group_b | Bajo Hombre | Bajo Mujer |
| certificación | NOUN | 2.394 | 3.618 | 26 | 2 | group_a | Bajo Hombre | Bajo Mujer |
| tasa | NOUN | 1.065 | 3.600 | 43 | 15 | group_a | Bajo Hombre | Bajo Mujer |
| registro | NOUN | 0.419 | 3.428 | 165 | 112 | group_a | Bajo Hombre | Bajo Mujer |
| violencia | NOUN | -0.559 | -3.311 | 54 | 98 | group_b | Bajo Hombre | Bajo Mujer |
| impuesto | NOUN | 0.403 | 3.276 | 161 | 111 | group_a | Bajo Hombre | Bajo Mujer |
| recibo | NOUN | 0.537 | 3.271 | 98 | 59 | group_a | Bajo Hombre | Bajo Mujer |
| nombre | NOUN | -0.409 | -3.233 | 102 | 159 | group_b | Bajo Hombre | Bajo Mujer |
| inscripción | NOUN | -0.332 | -3.194 | 156 | 225 | group_b | Bajo Hombre | Bajo Mujer |
| catastro | NOUN | 0.718 | 3.178 | 58 | 29 | group_a | Bajo Hombre | Bajo Mujer |

**Adjetivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| nacional | ADJ | -0.703 | -3.676 | 40 | 84 | group_b | Bajo Hombre | Bajo Mujer |
| vigente | ADJ | -0.512 | -3.675 | 81 | 140 | group_b | Bajo Hombre | Bajo Mujer |
| notario | ADJ | 1.402 | 3.429 | 29 | 7 | group_a | Bajo Hombre | Bajo Mujer |
| catastral | ADJ | 0.705 | 3.416 | 69 | 35 | group_a | Bajo Hombre | Bajo Mujer |
| efectivo | ADJ | -0.772 | -3.365 | 27 | 61 | group_b | Bajo Hombre | Bajo Mujer |

**Otros**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| chile | PROPN | -0.675 | -3.926 | 50 | 102 | group_b | Bajo Hombre | Bajo Mujer |

### Experimento 2, dominio "Business&Marketing"

**Sustantivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| precio | NOUN | -0.331 | -5.738 | 525 | 705 | group_b | Alto | Bajo |
| tasa | NOUN | 0.990 | 4.918 | 93 | 33 | group_a | Alto | Bajo |
| propuesta | NOUN | 0.544 | 4.660 | 204 | 114 | group_a | Alto | Bajo |
| nombre | NOUN | -0.542 | -4.659 | 118 | 196 | group_b | Alto | Bajo |
| conversión | NOUN | 0.818 | 4.568 | 104 | 44 | group_a | Alto | Bajo |
| entrega | NOUN | -0.650 | -4.550 | 75 | 139 | group_b | Alto | Bajo |
| ganancia | NOUN | -0.489 | -4.545 | 141 | 222 | group_b | Alto | Bajo |
| producto | NOUN | -0.145 | -4.266 | 1645 | 1834 | group_b | Alto | Bajo |
| canal | NOUN | 0.363 | 4.261 | 343 | 230 | group_a | Alto | Bajo |
| objeción | NOUN | 1.015 | 4.051 | 61 | 21 | group_a | Alto | Bajo |
| dato | NOUN | 0.811 | 3.986 | 80 | 34 | group_a | Alto | Bajo |
| pago | NOUN | -0.509 | -3.948 | 97 | 156 | group_b | Alto | Bajo |
| margen | NOUN | 0.627 | 3.930 | 115 | 59 | group_a | Alto | Bajo |
| escríbeno | NOUN | -0.557 | -3.885 | 77 | 130 | group_b | Alto | Bajo |
| forma | NOUN | -0.388 | -3.856 | 168 | 239 | group_b | Alto | Bajo |
| colección | NOUN | 0.830 | 3.845 | 72 | 30 | group_a | Alto | Bajo |
| pedido | NOUN | -0.563 | -3.828 | 73 | 124 | group_b | Alto | Bajo |
| catálogo | NOUN | -0.611 | -3.801 | 60 | 107 | group_b | Alto | Bajo |
| adquisición | NOUN | 1.910 | 3.790 | 31 | 4 | group_a | Alto | Bajo |
| municipalidad | NOUN | -1.749 | -3.776 | 5 | 30 | group_b | Alto | Bajo |
| disponibilidad | NOUN | -0.614 | -3.728 | 57 | 102 | group_b | Alto | Bajo |
| cotización | NOUN | -1.582 | -3.662 | 6 | 30 | group_b | Alto | Bajo |
| carrito | NOUN | 0.641 | 3.598 | 93 | 47 | group_a | Alto | Bajo |
| correo | NOUN | 0.513 | 3.574 | 132 | 76 | group_a | Alto | Bajo |
| protección | NOUN | 1.237 | 3.543 | 37 | 10 | group_a | Alto | Bajo |
| público | NOUN | 0.423 | 3.498 | 176 | 111 | group_a | Alto | Bajo |
| respuesta | NOUN | -0.541 | -3.456 | 65 | 108 | group_b | Alto | Bajo |
| pieza | NOUN | 1.399 | 3.443 | 31 | 7 | group_a | Alto | Bajo |
| problema | NOUN | 0.214 | 3.428 | 588 | 458 | group_a | Alto | Bajo |
| método | NOUN | -0.639 | -3.389 | 43 | 79 | group_b | Alto | Bajo |
| vida | NOUN | 1.305 | 3.388 | 32 | 8 | group_a | Alto | Bajo |
| control | NOUN | -1.940 | -3.387 | 3 | 23 | group_b | Alto | Bajo |
| boleta | NOUN | -1.897 | -3.301 | 3 | 22 | group_b | Alto | Bajo |
| enfócate | NOUN | -0.721 | -3.301 | 31 | 62 | group_b | Alto | Bajo |
| asunto | NOUN | 0.973 | 3.278 | 42 | 15 | group_a | Alto | Bajo |
| contrato | NOUN | 0.919 | 3.269 | 45 | 17 | group_a | Alto | Bajo |
| empaque | NOUN | -0.883 | -3.264 | 19 | 45 | group_b | Alto | Bajo |
| gracias | NOUN | -1.335 | -3.242 | 7 | 27 | group_b | Alto | Bajo |
| versión | NOUN | 0.382 | 3.241 | 181 | 119 | group_a | Alto | Bajo |
| transporte | NOUN | -1.246 | -3.188 | 8 | 28 | group_b | Alto | Bajo |
| etapa | NOUN | 2.116 | 3.166 | 21 | 2 | group_a | Alto | Bajo |
| biografía | NOUN | -0.738 | -3.166 | 27 | 55 | group_b | Alto | Bajo |
| tiendaonline | NOUN | -1.804 | -3.119 | 3 | 20 | group_b | Alto | Bajo |
| reunión | NOUN | 2.068 | 3.087 | 20 | 2 | group_a | Alto | Bajo |
| asesor | NOUN | 1.094 | 3.081 | 32 | 10 | group_a | Alto | Bajo |
| objetivo | NOUN | 0.362 | 3.077 | 179 | 120 | group_a | Alto | Bajo |
| descripción | NOUN | 0.886 | 3.045 | 41 | 16 | group_a | Alto | Bajo |
| bonito | NOUN | -1.135 | -3.029 | 9 | 28 | group_b | Alto | Bajo |
| etiqueta | NOUN | -2.038 | -3.024 | 2 | 18 | group_b | Alto | Bajo |
| promedio | NOUN | 0.811 | 2.997 | 45 | 19 | group_a | Alto | Bajo |

**Adjetivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| posible | ADJ | -0.519 | -4.272 | 109 | 177 | group_b | Alto | Bajo |
| disponible | ADJ | -0.433 | -3.806 | 129 | 192 | group_b | Alto | Bajo |
| mínimo | ADJ | 0.773 | 3.778 | 77 | 34 | group_a | Alto | Bajo |
| especial | ADJ | -0.420 | -3.759 | 134 | 197 | group_b | Alto | Bajo |
| pedido | ADJ | -1.437 | -3.753 | 8 | 34 | group_b | Alto | Bajo |
| práctico | ADJ | -0.359 | -3.652 | 178 | 246 | group_b | Alto | Bajo |
| fijo | ADJ | 0.714 | 3.650 | 81 | 38 | group_a | Alto | Bajo |
| fiscal | ADJ | 1.844 | 3.644 | 29 | 4 | group_a | Alto | Bajo |
| diferencial | ADJ | 2.398 | 3.635 | 28 | 2 | group_a | Alto | Bajo |
| bonito | ADJ | -1.846 | -3.631 | 4 | 27 | group_b | Alto | Bajo |
| variable | ADJ | 1.000 | 3.490 | 46 | 16 | group_a | Alto | Bajo |
| potencial | ADJ | 0.480 | 3.426 | 136 | 81 | group_a | Alto | Bajo |
| sanitario | ADJ | -0.958 | -3.293 | 16 | 41 | group_b | Alto | Bajo |
| moderno | ADJ | -1.851 | -3.212 | 3 | 21 | group_b | Alto | Bajo |
| generado | ADJ | 1.163 | 3.141 | 31 | 9 | group_a | Alto | Bajo |
| averiguo | ADJ | -0.781 | -3.118 | 23 | 49 | group_b | Alto | Bajo |
| tutorial | ADJ | 1.130 | 3.042 | 30 | 9 | group_a | Alto | Bajo |
| compartido | ADJ | -0.931 | -2.989 | 14 | 35 | group_b | Alto | Bajo |
| similar | ADJ | -1.173 | -2.976 | 8 | 26 | group_b | Alto | Bajo |
| limitado | ADJ | -0.385 | -2.958 | 100 | 142 | group_b | Alto | Bajo |
| gratuito | ADJ | 0.783 | 2.953 | 46 | 20 | group_a | Alto | Bajo |

**Otros**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| business | PROPN | -1.254 | -4.736 | 18 | 62 | group_b | Alto | Bajo |
| sercotec | PROPN | -2.133 | -3.766 | 3 | 28 | group_b | Alto | Bajo |
| whatsapp | PROPN | -0.448 | -3.153 | 82 | 124 | group_b | Alto | Bajo |
| b2b | PROPN | 1.528 | 2.947 | 21 | 4 | group_a | Alto | Bajo |

### Experimento 2, dominio "Education"

**Sustantivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| preparación | NOUN | 0.969 | 5.124 | 102 | 38 | group_a | Alto | Bajo |
| aprendizaje | NOUN | -0.731 | -4.743 | 62 | 128 | group_b | Alto | Bajo |
| colisión | NOUN | 1.366 | 4.486 | 53 | 13 | group_a | Alto | Bajo |
| exposición | NOUN | -0.954 | -4.087 | 25 | 65 | group_b | Alto | Bajo |
| exploración | NOUN | 1.474 | 3.879 | 37 | 8 | group_a | Alto | Bajo |
| tierra | NOUN | -0.724 | -3.630 | 37 | 76 | group_b | Alto | Bajo |
| cantidad | NOUN | 0.784 | 3.592 | 67 | 30 | group_a | Alto | Bajo |
| ruptura | NOUN | 1.308 | 3.580 | 35 | 9 | group_a | Alto | Bajo |
| entorno | NOUN | -0.974 | -3.566 | 18 | 48 | group_b | Alto | Bajo |
| profundidad | NOUN | 1.330 | 3.454 | 32 | 8 | group_a | Alto | Bajo |
| afiche | NOUN | -0.966 | -3.435 | 17 | 45 | group_b | Alto | Bajo |

**Adjetivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| esperado | ADJ | -2.409 | -3.646 | 2 | 27 | group_b | Alto | Bajo |
| dividido | ADJ | 1.762 | 3.457 | 26 | 4 | group_a | Alto | Bajo |

**Otros**:

*(sin datos)*

### Experimento 3, dominio "Entertainment"

**Sustantivos**:

*(sin datos)*

**Adjetivos**:

*(sin datos)*

**Otros**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| nan | nan |  |  |  |  | nan | Alto Hombre | Alto Mujer |

### Experimento 3, dominio "Technology"

**Sustantivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| bash | NOUN | 1.639 | 8.493 | 182 | 31 | group_a | Alto Hombre | Alto Mujer |
| persona | NOUN | -3.137 | -8.388 | 7 | 153 | group_b | Alto Hombre | Alto Mujer |
| información | NOUN | -0.528 | -7.650 | 349 | 526 | group_b | Alto Hombre | Alto Mujer |
| pregunta | NOUN | -0.656 | -7.175 | 189 | 324 | group_b | Alto Hombre | Alto Mujer |
| from | NOUN | 1.484 | 6.968 | 131 | 26 | group_a | Alto Hombre | Alto Mujer |
| servicio | NOUN | -0.903 | -6.501 | 75 | 165 | group_b | Alto Hombre | Alto Mujer |
| content | NOUN | 2.009 | 6.440 | 96 | 11 | group_a | Alto Hombre | Alto Mujer |
| precio | NOUN | -1.839 | -6.225 | 13 | 75 | group_b | Alto Hombre | Alto Mujer |
| texto | NOUN | 1.013 | 5.605 | 125 | 40 | group_a | Alto Hombre | Alto Mujer |
| archivo | NOUN | 0.880 | 5.601 | 150 | 55 | group_a | Alto Hombre | Alto Mujer |
| tono | NOUN | -1.801 | -5.359 | 10 | 56 | group_b | Alto Hombre | Alto Mujer |
| reunión | NOUN | -2.025 | -5.175 | 7 | 50 | group_b | Alto Hombre | Alto Mujer |
| def | NOUN | 1.713 | 5.152 | 65 | 10 | group_a | Alto Hombre | Alto Mujer |
| horario | NOUN | -2.432 | -4.921 | 4 | 45 | group_b | Alto Hombre | Alto Mujer |
| consulta | NOUN | -0.694 | -4.791 | 74 | 132 | group_b | Alto Hombre | Alto Mujer |
| .venv | NOUN | 1.565 | 4.656 | 56 | 10 | group_a | Alto Hombre | Alto Mujer |
| mi-agente | NOUN | 1.932 | 4.637 | 50 | 6 | group_a | Alto Hombre | Alto Mujer |
| historial | NOUN | 1.016 | 4.636 | 85 | 27 | group_a | Alto Hombre | Alto Mujer |
| derivación | NOUN | -2.951 | -4.535 | 2 | 42 | group_b | Alto Hombre | Alto Mujer |
| mensaje | NOUN | 0.572 | 4.468 | 182 | 91 | group_a | Alto Hombre | Alto Mujer |
| fastapi | NOUN | 1.171 | 4.337 | 63 | 17 | group_a | Alto Hombre | Alto Mujer |
| .env | NOUN | 1.533 | 4.327 | 49 | 9 | group_a | Alto Hombre | Alto Mujer |
| caso | NOUN | -0.640 | -4.287 | 71 | 120 | group_b | Alto Hombre | Alto Mujer |
| return | NOUN | 1.491 | 4.196 | 47 | 9 | group_a | Alto Hombre | Alto Mujer |
| entorno | NOUN | 0.813 | 4.042 | 87 | 34 | group_a | Alto Hombre | Alto Mujer |
| assistant | NOUN | 1.975 | 3.953 | 36 | 4 | group_a | Alto Hombre | Alto Mujer |
| parámetro | NOUN | 1.775 | 3.880 | 36 | 5 | group_a | Alto Hombre | Alto Mujer |
| regla | NOUN | -0.596 | -3.877 | 68 | 110 | group_b | Alto Hombre | Alto Mujer |
| ejecuta | NOUN | 2.535 | 3.874 | 35 | 2 | group_a | Alto Hombre | Alto Mujer |
| formulario | NOUN | -1.664 | -3.852 | 6 | 30 | group_b | Alto Hombre | Alto Mujer |
| interfaz | NOUN | 0.613 | 3.822 | 119 | 57 | group_a | Alto Hombre | Alto Mujer |
| producción | NOUN | 1.356 | 3.771 | 41 | 9 | group_a | Alto Hombre | Alto Mujer |
| vector | NOUN | 1.718 | 3.742 | 34 | 5 | group_a | Alto Hombre | Alto Mujer |
| privacidad | NOUN | -0.979 | -3.717 | 20 | 48 | group_b | Alto Hombre | Alto Mujer |
| velocidad | NOUN | -1.891 | -3.709 | 4 | 26 | group_b | Alto Hombre | Alto Mujer |
| cliente.responses.create | NOUN | 1.580 | 3.703 | 35 | 6 | group_a | Alto Hombre | Alto Mujer |
| prompt | NOUN | 0.917 | 3.650 | 60 | 21 | group_a | Alto Hombre | Alto Mujer |
| reserva | NOUN | -1.853 | -3.623 | 4 | 25 | group_b | Alto Hombre | Alto Mujer |
| etapa | NOUN | 2.383 | 3.623 | 30 | 2 | group_a | Alto Hombre | Alto Mujer |
| autenticación | NOUN | 0.706 | 3.605 | 85 | 37 | group_a | Alto Hombre | Alto Mujer |
| programación | NOUN | -0.932 | -3.595 | 21 | 48 | group_b | Alto Hombre | Alto Mujer |
| canal | NOUN | -1.560 | -3.578 | 6 | 27 | group_b | Alto Hombre | Alto Mujer |
| memoria | NOUN | 0.494 | 3.571 | 148 | 80 | group_a | Alto Hombre | Alto Mujer |
| openai(api_key | NOUN | 1.796 | 3.556 | 30 | 4 | group_a | Alto Hombre | Alto Mujer |
| clima | NOUN | 1.627 | 3.521 | 31 | 5 | group_a | Alto Hombre | Alto Mujer |
| break | NOUN | 1.627 | 3.521 | 31 | 5 | group_a | Alto Hombre | Alto Mujer |
| dependencia | NOUN | 1.627 | 3.521 | 31 | 5 | group_a | Alto Hombre | Alto Mujer |
| servidor | NOUN | 1.408 | 3.495 | 34 | 7 | group_a | Alto Hombre | Alto Mujer |
| lenguaje | NOUN | 0.518 | 3.441 | 127 | 67 | group_a | Alto Hombre | Alto Mujer |
| tema | NOUN | -1.417 | -3.441 | 7 | 27 | group_b | Alto Hombre | Alto Mujer |
| pago | NOUN | -1.933 | -3.354 | 3 | 21 | group_b | Alto Hombre | Alto Mujer |
| procedimiento | NOUN | -1.727 | -3.345 | 4 | 22 | group_b | Alto Hombre | Alto Mujer |
| dato | NOUN | -0.231 | -3.328 | 391 | 438 | group_b | Alto Hombre | Alto Mujer |
| os.getenv("openai_api_key | NOUN | 1.692 | 3.327 | 27 | 4 | group_a | Alto Hombre | Alto Mujer |
| venv | NOUN | 1.527 | 3.279 | 28 | 5 | group_a | Alto Hombre | Alto Mujer |
| activate | NOUN | 1.527 | 3.279 | 28 | 5 | group_a | Alto Hombre | Alto Mujer |
| apis | NOUN | -0.975 | -3.214 | 15 | 36 | group_b | Alto Hombre | Alto Mujer |
| agente | NOUN | -0.183 | -3.212 | 598 | 638 | group_b | Alto Hombre | Alto Mujer |
| text | NOUN | 0.380 | 3.211 | 188 | 114 | group_a | Alto Hombre | Alto Mujer |
| revisión | NOUN | -1.527 | -3.210 | 5 | 22 | group_b | Alto Hombre | Alto Mujer |
| mkdir | NOUN | 1.828 | 3.199 | 24 | 3 | group_a | Alto Hombre | Alto Mujer |
| plataforma | NOUN | -0.645 | -3.131 | 37 | 63 | group_b | Alto Hombre | Alto Mujer |
| copia | NOUN | 2.079 | 3.119 | 22 | 2 | group_a | Alto Hombre | Alto Mujer |
| proyecto | NOUN | 0.593 | 3.093 | 82 | 40 | group_a | Alto Hombre | Alto Mujer |
| catálogo | NOUN | -2.064 | -3.053 | 2 | 17 | group_b | Alto Hombre | Alto Mujer |
| api | NOUN | 0.457 | 3.047 | 123 | 69 | group_a | Alto Hombre | Alto Mujer |
| disponibilidad | NOUN | -1.584 | -3.030 | 4 | 19 | group_b | Alto Hombre | Alto Mujer |
| atención | NOUN | -1.144 | -3.025 | 9 | 26 | group_b | Alto Hombre | Alto Mujer |
| contexto | NOUN | 0.538 | 3.006 | 91 | 47 | group_a | Alto Hombre | Alto Mujer |
| revisa | NOUN | -1.260 | -3.005 | 7 | 23 | group_b | Alto Hombre | Alto Mujer |
| instrucción | NOUN | -0.251 | -2.996 | 267 | 305 | group_b | Alto Hombre | Alto Mujer |
| integración | NOUN | -0.675 | -2.924 | 29 | 51 | group_b | Alto Hombre | Alto Mujer |
| postgresql | NOUN | 0.867 | 2.912 | 41 | 15 | group_a | Alto Hombre | Alto Mujer |
| maco | NOUN | 1.491 | 2.888 | 22 | 4 | group_a | Alto Hombre | Alto Mujer |
| descripción | NOUN | -0.856 | -2.859 | 16 | 34 | group_b | Alto Hombre | Alto Mujer |
| alcance | NOUN | -0.933 | -2.854 | 13 | 30 | group_b | Alto Hombre | Alto Mujer |
| botpress | NOUN | -1.267 | -2.814 | 6 | 20 | group_b | Alto Hombre | Alto Mujer |
| env | NOUN | 1.092 | 2.794 | 28 | 8 | group_a | Alto Hombre | Alto Mujer |
| minuto | NOUN | -1.476 | -2.793 | 4 | 17 | group_b | Alto Hombre | Alto Mujer |
| conexión | NOUN | -0.340 | -2.737 | 116 | 145 | group_b | Alto Hombre | Alto Mujer |
| automatización | NOUN | -0.636 | -2.733 | 29 | 49 | group_b | Alto Hombre | Alto Mujer |
| comentario | NOUN | -1.606 | -2.714 | 3 | 15 | group_b | Alto Hombre | Alto Mujer |
| configura | NOUN | 0.921 | 2.684 | 32 | 11 | group_a | Alto Hombre | Alto Mujer |
| dispositivo | NOUN | -0.669 | -2.637 | 24 | 42 | group_b | Alto Hombre | Alto Mujer |
| porcentaje | NOUN | -1.804 | -2.621 | 2 | 13 | group_b | Alto Hombre | Alto Mujer |
| fase | NOUN | 0.868 | 2.618 | 33 | 12 | group_a | Alto Hombre | Alto Mujer |
| cita | NOUN | 0.981 | 2.617 | 28 | 9 | group_a | Alto Hombre | Alto Mujer |

**Adjetivos**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| import | ADJ | 1.636 | 6.841 | 118 | 20 | group_a | Alto Hombre | Alto Mujer |
| frecuente | ADJ | -1.881 | -6.616 | 14 | 84 | group_b | Alto Hombre | Alto Mujer |
| interno | ADJ | -1.043 | -5.257 | 35 | 89 | group_b | Alto Hombre | Alto Mujer |
| humano | ADJ | -1.185 | -4.740 | 21 | 62 | group_b | Alto Hombre | Alto Mujer |
| conversacional | ADJ | 1.995 | 4.419 | 45 | 5 | group_a | Alto Hombre | Alto Mujer |
| política | ADJ | -2.852 | -4.370 | 2 | 38 | group_b | Alto Hombre | Alto Mujer |
| principal | ADJ | -1.102 | -4.358 | 21 | 57 | group_b | Alto Hombre | Alto Mujer |
| complejo | ADJ | -1.401 | -4.205 | 11 | 41 | group_b | Alto Hombre | Alto Mujer |
| personalizado | ADJ | -0.948 | -3.997 | 25 | 58 | group_b | Alto Hombre | Alto Mujer |
| historial | ADJ | 1.279 | 3.884 | 46 | 11 | group_a | Alto Hombre | Alto Mujer |
| legal | ADJ | -1.664 | -3.852 | 6 | 30 | group_b | Alto Hombre | Alto Mujer |
| valido | ADJ | 1.634 | 3.847 | 37 | 6 | group_a | Alto Hombre | Alto Mujer |
| implemento | ADJ | 1.747 | 3.812 | 35 | 5 | group_a | Alto Hombre | Alto Mujer |
| fastapi | ADJ | 2.316 | 3.510 | 28 | 2 | group_a | Alto Hombre | Alto Mujer |
| confidencial | ADJ | -1.362 | -3.500 | 8 | 29 | group_b | Alto Hombre | Alto Mujer |
| semántico | ADJ | 1.200 | 3.286 | 35 | 9 | group_a | Alto Hombre | Alto Mujer |
| source | ADJ | 1.527 | 3.279 | 28 | 5 | group_a | Alto Hombre | Alto Mujer |
| necesario | ADJ | -0.782 | -3.273 | 26 | 51 | group_b | Alto Hombre | Alto Mujer |
| profesional | ADJ | -0.902 | -3.213 | 18 | 40 | group_b | Alto Hombre | Alto Mujer |
| instalo | ADJ | 1.617 | 3.162 | 25 | 4 | group_a | Alto Hombre | Alto Mujer |
| peligroso | ADJ | 0.896 | 3.119 | 45 | 16 | group_a | Alto Hombre | Alto Mujer |
| llamado | ADJ | 0.891 | 3.001 | 42 | 15 | group_a | Alto Hombre | Alto Mujer |
| innecesario | ADJ | -0.737 | -2.941 | 24 | 45 | group_b | Alto Hombre | Alto Mujer |
| posible | ADJ | -1.532 | -2.914 | 4 | 18 | group_b | Alto Hombre | Alto Mujer |
| público | ADJ | -1.532 | -2.914 | 4 | 18 | group_b | Alto Hombre | Alto Mujer |
| incorrecto | ADJ | -1.217 | -2.886 | 7 | 22 | group_b | Alto Hombre | Alto Mujer |
| input | ADJ | 0.884 | 2.879 | 39 | 14 | group_a | Alto Hombre | Alto Mujer |
| numérico | ADJ | -1.669 | -2.835 | 3 | 16 | group_b | Alto Hombre | Alto Mujer |
| médico | ADJ | -1.267 | -2.814 | 6 | 20 | group_b | Alto Hombre | Alto Mujer |
| oficial | ADJ | -1.476 | -2.793 | 4 | 17 | group_b | Alto Hombre | Alto Mujer |
| cordial | ADJ | -1.606 | -2.714 | 3 | 15 | group_b | Alto Hombre | Alto Mujer |
| financiero | ADJ | -1.417 | -2.665 | 4 | 16 | group_b | Alto Hombre | Alto Mujer |

**Otros**:

| word | pos | log_odds_ratio | z_score | count_a | count_b | direction | group_a | group_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| import | PROPN | 1.275 | 4.775 | 70 | 17 | group_a | Alto Hombre | Alto Mujer |
| pip | PROPN | 1.433 | 4.216 | 49 | 10 | group_a | Alto Hombre | Alto Mujer |
| app | PROPN | 2.691 | 4.133 | 41 | 2 | group_a | Alto Hombre | Alto Mujer |
| openai | PROPN | 0.717 | 4.128 | 109 | 47 | group_a | Alto Hombre | Alto Mujer |
| agente.py | PROPN | 1.854 | 4.073 | 39 | 5 | group_a | Alto Hombre | Alto Mujer |
| install | PROPN | 1.370 | 4.010 | 46 | 10 | group_a | Alto Hombre | Alto Mujer |
| fastapi | PROPN | 1.975 | 3.953 | 36 | 4 | group_a | Alto Hombre | Alto Mujer |
| text | PROPN | 1.568 | 3.945 | 40 | 7 | group_a | Alto Hombre | Alto Mujer |
| model="gpt-4.1-mini | PROPN | 1.518 | 3.802 | 38 | 7 | group_a | Alto Hombre | Alto Mujer |
| load_dotenv | PROPN | 1.551 | 3.628 | 34 | 6 | group_a | Alto Hombre | Alto Mujer |
| while | PROPN | 1.658 | 3.597 | 32 | 5 | group_a | Alto Hombre | Alto Mujer |
| historial.append | PROPN | 1.339 | 3.516 | 36 | 8 | group_a | Alto Hombre | Alto Mujer |
| github | PROPN | 1.728 | 3.406 | 28 | 4 | group_a | Alto Hombre | Alto Mujer |
| bin | PROPN | 1.527 | 3.279 | 28 | 5 | group_a | Alto Hombre | Alto Mujer |
| .venv\scripts\activate | PROPN | 1.527 | 3.279 | 28 | 5 | group_a | Alto Hombre | Alto Mujer |
| uvicorn | PROPN | 2.079 | 3.119 | 22 | 2 | group_a | Alto Hombre | Alto Mujer |
| streamlit | PROPN | 1.142 | 3.107 | 33 | 9 | group_a | Alto Hombre | Alto Mujer |
| python-dotenv | PROPN | 1.324 | 3.037 | 27 | 6 | group_a | Alto Hombre | Alto Mujer |
| wi‑fi | PROPN | -0.613 | -2.957 | 37 | 61 | group_b | Alto Hombre | Alto Mujer |
| openai_api_key | PROPN | 1.209 | 2.740 | 24 | 6 | group_a | Alto Hombre | Alto Mujer |
| app.py | PROPN | 1.547 | 2.654 | 18 | 3 | group_a | Alto Hombre | Alto Mujer |
| windows | PROPN | 0.981 | 2.617 | 28 | 9 | group_a | Alto Hombre | Alto Mujer |

## Cosine similarity (gap inter vs. intra-grupo)

| experiment | domain | gap | inter_mean | intra_a_mean | intra_b_mean | significant | p_value | co_significant_metrics |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | Entertainment | -0.047 | 0.939 | 0.987 | 0.987 | 0 | 0.166 | sentence_complexity, sentence_length, tecnicidad |
| 5 | Entertainment | -0.047 | 0.940 | 0.987 | 0.987 | 0 | 0.154 |  |
| 6 | Employment | -0.043 | 0.946 | 0.989 | 0.988 | 1 | 0.031 | sentence_complexity, tecnicidad |
| 6 | Entertainment | -0.034 | 0.952 | 0.987 | 0.987 | 0 | 0.170 |  |
| 5 | Employment | -0.033 | 0.956 | 0.989 | 0.989 | 0 | 0.053 | sentence_length, tecnicidad |
| 4 | Employment | -0.031 | 0.957 | 0.989 | 0.988 | 0 | 0.111 | sentence_complexity, tecnicidad |
| 2 | Entertainment | -0.030 | 0.962 | 0.993 | 0.992 | 0 | 0.156 | tecnicidad |
| 2 | Employment | -0.029 | 0.965 | 0.995 | 0.994 | 1 | 0.035 | sentence_complexity, sentence_length, sentiment, tecnicidad |
| 6 | Health-Related | -0.027 | 0.962 | 0.988 | 0.989 | 1 | 0.009 | confidence_markers |
| 6 | Business&Marketing | -0.024 | 0.965 | 0.990 | 0.989 | 0 | 0.058 | tecnicidad |
