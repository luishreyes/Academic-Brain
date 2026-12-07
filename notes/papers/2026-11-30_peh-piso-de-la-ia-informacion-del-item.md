---
title: "The AI Floor: Item Information Under Unrestricted Model Access"
authors: ["A. Peh"]
year: 2026
journal: "arXiv (preprint)"
url: https://arxiv.org/abs/2611.37080
doi:
pdf_ref:
sha256:
visibility: public
type: paper
keywords: [psicometria, evaluacion-educativa, integridad-academica, juicio-evaluativo, retencion-del-aprendizaje, educacion-superior, medida-independiente]
date_added: 2026-11-30
---

# El piso de la IA: información del ítem con acceso irrestricto al modelo

> **Nota de procedencia.** Preprint de arXiv anunciado el 30 de noviembre de 2026,
> identificador verificado contra el archivo de RSS diario por categoría y no
> calculado desde el identificador. Esta nota se escribió desde el resumen; el
> texto completo no se pudo abrir porque el entorno responde 403 al CONNECT hacia
> `arxiv.org`. **Sin revisión por pares.**

## Resumen

El trabajo formaliza qué le pasa a la psicometría de una prueba cuando no se
puede impedir que el examinado consulte un modelo generativo. El argumento es
que cada ítem adquiere un **piso**, una probabilidad mínima de acierto que no
depende de la habilidad del estudiante sino de la tasa de éxito del copiador.

Formalmente ese piso es idéntico a la asíntota inferior de un modelo logístico de
tres parámetros, el parámetro de adivinación, con la diferencia de que no vale
0,25 por tratarse de cuatro opciones: vale lo que acierte el modelo en ese ítem.
La consecuencia se deriva directamente. La información que el ítem aporta sobre la
habilidad se multiplica por un factor de 1 − c / P(θ), de modo que al subir el
piso la prueba pierde capacidad de discriminar, y la pierde primero en los ítems
fáciles y en los estudiantes de habilidad baja, que es justamente donde más se
necesita.

Las simulaciones matizan el alarmismo. Sobre unas setecientas corridas, un solo
copiador simple de 155 aprobó. El copiado ingenuo no rompe la prueba. Lo que la
rompe es que el piso suba sin que nadie lo mida.

Para el archivo, el interés principal es que Peh llega por la vía de la teoría de
respuesta al ítem a la misma recomendación que Li obtuvo contando estudios: hace
falta una medición tomada con el modelo apagado, y no como virtud metodológica
sino como requisito para que el instrumento signifique algo.

## Contribuciones principales

- Identifica el acceso irrestricto al modelo con el parámetro de adivinación de
  un modelo logístico de tres parámetros, lo que permite reutilizar toda la
  maquinaria existente de información del ítem.
- Deriva el factor 1 − c / P(θ) como la pérdida de información atribuible al
  piso.
- Muestra por simulación que el copiado ingenuo no basta para aprobar, lo que
  desplaza el problema de la detección del fraude a la medición del piso.
- Es el único trabajo de su ventana de publicación que plantea explícitamente la
  medición con el modelo apagado como requisito psicométrico.

## Metodología

Derivación analítica sobre el modelo logístico de tres parámetros, más
aproximadamente 700 corridas de simulación con copiadores de distinta
sofisticación. Sin participantes humanos.

## Hallazgos clave

- El acceso irrestricto al modelo induce una asíntota inferior por ítem igual a
  la tasa de acierto del copiador.
- La información del ítem sobre la habilidad se degrada por el factor
  1 − c / P(θ).
- La degradación es mayor en ítems fáciles y en el extremo bajo de la
  distribución de habilidad.
- 1 de 155 copiadores simples aprobó en las simulaciones.

## Limitaciones

- Preprint sin revisión por pares.
- Resultado puramente analítico y simulado. Ningún estudiante pasó por el
  estudio, y la tasa de acierto del copiador se supone, no se mide.
- El modelo asume que el piso es constante por ítem, cuando en la práctica
  depende de cómo se formule la consulta al modelo.
- No ofrece un procedimiento operativo para estimar el piso en una prueba real,
  que es lo que haría falta para usarlo.

## Notas relacionadas

- [[concepts/psicometria]]
- [[concepts/evaluacion-educativa]]
- [[concepts/integridad-academica]]
- [[concepts/juicio-evaluativo]]
- [[concepts/retencion-del-aprendizaje]]
- [[concepts/educacion-superior]]
- [[notes/papers/2026-11-30_srijiwangsa-chatbot-farmacologia-uso-voluntario]] — el caso empírico del mismo problema: cuando la condición de uso no se controla ni se mide, el contraste entre brazos estima otra cosa de la que se cree.
- [[notes/papers/2026-11-27_kurc-contraverificacion-calibracion-recurso-abierto]] — Kurç mide en un examen de recurso abierto real lo que Peh modela: con acceso al modelo, lo que discrimina entre estudiantes deja de ser el contenido del ítem y pasa a ser la conducta de verificación.
