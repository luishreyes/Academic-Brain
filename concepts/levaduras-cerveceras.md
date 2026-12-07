---
type: concept
keyword: levaduras-cerveceras
aliases: [brewing yeast, levadura cervecera, non-Saccharomyces, no-Saccharomyces, lager yeast, levadura lager, Saccharomyces pastorianus, cerveza, beer, brewing, fermentación cervecera]
---

# Levaduras cerveceras

Levaduras empleadas en la elaboración de cerveza y su ingeniería, incluidas las no convencionales (no-*Saccharomyces*, híbridos interespecíficos de novo) y las estrategias que modulan el perfil sensorial del producto: repertorio enzimático que libera precursores aromáticos del lúpulo y el mosto, supresión de defectos como el *phenolic off-flavor*, y co-fermentación dirigida.

## Nota de taxonomía

Esta página se creó el 7 de diciembre de 2026 para dar sitio a cuatro notas que colgaban de `ingenieria-de-alimentos`, un keyword de 22 notas donde el subgrupo cervecero quedaba indistinguible del resto de la ciencia de alimentos. El boletín de biotecnología había discutido la misma hipótesis de diseño de cepa durante siete ediciones sin una sola nota del vault donde apoyarla, y la causa era taxonómica, no de literatura.

Dos notas que mencionan cerveza quedan deliberadamente fuera: el análisis de sostenibilidad de cerveza artesanal y el estudio de sonido y elección de cerveza sin alcohol en comercio electrónico. Tratan de cerveza y no de levaduras cerveceras, y estirar el keyword para alcanzarlas sería forzar una conexión.

## Qué dice la literatura

Las cuatro notas del vault convergen en un punto que no es obvio: **el perfil sensorial de la cerveza se gobierna mejor desde el repertorio enzimático de la levadura que desde la dosis de lúpulo.** Buena parte de los terpenos del lúpulo llegan al mosto como glucósidos no volátiles, invisibles al olfato, y *Saccharomyces cerevisiae* tiene actividad β-glucosidasa débil. Quien aporte esa enzima libera aroma que ya estaba en la materia prima.

Dos trabajos independientes de 2026 miden ese mismo mecanismo y llegan por caminos distintos. Wang, Gu, Fox y colegas cribaron 90 aislados de granos fermentados de Baijiu y se quedaron con *Wickerhamomyces anomalus* M3, de alta β-glucosidasa, y *Pichia kluyveri* B21, de alta β-liasa. M3 subió el linalool a 170,44 µg/L y generó 7,75 µg/L de β-citronelol que no existía en la cerveza de referencia con US05; B21, por una ruta enzimática completamente distinta, liberó tioles volátiles unidos a cisteína y glutatión, con 270,52 ng/L de 3-mercaptohexan-1-ol y sus notas a fruta tropical. Yuan, Hou y He, en cambio, cribaron doce no-*Saccharomyces* y escogieron *Pichia kudriavzevii* KD4 (174,39 U/mL de β-glucosidasa) para co-fermentar con US05, no para sustituirla, y reportan aumentos de 92,6 veces en geraniol, 10,4 en nerol y 1,8 en linalool.

La discrepancia entre esos dos números merece atención y no es una contradicción. Wang publica concentraciones absolutas modestas en fermentación con la cepa no convencional; Yuan publica veces de mejora sobre una línea base de US05 en co-fermentación con inoculación escalonada, con la no-*Saccharomyces* 36 horas por delante. El contraste sugiere que la co-fermentación secuencial extrae más de la misma enzima que la fermentación pura, aunque ninguno de los dos estudios lo prueba de frente porque no comparten control. Esa comparación es un experimento barato que nadie ha hecho.

El tercer trabajo empuja en la dirección opuesta y por eso ilumina. Nasuti, Iannuzziello y Solieri no añaden aroma: **quitan un defecto.** Su híbrido de novo FM1, obtenido por apareamiento espora a espora entre una cepa de masa madre y una cervecera criotolerante, fermentaba mejor que ambos parentales pero convertía el ácido ferúlico del mosto en 4-vinil guayacol, con su olor a clavo y a medicina. Tras mutagénesis UV y cribado sobre ácido ferúlico aislaron FM1.45, que degrada 23,9 % del ácido ferúlico frente al 57,6 % del parental y conserva la ventaja fermentativa. El fenotipo se explica por la pérdida del clúster *PAD1-FDC1* de *S. eubayanus* más un corrimiento de marco en el *FDC1* de *S. cerevisiae*, y el mutante pasó de 3n a 4n recuperando viabilidad de esporas. Lo notable del método es su motivación regulatoria: hibridación y UV en lugar de CRISPR mantienen la cepa fuera de la categoría de organismo modificado en la legislación europea. La ingeniería de cepa cervecera se diseña aquí contra una restricción legal, no solo contra una restricción bioquímica.

La cuarta nota, de Bolanos-Barbosa, Rodríguez, Acuña, Cruz y Reyes, entra por el biomaterial y acaba midiendo lo mismo. Encapsular *S. cerevisiae* en alginato al 3 % con CaCl₂ 0,1 M produjo diferencias sensoriales significativas entre cuatro cepas, y las tres que nombran son astringencia, **geraniol** y ácido cáprico. Que el geraniol aparezca como marcador en tres de las cuatro notas, por encapsulación en una y por β-glucosidasa heteróloga en las otras dos, da un observable compartido para comparar estrategias que de otro modo no se hablan. El trabajo también deja la limitación más dura del conjunto: la viabilidad celular y las propiedades mecánicas del encapsulado caen en usos consecutivos, lo que restringe la reutilización y con ella el argumento económico.

Hay una limitación que las cuatro comparten y conviene leer como una sola: **todo está medido en micro-fermentación o escala de laboratorio.** Ninguna de las cepas ni de las formulaciones se ha validado en tanque, y en el caso de los híbridos lager tampoco con panel de catadores. Para un eje de trabajo que apunta a producción cervecera, esa es la brecha abierta, y es la misma brecha que el boletín de biotecnología viene señalando cuando insiste en que un fenotipo validado en matraz no predice el comportamiento bajo presión hidrostática.

## Notas que usan este concepto
- [[notes/papers/2023-03-31_levadura-encapsulada-cerveza-perfil-sensorial]]
- [[notes/papers/2026-07-05_levadura-lager-hibridacion-sin-off-flavor]]
- [[notes/papers/2026-07-05_levaduras-no-saccharomyces-cerveza-baja-alcohol]]
- [[notes/papers/2026-07-05_pichia-glucosidasa-aroma-terpenos-cerveza]]
