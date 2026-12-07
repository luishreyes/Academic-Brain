---
type: concept
keyword: medida-independiente
aliases: [independent measure, medida independiente, prueba sin asistencia, unassisted assessment, AI-free assessment, medición con la herramienta retirada, tool-removed measurement, delayed unassisted test, piso de la IA]
---

# Medida independiente

Criterio de diseño por el cual el desempeño se mide con la herramienta de IA retirada, en una tarea que el estudiante resuelve sin asistencia, de modo que el resultado informe sobre la capacidad instalada en la persona y no sobre el sistema compuesto por persona y modelo. Se instancia cuando un estudio declara una prueba sin asistencia, una medición diferida o un brazo de retirada, y se incumple cuando la única medida se toma con el modelo delante.

## Qué dice la literatura

Esta página nace de una constatación de conteo, no de una tesis. Li y colegas (2026) revisaron 93 estudios empíricos sobre IA generativa y aprendizaje, y encontraron que 69 jamás toman una medida con la herramienta retirada: el desempeño que reportan es el del binomio estudiante más modelo, y se lee como si fuera el del estudiante. Eso convierte el criterio en el filtro más barato y más discriminante que se le puede aplicar a la literatura del área, porque decide por sí solo si un resultado habla de aprendizaje o de productividad asistida.

Los cuatro trabajos del vault que sí la toman muestran para qué sirve. Bastani y colegas (2025) tienen el diseño más limpio, con el examen sin asistencia preregistrado como análisis primario y los problemas del examen pareados con los de práctica: el brazo que recibía la respuesta de entrada subió un 48 % mientras practicaba y cayó un 17 % al retirarle la herramienta, y el brazo que retenía la solución subió un 127 % en la práctica y quedó indistinguible del control en el examen. Las dos cifras del mismo estudio son la demostración de que la medida con la máquina encendida y la medida con la máquina apagada pueden apuntar en direcciones opuestas dentro de un mismo experimento. Barcaui (2025), con una prueba sorpresa a los 45 días, encontró 57,5 % de retención en el grupo con ChatGPT contra 68,5 % en el tradicional. Contractor y Reyes (2026), evaluando a 211 estudiantes sin asistencia a una semana, hallaron lo contrario, una ganancia de 0,27 SD que persiste, y la diferencia con Barcaui está en que separaron el uso para entender del uso para producir. Kosmyna y colegas (2025) añadieron la vía fisiológica, con conectividad neuronal más débil y peor recuerdo del propio texto en escritura asistida.

Peh (2026) llega al mismo requisito por la puerta de la psicometría, y es la derivación que convierte el criterio en algo más que una preferencia metodológica. Si no se puede impedir el acceso al modelo, cada ítem adquiere un piso igual a la tasa de acierto del copiador, formalmente la asíntota inferior de un modelo logístico de tres parámetros, con la diferencia de que no vale 0,25 por haber cuatro opciones sino lo que el modelo acierte. La información que el ítem aporta sobre la habilidad se multiplica entonces por un factor de 1 − c / P(θ), de modo que la prueba pierde discriminación primero en los ítems fáciles y en los estudiantes de habilidad baja, que es donde más se necesita. Dicho de otro modo: sin una medición tomada con el modelo apagado el instrumento deja de significar algo, y eso no depende de que el estudiante copie. Las simulaciones de Peh, con un solo aprobado entre 155 copiadores simples sobre unas setecientas corridas, sugieren que lo que rompe la prueba no es el copiado ingenuo, es que el piso suba sin que nadie lo mida.

El límite de la página está en el otro extremo del criterio. Una medida independiente dice si quedó capacidad instalada, pero no dice cómo se instaló, y los estudios que la toman suelen ser los que menos describen el reparto del trabajo durante la actividad. Kurç (2026) deja ver el hueco desde fuera: la frecuencia con que el estudiante contraverifica lo que el modelo le dice predijo su puntaje con fuerza, mientras la cantidad de uso no predijo nada, y la calibración resultó peor justamente entre quienes ya habían cursado la electiva de inteligencia artificial. Es decir, el proceso que produce el resultado en la prueba sin asistencia es un verbo, no una dosis, y ninguno de los cuatro estudios con medida independiente lo registró. El diseño que cierra este hueco mide dos veces, con la herramienta y sin ella, y además observa qué hizo la persona mientras la tenía delante.

## Notas que usan este concepto
- [[notes/papers/2025-06-25_genai-sin-guardrails-puede-danar-aprendizaje]]
- [[notes/papers/2025-11-29_chatgpt-muleta-cognitiva-retencion]]
- [[notes/papers/2026-06-28_brain-on-chatgpt-deuda-cognitiva]]
- [[notes/papers/2026-07-09_impacto-aprendizaje-genai-rct]]
- [[notes/papers/2026-11-30_peh-piso-de-la-ia-informacion-del-item]]
