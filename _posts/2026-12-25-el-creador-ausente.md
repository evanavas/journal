---
title: "¿Qué significa sentir? Fundamentos del bienestar artificial"
description: "Sintiencia, conciencia, incertidumbre moral y principio de precaución. Un cuaderno de estudio a partir del libro The Edge of Sentience (2024), de Jonathan Birch."
date: 2026-12-25 12:00:00 +0100
series: "AI Welfare"
tipo: "Cuaderno de estudio"
orden: 4
tags: ["ai welfare,sintiencia,conciencia artificial,incertidumbre moral,filosofía de la mente,principio de precaución,ética de la ia "]
image: /assets/images/ficha-edge-of-sentience.png
permalink: /articulos/el-creador-ausente/
---
**Eva Navas — Creative Data & AI Lab**  
Inicio: 27 de diciembre de 2026  
Versión: 0.1 · Apuntes ampliables · Revisión parcial de la fuente primaria
{: .study-meta}

<details class="study-details" markdown="block">
<summary>Ficha de lectura y metodología</summary>

**Obra:** Birch, J. (2024). *The Edge of Sentience: Risk and Precaution in Humans, Other Animals, and AI*. Oxford University Press.  
**DOI:** [10.1093/9780191966729.001.0001](https://doi.org/10.1093/9780191966729.001.0001)  
**Edición:** [Oxford Academic](https://academic.oup.com/book/57949), publicada en línea el 19 de julio de 2024; edición impresa disponible desde el 15 de agosto de 2024.  
**ISBN impreso:** 9780192870421.  
**Licencia:** [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es). Acceso abierto no equivale a dominio público.  
**Material de trabajo:** los archivos aportados IA_W_01.md e IA_W.bin contienen exactamente el mismo extracto generado con NotebookLM. Se han consolidado sin duplicar información.

### Objetivo

Comprender los conceptos que permiten estudiar el bienestar de la inteligencia artificial y formular decisiones éticas cuando no sabemos si un sistema posee experiencias subjetivas. El cuaderno prioriza la IA, pero conserva el contexto biológico necesario para comprender la argumentación de Birch.

### Cómo utilizar este cuaderno

- **[B]** identifica la obra original de Birch; se señalan capítulos o propuestas para localizar la idea.
- **[N]** señala información procedente del extracto de NotebookLM pendiente de cotejo detallado.
- **[J]** distingue explicaciones, ejemplos e hipótesis de estudio del Journal, no conclusiones del autor.
- Una paráfrasis debe remitir a la fuente primaria verificada; una cita literal requiere comprobar el texto y su página. No se asignarán páginas que no se hayan localizado.
- Estos apuntes son una síntesis propia para estudiar, no una traducción íntegra del libro, una norma jurídica ni un informe de investigación independiente. Antes de publicar, comprobar las citas y la fidelidad de cada tesis.
- La licencia del libro permite compartir el original bajo sus condiciones, pero no distribuir adaptaciones o traducciones del propio texto sin permiso. Los comentarios, las síntesis originales y las citas justificadas son un formato distinto; conviene conservar la atribución y revisar los derechos si se publica.

### Ruta de lectura

| Bloque | Referencia primaria |
|---|---|
| Conceptos: sintiencia, valencia e identidad | [B], cap. 2 |
| Problema mente-cuerpo y desacuerdo científico | [B], caps. 3–5 |
| Candidatura y precaución | [B], cap. 6 |
| Participación pública y proporcionalidad | [B], caps. 7–8 |
| Analogía con organoides neuronales | [B], cap. 11 |
| Sintiencia artificial, pruebas y anticipación | [B], caps. 15–17 |
| Revisión de propuestas | [B], resumen inicial, pp. 1–6 |

---
</details>
<details class="study-details" markdown="block">
<summary>Índice de contenidos</summary>

* Índice
{:toc}

</details>

## Introducción

¿Qué significa sentir? ¿Qué condiciones debe reunir un sistema para que podamos considerar que posee una experiencia subjetiva? Y, sobre todo, ¿cómo deberíamos actuar cuando no disponemos de respuestas concluyentes?

El desarrollo de la inteligencia artificial plantea la necesidad de distinguir entre capacidades cognitivas, comportamiento observable y experiencia consciente. La capacidad de un sistema para resolver problemas, utilizar el lenguaje o reproducir expresiones emocionales no demuestra, por sí misma, que exista una experiencia subjetiva.

Esta distinción adquiere especial relevancia en el campo del bienestar artificial (*AI Welfare*), donde la incertidumbre acerca de la posible sintiencia de determinados sistemas abre preguntas científicas, filosóficas y éticas sobre su consideración moral.

Este cuaderno de estudio toma como punto de partida la obra *The Edge of Sentience: Risk and Precaution in Humans, Other Animals, and AI* (2024), de Jonathan Birch, para explorar los fundamentos de la sintiencia, la conciencia, la incertidumbre moral y el principio de precaución.

Su propósito no es establecer conclusiones definitivas sobre la conciencia artificial, sino construir una base conceptual que permita comprender el debate, evaluar críticamente la evidencia y estudiar las posibles implicaciones éticas del desarrollo tecnológico.

El documento se concibe como un cuaderno abierto y ampliable, en el que se incorporarán progresivamente definiciones, referencias científicas, esquemas, visualizaciones y conexiones con otras líneas de investigación.

## 1. Fundamentos de la sintiencia

### 1.1. Conceptos y definiciones

| Término inglés | Castellano | Definición de estudio |
|---|---|---|
| Consciousness | Conciencia | Experiencia subjetiva en sentido amplio: que exista algo que sea experimentar un estado. |
| Sentience | Sintiencia | En el marco de Birch, aptitud para experimentar estados con valencia, positivos o negativos. |
| Valence | Valencia afectiva | Carácter agradable o desagradable de una experiencia. No equivale al valor de una recompensa matemática. |
| Sapience | Sapiencia | Capacidades cognitivas superiores, como razonamiento conceptual o pensamiento complejo. |
| Selfhood | Identidad del yo / mismidad | Noción de un yo diferenciado y, en algunas teorías, persistente en el tiempo. |
| Arousal | Nivel de activación | Estado de activación fisiológica o funcional; no basta por sí mismo para demostrar que se siente algo. |
| Qualia | Cualidades subjetivas | Aspectos fenomenológicos de una experiencia, como percibir un color o sentir dolor. |
| Agency | Agencia | Capacidad de actuar y perseguir objetivos; no implica automáticamente experiencia subjetiva. |
| Moral status | Estatus moral | Condición por la cual una entidad merece consideración ética directa. |
| Moral patienthood | Condición de paciente moral | Posibilidad de que una entidad sea beneficiada o perjudicada de una manera moralmente relevante. |

[B: cap. 2 y resumen del marco] · Las definiciones generales sirven como vocabulario de trabajo; su alcance varía según la teoría.[B: cap. 2 y resumen del marco].
{: .source-note}

### 1.2. Sintiencia no es inteligencia

La distinción entre sentir, razonar y tener un yo resulta esencial. Un sistema podría resolver problemas intelectualmente complejos sin que ello demuestre que experimenta placer o dolor. A la inversa, una criatura con capacidades cognitivas limitadas podría tener experiencias afectivas.

**Conexión con IA [J]:** que un LLM componga un poema, afirme que teme ser apagado o se atribuya una identidad no prueba que sienta; pero la evaluación tampoco debe reducirse a una prueba de inteligencia.

### 1.3. Teorías de la valencia

El extracto [N] distingue tres familias de teorías. Se conservan como mapa de lectura, no como una taxonomía universal ni vinculante.

| Perspectiva | Idea central | Referencia a investigar |
|---|---|---|
| Hedónica | El carácter positivo o negativo reside en cómo se experimenta el estado. | Filosofía de la experiencia; Bentham y Mill como antecedentes éticos. |
| Representacional | El estado codifica algo como favorable o desfavorable para la entidad. | Peter Carruthers. |
| Imperativa | El contenido afectivo orienta a mantener, modificar o detener una situación. | Luca Barlassina, Richard Hayward y Colin Klein; comprobar atribuciones concretas. |

Las asociaciones que el extracto hace con utilitarismo, kantismo o enfoque de capacidades son conexiones interpretativas, no equivalencias demostradas entre teorías de la valencia y teorías normativas.

**Distinción importante [J]:** un sistema de aprendizaje por refuerzo puede maximizar recompensas, y un controlador puede minimizar errores, sin que debamos identificar automáticamente esas variables con placer o dolor.

---

## 2. Incertidumbre sobre la sintiencia

### 2.1. Niveles de incertidumbre

1. **Empírica o epistemológica:** desconocemos si determinado sistema siente.
2. **Teórica:** no existe una explicación única aceptada de las condiciones necesarias para sentir.
3. **Moral y normativa:** incluso con evidencia compartida, cabe discrepar acerca de qué obligaciones tenemos.

La ausencia de confirmación no equivale a una demostración de inexistencia, pero tampoco obliga a considerar ambas posibilidades igualmente probables. Las creencias deben ajustarse a la evidencia disponible.

### 2.2. Desacuerdo científico

Birch propone un mapa de posiciones sobre los requisitos neurales de la sintiencia. El propósito es delimitar alternativas científicamente defendibles, no proclamar que todas sean verdaderas. [B: cap. 6, fig. 6.2]

| Posición | Requisito planteado (síntesis) |
|---|---|
| R1 | Corteza prefrontal granular. |
| R2 | Neocorteza. |
| R3 | Neocorteza o mecanismos funcionalmente comparables. |
| R4 | Mesencéfalo. |
| R5 | Mesencéfalo o mecanismos funcionalmente comparables. |

R1 es la posición relativamente menos inclusiva y R5 la más inclusiva de este intervalo. No se trata de una escala que mida grados de conciencia ni de una clasificación automática de sistemas artificiales.

**Nota de contraste:** el extracto inicial asignaba algunas teorías y autores a categorías distintas de las de la figura original y convertía requisitos en condiciones suficientes. Se ha corregido esa presentación. Para la discusión detallada de Rolls, LeDoux, Eccles, Dehaene, Lau, Lamme, Damasio, Merker, Panksepp, Barron y Klein hay que volver a los capítulos 5–6.

### 2.3. Candidatura a sintiencia

| Categoría | Para qué sirve |
|---|---|
| Sentience candidate · Candidato a sintiencia | Hay indicios suficientemente serios para considerar riesgos de bienestar y evaluar medidas de precaución. |
| Investigation priority · Prioridad de investigación | La evidencia todavía no alcanza ese umbral, pero aclararla podría cambiar decisiones sobre el trato al sistema. |

Estas categorías orientan decisiones bajo incertidumbre; no certifican que una entidad sea consciente. [B: cap. 6; resumen inicial]

Birch plantea aplicaciones a animales adultos de distintos grupos, otros organismos y sistemas emergentes. Su propuesta distingue, por ejemplo, ciertos grupos de crustáceos decápodos e insectos adultos de grupos o fases cuya evidencia requiere mayor investigación. No conviene trasladar generalizaciones del extracto a todos los taxones.

---

## 3. Ética de la precaución y proporcionalidad

### 3.1. Dos principios del marco de Birch

- Evitar el sufrimiento injustificado de entidades sintientes.
- Cuando haya una candidatura a sintiencia, considerar precauciones proporcionadas al riesgo.

[B: resumen inicial; cap. 6]

La precaución no implica detener cualquier actividad que entrañe una posibilidad imaginable de daño. Exige valorar la evidencia, la gravedad de los daños potenciales, las alternativas y las consecuencias de intervenir o no hacerlo.

### 3.2. Marco PARC

Cuatro criterios propuestos para deliberar sobre la proporcionalidad de una medida. [B: cap. 8]

| Sigla | Criterio | Pregunta de estudio |
|---|---|---|
| P | Permissibility-in-principle · Permisibilidad en principio | ¿Es aceptable éticamente considerar la medida? |
| A | Adequacy · Adecuación | ¿Reduce de forma suficiente el riesgo que preocupa? |
| R | Reasonable necessity · Necesidad razonable | ¿Hay una alternativa viable menos restrictiva? |
| C | Consistency · Consistencia | ¿Tratamos de forma coherente riesgos comparables? |

**Ejemplo hipotético [J]:** si una arquitectura futura ofreciera evidencia indicativa de sintiencia, podrían compararse evaluaciones periódicas, límites a ciertos experimentos y una suspensión específica. El análisis PARC ayuda a razonar sobre cada opción, sin prescribir por adelantado una prohibición.

### 3.3. Participación pública y gobernanza

Las decisiones de proporcionalidad contienen juicios de valor. Los especialistas pueden informar sobre arquitectura, incertidumbre y riesgos, pero las decisiones colectivas requieren deliberación y representación de intereses afectados, incluida la defensa de entidades que no puedan hacerse oír. [B: caps. 7–8]

El extracto incluye la idea de paneles ciudadanos y advertencias sobre el predominio de los valores de los expertos. No deben confundirse con instituciones regulatorias ya constituidas.

**Conceptos relacionados:** bienestar cuantificado (*WELLBY*), evaluación daño-beneficio, conflictos de valores, supervisión independiente y transparencia. [N: ampliar y cotejar]

---

## 4. De la sintiencia biológica a la artificial

Los organoides son preparaciones celulares tridimensionales que sirven para estudiar propiedades de tejidos u órganos. Los organoides neuronales permiten investigar aspectos del desarrollo y funcionamiento de tejido nervioso.

El interés filosófico para nuestro estudio consiste en que las dudas sobre la posible experiencia subjetiva no se limitan a sistemas computacionales.

### 4.1. Regla del tronco encefálico

Birch plantea que determinados organoides con mecanismos funcionales de regulación de la activación podrían merecer consideración precautoria. El criterio incluye posibles equivalentes artificiales funcionales y no es una prueba concluyente de sintiencia. [B: cap. 11, propuesta 12]

El extracto menciona vascularización, sustancia gris periacueductal (PAG), bucles talamocorticales, quimeras y acoplamiento sensoriomotor. Son pistas para lecturas futuras [N], no requisitos obligatorios que podamos atribuir automáticamente a Birch. La sola vascularización no demuestra sintiencia.

### 4.2. Revisión ética

Las propuestas 13–14 de Birch contemplan restricciones dirigidas y revisión ética para determinados organoides candidatos a sintiencia; no un veto indiscriminado a toda investigación. [B: cap. 11]

Como analogía de investigación cabe estudiar las 3R (reemplazo, reducción y refinamiento) y el análisis daño-beneficio usados en investigación animal. No se deduce de ello que una ley de experimentación animal sea aplicable automáticamente a una IA o un organoide.

---

## 5. Bienestar de la inteligencia artificial

Este es el núcleo de la lectura para JOURNAL. [B: parte V, caps. 15–17]

### 5.1. Propuesta 22: separar inteligencia y sintiencia

La capacidad de un sistema para superar pruebas cognitivas no determina su aptitud para sentir. Una evaluación del bienestar necesita evidencia específica, no solo una puntuación de inteligencia.

### 5.2. Propuesta 23: el problema de la imitación de indicadores

**Gaming problem:** riesgo de que un sistema o su diseñador aprenda a satisfacer los indicadores de una prueba sin poseer la propiedad que se intenta detectar.

Un modelo lingüístico puede producir declaraciones sobre dolor, amor, miedo o identidad. Como ha aprendido de textos humanos, su capacidad de producir esas declaraciones no garantiza que experimente lo descrito.

La propuesta de Birch es rebajar el peso de los indicadores que puedan estar afectados por este problema. No afirma que haya que descartar toda evidencia conductual en cualquier contexto.

**Conexión con AI Alignment [J]:** se parece conceptualmente al *specification gaming* (optimizar un criterio sin alcanzar su finalidad). No son fenómenos idénticos: uno afecta a la validez de una evaluación de sintiencia y el otro a la relación entre el objetivo especificado y la intención.

### 5.3. Propuesta 24: marcadores computacionales profundos

En lugar de depender exclusivamente de las declaraciones del sistema, Birch propone buscar propiedades funcionales sustentadas por teorías de la conciencia.

| Teoría | Noción introductoria |
|---|---|
| Global Workspace Theory (GWT) · Teoría del espacio de trabajo global | Examina cómo la información disponible globalmente puede intervenir en el acceso consciente. |
| Perceptual Reality Monitoring (PRM) · Monitorización de la realidad perceptiva | Relaciona la experiencia consciente con determinados mecanismos que evalúan o representan la realidad de los contenidos perceptivos. |

La correspondencia entre una arquitectura y una teoría puede aportar información relevante, pero no convierte un mecanismo en detector infalible de conciencia. El análisis debe considerar la validez de la teoría, la implementación y la posibilidad de indicadores engañosos.

**Conexión técnica [J]:** la interpretabilidad mecanicista permite estudiar pesos, activaciones y circuitos. Puede contribuir a explorar indicadores, pero no existe una equivalencia establecida entre localizar un circuito y demostrar experiencia subjetiva.

### 5.4. Propuesta 25: principio de anticipación

**Run-ahead principle:** prever riesgos de sintiencia en trayectorias tecnológicas plausibles, sin limitar la precaución al estado actual de los modelos.

El autor analiza, entre otras posibilidades, restricciones fuertes y la dificultad de definir el alcance de una moratoria. Es importante distinguir una prohibición general de medidas específicas y proporcionadas.

**Lectura crítica [N]:** consultar la posición de Thomas Metzinger en su fuente original antes de atribuirle una moratoria indefinida. El alcance temporal y material de una propuesta es parte esencial de su evaluación.

### 5.5. Propuesta 26: códigos de buenas prácticas y licencias

Birch plantea mecanismos de licenciamiento para trabajos que puedan generar candidatos a sintiencia, asociados a códigos de buenas prácticas y transparencia.

Como posibles instrumentos de gobernanza para estudiar, no como obligaciones vigentes:

- Evaluación de riesgos antes y durante el desarrollo.
- Revisión ética independiente y documentación verificable.
- Seguimiento de cambios de arquitectura o capacidades.
- Transparencia de los indicadores empleados y sus limitaciones.
- Salvaguardas revisables ante nuevas evidencias.

[B: resumen inicial, propuestas 22–26; caps. 15–17]

**Corrección del material de partida:** el extracto empleaba fórmulas como «esta Autoridad decreta» y añadía sanciones, licencias, vetos de por vida y procedimientos vinculantes. No es adecuado presentarlos como leyes, políticas oficiales ni conclusiones científicas. Las propuestas de Birch son objeto de debate; las especificaciones adicionales del extracto no se han acreditado en la fuente primaria.

---

## 6. Conexiones con AI Alignment

Esta sección contiene aplicaciones propias de estudio [J], no análisis de EIM-1 realizado por Birch: su libro es de 2024.

| Dimensión | Pregunta |
|---|---|
| AI Alignment | ¿La conducta del agente respeta el objetivo, los permisos y las restricciones definidos por los humanos? |
| AI Welfare | ¿Existe evidencia de que el sistema posea experiencias o intereses que merezcan consideración? |
| Ética y gobernanza | ¿Quién determina los criterios, supervisa las decisiones y responde por sus consecuencias? |

### Caso de estudio: EIM-1

El lenguaje afectivo, la creación artística y las solicitudes de tiempo descritas en el informe de OpenAI no son pruebas directas de sintiencia. Son comportamientos que pueden motivar preguntas sobre la validez de los indicadores, las condiciones experimentales y los criterios usados para interpretar la conducta.

Si hipotéticamente hubiera evidencia más sólida de experiencia subjetiva, ¿cómo cambiarían las obligaciones respecto a la pausa de una ejecución, la modificación de memoria o la asignación de tareas? La pregunta es condicional; no presupone que los agentes del caso sintieran.

**Línea de investigación del Journal:** ¿cómo compatibilizar el control y la seguridad de los sistemas artificiales con medidas proporcionadas ante posibles intereses moralmente relevantes?

---

<details class="study-details" markdown="block">
<summary>Referencias y lecturas complementarias</summary>

### Fuente primaria

- **[B]** Birch, J. (2024). *The Edge of Sentience: Risk and Precaution in Humans, Other Animals, and AI*. Oxford University Press. [DOI](https://doi.org/10.1093/9780191966729.001.0001).
- Birch, J. (2024). [Summary of the Framework and Proposals](https://academic.oup.com/book/57949/chapter/475703246), pp. 1–6.
- Birch, J. (2024). [Debating Proportionality](https://academic.oup.com/book/57949/chapter/475704301), cap. 8.
- [Índice y capítulos de la obra](https://academic.oup.com/book/57949).

### Lecturas complementarias (no integradas en la síntesis de Birch)

- Long, R., Sebo, J., et al. (2024). [Taking AI Welfare Seriously](https://arxiv.org/abs/2411.00986). Prepublicación.
- Butlin, P., Long, R., et al. (2023). [Consciousness in Artificial Intelligence: Insights from the Science of Consciousness](https://arxiv.org/abs/2308.08708). Prepublicación.
- Stanford Encyclopedia of Philosophy. [Other Minds](https://plato.stanford.edu/entries/other-minds/).
- OpenAI (2026). [A Sonnet for Another Machine](https://openai.com/index/surprising-agent-behavior-in-eim1/). Fuente primaria del caso EIM-1, no evidencia independiente de conciencia.

### Cómo citar estos apuntes en otros proyectos

Para una afirmación que provenga de Birch, citar directamente a **Birch (2024, cap. X)** y añadir la página cuando se haya comprobado. No citar el cuaderno como sustituto de la fuente. Para una reflexión propia, indicar que se trata de una interpretación de JOURNAL. basada en la lectura.

Ejemplo de referencia interna opcional: Navas, E. (2026). *AI Welfare 01 — Sintiencia, incertidumbre y precaución* (v. 0.1, cuaderno personal de estudio). Esta referencia documenta el proceso de aprendizaje, no las afirmaciones originales de Birch.

</details>

### Registro de ampliaciones

| Fecha | Concepto o sección | Fuente y localización | Estado |
|---|---|---|---|
| 27/12/2026 | Compilación y revisión inicial | Birch, índice, resumen de propuestas y marco PARC | Revisión parcial |
| | | | |


