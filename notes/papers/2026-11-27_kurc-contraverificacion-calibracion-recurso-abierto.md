---
title: "Cross-verification behavior and confidence calibration in open-resource assessment with generative AI"
authors: ["M. Kurç", "E. Dansuk", "N. Tunalı"]
year: 2026
journal: "JMIR Medical Education"
url: https://doi.org/10.2196/105832
doi: 10.2196/105832
pdf_ref:
sha256:
visibility: public
type: paper
keywords: [confianza-en-la-ia, alfabetizacion-en-ia, juicio-evaluativo, evaluacion-educativa, sobredependencia-de-la-ia, educacion-medica, educacion-superior]
date_added: 2026-11-30
---

# Contraverificación y calibración de la confianza en evaluación de recurso abierto con IA generativa

> **Nota de procedencia.** Esta nota se escribió sin acceso al texto completo. La
> política de red del entorno responde 403 al CONNECT hacia los sitios de las
> editoriales, de modo que el artículo no se pudo abrir. Las cifras provienen
> del registro de PubMed (PMID 43102976), que entrega el resumen estructurado y
> la fecha de publicación de primera mano. Los coeficientes citados son los que
> el resumen publica; la tabla completa no se ha visto.

## Resumen

El estudio pregunta qué conducta del estudiante predice el desempeño cuando se
le permite usar IA generativa durante una evaluación. La respuesta, medida sobre
137 de 193 estudiantes de fisioterapia en un examen de recurso abierto de treinta
ítems, es que el predictor no es cuánta IA se usa sino con qué frecuencia se
contraverifica lo que la IA devuelve.

El diseño siembra el cuestionario con ítems trampa construidos para inducir
alucinación, y recoge la confianza declarada ítem por ítem, lo que permite
calcular calibración además de exactitud. Ciento ocho de los 137 participantes
usaron IA durante la prueba, de modo que la medición se tomó con la herramienta
encendida y en manos del estudiante. Esa condición importa para interpretar el
resultado: el trabajo no mide lo que queda tras retirar la herramienta, mide la
conducta de uso y su rendimiento inmediato.

El segundo hallazgo es el que tiene consecuencias para el diseño curricular. La
calibración difirió entre grupos y resultó **peor** entre quienes ya habían
completado la electiva de inteligencia artificial de la institución. Es decir que
la formación previa en IA, tal como estaba dictada, se asocia con más confianza
sin más acierto.

## Contribuciones principales

- Separa empíricamente la **cantidad** de uso de IA de la **conducta de
  verificación**, y muestra que solo la segunda predice el desempeño.
- Introduce ítems trampa diseñados para inducir alucinación como instrumento de
  evaluación, no solo como curiosidad experimental.
- Documenta un efecto adverso de la alfabetización en IA sobre la calibración,
  que contradice el supuesto implícito de que esa alfabetización se acumula y
  siempre ayuda.

## Metodología

Transversal de tres grupos sobre 137 de 193 estudiantes de fisioterapia. Examen
de recurso abierto de treinta ítems con confianza declarada por ítem e ítems
trampa de alucinación. Regresión sobre el puntaje total con la frecuencia de
contraverificación y la cantidad de uso como predictores. Calibración evaluada
con puntaje de Brier y comparada entre grupos con prueba H.

## Hallazgos clave

- La frecuencia de contraverificación predijo el puntaje total: β = 2,98, IC 95 %
  [1,27; 4,68], P < 0,001.
- La cantidad de uso de IA no predijo el puntaje: β = −0,26, P = 0,05.
- La calibración difirió entre grupos: Brier, H₂ = 10,23, P = 0,006.
- La brecha de calibración fue mayor entre quienes habían cursado la electiva de
  IA: β = 0,078, P = 0,005.
- Exactitud del 70,5 % en los ítems donde se declaró confianza máxima.
- 108 de 137 participantes usaron IA durante el examen.

## Limitaciones

- Transversal y observacional en cuanto a la conducta de verificación: nadie fue
  asignado a contraverificar más o menos, de modo que el coeficiente admite
  confusión por habilidad previa.
- La medición se toma **con la herramienta presente**. El estudio no establece
  qué queda cuando se retira, que es el criterio que distingue extensión
  cognitiva de sustitución.
- Una sola institución y una sola disciplina.
- El efecto adverso de la electiva se mide sobre quienes la eligieron, no sobre
  asignados a ella, así que puede reflejar quién se matricula y no qué enseña.
- La cantidad de uso con P = 0,05 queda en el límite y el resumen no reporta el
  intervalo, de modo que «no predice» debe leerse como «no se distingue de cero
  en esta muestra».

## Notas relacionadas

- [[concepts/confianza-en-la-ia]]
- [[concepts/alfabetizacion-en-ia]]
- [[concepts/juicio-evaluativo]]
- [[concepts/evaluacion-educativa]]
- [[concepts/sobredependencia-de-la-ia]]
- [[concepts/educacion-medica]]
- [[concepts/educacion-superior]]
- [[notes/papers/2026-02-09_llm-asistentes-medicos-fiabilidad-publico]] — Bean mide el otro lado del mismo fenómeno: la exactitud de las personas asistidas cae muy por debajo de la del modelo, de modo que el fallo está en la interacción y no en lo que la máquina sabe. Kurç identifica cuál es el gesto que la corrige.
- [[notes/papers/2026-10-01_nakamura-aumento-o-erosion-descarga-cognitiva]] — la regulación de la descarga cognitiva que Nakamura teoriza tiene aquí un indicador conductual observable y medido.
