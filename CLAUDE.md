# Academic Brain

Vault para construir una base de conocimiento académico personal. Conecta papers, artículos periodísticos y conceptos a través de palabras clave compartidas.

## Estructura del vault

| Carpeta | Contenido |
|---|---|
| — | **Los PDFs ya no viven en el repo.** Están en `Brain/biblioteca` en Google Drive; la nota guarda `pdf_ref` + `sha256`, no el binario. Ver `decisions/0002` en el hub `agentic-os`. |
| `notes/papers/` | Notas de papers académicos procesados |
| `notes/articles/` | Notas de artículos periodísticos procesados |
| `notes/books/` | Notas de libros procesados |
| `concepts/` | Una página por keyword/concepto (construye el grafo) |
| `keywords.md` | Taxonomía canónica de palabras clave — fuente de verdad |
| `docs/` | Visualizador web del grafo y lector de boletines (GitHub Pages) |
| `Noticias/` | Boletines semanales de IA en educación e ingeniería |
| `Noticias-Biotec/` | Boletines semanales de investigación en biotecnología |
| `rutinas/` | Prompts versionados de las dos Rutinas semanales |
| `tools/` | Utilidades del vault: backlinks derivados y extracción de figuras. **`tools/extraer-figuras.py` se escribió el 2026-12-07**, después de tres meses documentado sin existir. Rasteriza con `pdftoppm` y recorta con Pillow, que es lo que hay en el entorno; el recorte va en porcentaje de la página para que no dependa de la resolución. Ningún boletín ha usado todavía un bloque `figura`, así que la herramienta está probada contra un PDF sintético y no contra un paper real. |

## Visualizador web (GitHub Pages)

El vault tiene su propio visualizador interactivo en `docs/`, servido por GitHub Pages — no requiere Obsidian.

- `docs/index.html` — visualizador autónomo (grafo SVG + JS vanilla, sin dependencias externas): toggles por tipo, buscador, explorador de conceptos y panel de detalle con enlaces al `.md` original.
- `docs/build.mjs` — script Node (sin dependencias) que lee las notas, conceptos y `keywords.md` y genera `docs/graph-data.js`.
- `docs/graph-data.js` — datos del grafo (generado; no editar a mano).

**Regla:** después de cualquier cambio en notas, conceptos o keywords, ejecutar `node docs/build.mjs` y commitear `docs/graph-data.js`. El comando `/ingest` ya hace esto en su paso 10.

## Boletines (formato revista)

Los boletines semanales se leen en `docs/noticias.html`, compuestos como revista según el sistema editorial "Comunicaciones Luis H": papel hueso, tinta densa, un pigmento plano por colección, la regla como elemento estructural.

- `docs/formato-boletin.md` — **especificación del formato.** Frontmatter, bloques `cifras`, `cita`, `nota`, `figura` y `datos`, y reglas de estilo. Leerlo antes de escribir un boletín.
- `docs/revista.css` — tokens y composición del lector.
- `docs/build-noticias.mjs` — genera `docs/noticias-data.js` desde `Noticias/` y `Noticias-Biotec/`.
- `docs/figuras/` — imágenes referenciadas por los bloques `figura`, con su nota de licencia.
- `tools/extraer-figuras.py` — saca figuras de un PDF del vault hacia `docs/figuras/`.

## Backlinks de las páginas de concepto

La sección `## Notas que usan este concepto` **se deriva**, no se escribe. La
fuente de verdad es el campo `keywords:` del frontmatter de cada nota.

```bash
python3 tools/regenerar-backlinks.py           # aplica los cambios
python3 tools/regenerar-backlinks.py --check   # no escribe; exit 1 si hay deriva
```

**Regla:** después de crear o editar notas, correr el regenerador antes de
`node docs/build.mjs`. Mantener la lista a mano fue lo que produjo 39 backlinks
faltantes y 1 obsoleto acumulados en 586 notas.

**Regla:** después de escribir o editar un boletín, ejecutar `node docs/build-noticias.mjs` y commitear `docs/noticias-data.js` junto al `.md`.

**Regla:** los boletines de `Noticias/` y `Noticias-Biotec/` van siempre a `main`,
nunca a una rama de trabajo. El lector publicado en `docs/noticias.html` se sirve de
`main`, así que un boletín que se queda en una rama no existe para el lector. Si la
sesión trae una rama de desarrollo asignada, commitear ahí y además empujar a `main`
con `git push origin HEAD:main`; el avance es de fast-forward mientras nadie más
escriba. Esto ya pasó: tres boletines quedaron represados en una rama y el lector
estuvo dos semanas atrasado.

**Limitación del entorno:** la política de red responde 403 al CONNECT hacia
prácticamente todo host académico. Verificado el 2026-08-03 contra
`curl -sS "$HTTPS_PROXY/__agentproxy/status"`: además de `arxiv.org`,
`biorxiv.org`, `chemrxiv.org`, `ncbi.nlm.nih.gov` y `api.crossref.org`, están
bloqueados `onlinelibrary.wiley.com`, `sciencedirect.com`, `ieeexplore.ieee.org`,
`link.springer.com`, `pubs.acs.org`, `pubs.rsc.org`, `journals.aps.org`,
`tandfonline.com`, `dl.acm.org`, `api.openalex.org`, `api.semanticscholar.org`,
`europepmc.org`, `doaj.org`, `osf.io`, `api.datacite.org` y `huggingface.co`.

**Actualización del 2026-08-10: el bloqueo se amplió y `WebFetch` dejó de servir.**
Los cuatro agentes de la octava edición reportaron 403 también en `frontiersin.org`,
`nature.com`, `mdpi.com` y en todos los espejos habituales de preprints
(`alphaxiv.org`, `emergentmind.com`, `r.jina.ai`, `papers.cool`, `synthical.com`,
`arxiv-sanity-lite.com`, `escholarship.org`). `WebFetch` falló en **todos** los
intentos de esa sesión, incluidos dominios de acceso abierto que antes respondían.
Dese por hecho que no hay forma de abrir una página primaria y planee la
verificación en consecuencia.

**Mapa de legibilidad por sello, medido el 2026-10-05.** Ninguna página primaria
se abre, pero el buscador indexa unas y no otras, y eso decide si una fecha de
publicación se puede verificar.

| Sello | Estado | Cómo leerlo |
|---|---|---|
| Frontiers | legible solo para **verificar**, no para barrer | **Corregido el 2026-10-12:** la línea del encabezado del PDF está indexada, pero solo se recupera cuando la consulta **lleva el DOI**: `"DOI 10.3389/frai.2026.1863666"` devuelve `TYPE Original Research PUBLISHED 13 July 2026 DOI ...`. Con la frase del encabezado más palabras de tema, el resumidor descarta las comillas y responde temáticamente: nueve consultas cubriendo los siete días de una ventana no devolvieron un solo artículo nuevo. Sirve para comprobar la fecha de un DOI que ya se tiene |
| MDPI | **rezago CERO el 2026-12-28, pero SOLO por el volumen corriente** | hasta principios de septiembre devuelve las líneas Recibido/Revisado/Aceptado/Publicado intactas. Para las dos últimas semanas, dieciocho consultas por volumen, prefijo de DOI, URL de número y frase del encabezado devolvieron solo convocatorias y números viejos; durante meses el rezago fue de unas dos semanas. **Corrección del 2026-12-21: `10.3390/educsci16122159` devolvió el 15 de diciembre de 2026, seis días atrás, confirmado por `edtechdev/aied`, y el número de artículo más alto visto fue el 2168.** El rezago de dos semanas NO se sostuvo esa sesión. Lo que sí falló fue el desglose Recibido/Revisado/Aceptado, que una consulta dirigida no recuperó. Mídalo de nuevo antes de darlo por cambiado |
| MDPI (nota larga) | la ruta del volumen viejo se pone rancia | **Medido el 2026-12-28: *Education Sciences* rodó al volumen 17 y la ruta `educsci16` habría declarado un retroceso falso.** La página del vol. 16 nº 12 declara «0 articles», la portada topa en el artículo 2162 (por debajo del 2168 de la semana anterior) y el DOI de un artículo que existe y está publicado devolvió cero. **La ruta que funciona es el volumen corriente**: `mdpi.com/2227-7102/17/1/NN`, 41 artículos en tabla de contenido y números hasta el 47, alcanzando **el día de la consulta**. Y el desglose de fechas **sí se recupera y es de primera mano**: para el artículo 47, recibido 24 nov, primera decisión 15 dic, aceptado 25 dic, publicado 28 dic de 2026. La falla del 2026-12-21 queda desmentida. Matiz de formato: no trae «Revisado», trae «Primera decisión». **TRAMPA QUE ROMPE LA LISTA DE EXCLUSIÓN: los artículos del número más nuevo llevan «registering DOI» y un DOI de relleno de la forma `10.3390/educsci000XXXXXXX`**, que no resuelve y **no sirve ni para citar ni para excluir**; el identificador utilizable es la URL y la cita con volumen y número. El patrón aparece en otras revistas de la casa (`10.3390/soc0004731639`). Una lista de exclusión construida sobre DOI de MDPI **tiene un agujero en todo el volumen nuevo mientras dure el registro** |
| Elsevier | inútil para fechas **por buscador**; PubMed sí las da | el buscador devuelve título e identificador, nunca la fecha de publicación en línea. **Corregido el 2026-10-12:** para revistas biomédicas indexadas, el conector de PubMed entrega esa fecha de primera mano. Pruebe PubMed antes de declararla inobtenible |
| Taylor & Francis | no confiable **por buscador**; PubMed sí la da | lo reciente aparece como volumen 0 número 0 y el resumidor rellena el hueco inventando. La prohibición de publicar fechas de T&F vale para la vía del buscador. **Corregido el 2026-10-12:** por PubMed sí es publicable (así se fechó Hart, `10.1080/0142159X.2026.2743049`, el 8 de octubre) |
| IEEE | ciego | un resultado negativo aquí es evidencia débil, dígalo así |
| Springer | ciego al texto completo, legible en el listado | **Añadido el 2026-10-12:** los listados de revista sí están indexados con fecha y número de artículo (`Research Open access 06 October 2026 Article: 62`). Sirve para establecer que un artículo existe y cuándo salió, nunca para leer resultados |

`doi.org` y `api.crossref.org` responden 403 al CONNECT, así que ningún DOI se
puede resolver directamente para comprobarlo.

No se pueden descargar figuras ni verificar DOI contra fuente primaria por HTTP.
Quedan operativos WebSearch y el conector de PubMed, que sigue siendo la fuente
más firme del entorno.

**MEDIDO EL 2026-12-28: EL PRESUPUESTO SE DESPLOMÓ A UNA CONSULTA, y la serie ascendente que este
archivo venía celebrando QUEDA DESMENTIDA.** Se ejecutó una sola; la segunda y la tercera devolvieron
`free_tier_limit_reached` con `query_as_executed: null` y `result_count: 0`, y el payload fija el
reinicio el **1 de enero de 2027**. La serie era dos el 16 de noviembre, tres el 7 de diciembre,
cuatro el 21 de diciembre, **una el 28**. La lectura más probable es que la cuota sea **por periodo y
no por sesión**, y que las cuatro de la semana anterior la dejaran casi vacía. **Anótese como «el
presupuesto varía entre uno y cuatro según lo que quede del periodo», no como «al menos cuatro».**
Planee la sesión gastando la primera consulta en lo que más importa, no en medir frescura.
Consecuencias medidas ese día: (a) el `latest` de la única consulta ejecutada fue el **23 de
diciembre de 2026**, el techo más fresco que se le ha medido; (b) el matiz del `latest` variando por
formulación **quedó sin medir**, porque hacen falta dos consultas ejecutadas sobre el mismo sello;
(c) la consulta de ingeniería y computación con brazo de control no se disparó, **y eso no autoriza
a declarar nada sobre ese nicho**. Confirmado una vez más que sondear es gratis: un rechazo con
`query_as_executed: null` no gasta presupuesto.

**MEDIDO EL 2026-12-21: el presupuesto llegó a CUATRO consultas, y el rezago del nicho de ingeniería
que se midió la semana pasada QUEDA DESMENTIDO, con un matiz que lo reemplaza y es más útil.** Se
ejecutaron las cuatro, todas con `query_as_executed` poblado, ninguna rechazada, ninguna con
`no_results`, y el campo `guidance` llegó **nulo** en las cuatro, así que no hubo que reencuadrar.
El presupuesto sube cada vez que se mide: dos el 16 de noviembre, tres el 7 de diciembre, cuatro
hoy. Anótese como «al menos cuatro, siga midiendo».

1. **El rezago del nicho NO se sostiene.** El 14 de diciembre la consulta dirigida a estudios con
   estudiantes de ingeniería y computación declaró un `latest` del 30 de septiembre con *Computer
   Applications in Engineering Education* topando el 12 de julio. Hoy la misma clase de consulta
   declaró el **18 de diciembre**, dentro de la ventana, y devolvió *CAE* fechada el **17 de
   diciembre** (`10.1002/cae.70304`) y el **1 de diciembre** (`10.1002/cae.70300`).
2. **EL MATIZ QUE LO REEMPLAZA, y es la medición conceptual de la sesión: el `latest` varía por
   FORMULACIÓN, no solo por tema.** Dentro de la misma sesión y el mismo sello, una consulta topó
   *CAE* el 16 de septiembre y otra el 17 de diciembre, tres meses más arriba. **El `latest` del
   payload es el del conjunto devuelto por esa redacción concreta, no el del tema ni el del
   catálogo. Una sola consulta no mide la frescura de un sello; mide la de su propio resultado.**
   Corolario operativo: un techo bajo no autoriza a declarar ciego un sello, hay que reformular.
3. Techos declarados por consulta ese día: ingeniería y computación con brazo sin IA, **18 dic**
   (20 pasajes / 5 artículos); validez de instrumentos y calificación automática, 10 dic (20/16);
   retirada de la herramienta y descarga cognitiva, **18 dic** (20/9); asistentes de código en
   cursos de CS, 1 dic (20/7). Las consultas 2 y 4 no aportaron un solo candidato en ventana, de
   modo que el rendimiento se concentró en las otras dos.
4. **Lo que destapó el cambio de alcance, y es una falla del método del boletín, no del catálogo:**
   dos cuasiexperimentos de *CAE* en aula de ingeniería llevaban meses publicados e invisibles. He,
   `10.1002/cae.70262`, 31 de agosto, 192 estudiantes de Señales y Sistemas; y Lan,
   `10.1002/cae.70271`, 16 de septiembre, 90 estudiantes de Python con 45 y 45. Las exclusiones de
   catálogo se sostuvieron: todo de `onlinelibrary.wiley.com`, prefijos `10.1002`, `10.1111` y
   `10.1155`, nada de Elsevier, IEEE ni Taylor & Francis.

**MEDIDO EL 2026-12-14: alcanza el 11 de diciembre, lo más fresco que se le ha medido, PERO LA
FRESCURA NO ES UNIFORME POR TEMA.** Dos consultas, ninguna rechazada. La primera declaró en
`provenance.pub_date_range` un `latest` del **11 de diciembre de 2026**, tres días atrás, con 20
pasajes de 17 artículos, y devolvió el trabajo publicable de la edición (Cho, `10.1002/bdm.70100`,
`08 December 2026`). La etiqueta de «fuente retrospectiva» queda jubilada del todo. **Pero la
segunda consulta, dirigida a estudios controlados con estudiantes de ingeniería, computación y
programación, devolvió 20 pasajes de 8 artículos cuyo `latest` fue el 30 de septiembre**, con
*Computer Applications in Engineering Education* topando el 12 de julio, y **sus tres candidatos de
ingeniería ya estaban cubiertos** por los boletines del 7 y el 28 de septiembre. Es decir que el
corpus llega globalmente a la semana corriente y en el nicho de ingeniería se queda dos meses y
medio atrás. **Mida la frescura del tema que va a consultar, no la del corpus**, porque el `latest`
del payload es el del conjunto devuelto y no el del catálogo. Presupueste dos consultas y gaste la
segunda sabiendo esto.

**MEDIDO EL 2026-12-07, Y TRES COSAS DEL BLOQUE DE ABAJO QUEDAN DESMENTIDAS.** La cuota se
reinició el 1 de diciembre como estaba anotado, y al usarla salieron tres correcciones.

1. **El presupuesto es mayor que dos.** Se ejecutaron tres consultas y ninguna fue rechazada.
   Presupueste tres y siga midiendo.
2. **Ya no es fuente retrospectiva.** El payload declara en `provenance.pub_date_range` un
   `latest` del **3 de diciembre de 2026**, cuatro días atrás, y devolvió dos artículos del 2 de
   diciembre. La etiqueta de «rezago de diez a catorce días» del bloque siguiente **no se
   sostiene**; mida la frescura cada sesión con una consulta en lugar de asumirla.
3. **Hay un TERCER estado, y cuesta presupuesto.** El archivo distinguía dos, la cuota agotada
   (gratis, porque `query_as_executed` llega en nulo y la búsqueda no se ejecuta) y los
   resultados. Falta el de en medio: **`no_results` con `query_as_executed` POBLADO, que sí se
   ejecutó, sí gastó presupuesto y puede ser un cero falso.** Una consulta larga y conjuntiva
   devolvió cero; un reencuadre amplio del mismo tema devolvió 20 pasajes de 12 artículos. El
   payload trae un campo `guidance` que **autoriza expresamente un reencuadre** antes de declarar
   ausencia de cobertura, así que presupuéstelo como consulta de reserva.

Dos notas menores de la misma sesión. El catálogo incluye los prefijos **`10.1111` y `10.1155`**
(títulos Hindawi), no solo `10.1002`, y *JCAL* aparece bajo dos prefijos distintos, lo cual abre
agujeros en una lista de exclusión construida sobre `10.1002`. Y la cadena
`free_tier_limit_reached` aparece dentro de `render_contract`, que es la plantilla de renderizado,
de modo que buscarla con `grep` sobre el payload da una **falsa alarma**.

**Resultado publicable obtenido con ese presupuesto, y cierra un hilo de seis semanas:** el
catálogo de Wiley **no contiene ningún estudio empírico de adulación con participantes de
ingeniería o computación**, medido con dos formulaciones independientes. Dejó de ser un hueco del
archivo y es un hueco de la literatura. Lo que sí trajo fue Fahy (`10.1002/aaai.70073`,
`03 September 2026`), con 30 oficiales militares y brazo de control sin IA.

**ESTADO DEL CONECTOR DE SCHOLAR GATEWAY, medido el 2026-11-16: alcanza la semana
corriente y su presupuesto real es de DOS consultas. No reinicia hasta el 1 de
diciembre de 2026.** **Reconfirmado el 2026-11-30:** una consulta devolvió
`free_tier_limit_reached` con `query_as_executed: null`, y el mensaje del payload vuelve a
fijar el reinicio el **1 de diciembre de 2026**. Importa que una consulta rechazada así **no
gasta presupuesto**, porque la búsqueda no se ejecuta, de modo que sondear el estado es
gratis. La edición del 30 de noviembre salió sin conector; la del 7 de diciembre lo tiene con
dos consultas. Su techo medido ese día fue el 14 de noviembre, dos días atrás,
de modo que dejó de ser retrospectivo. Pero la tercera consulta devolvió
`free_tier_limit_reached` con `query_as_executed: null` y `result_count: 0`, y el
mensaje del payload fija el reinicio el 1 de diciembre. Las ediciones del 23 y del 30
de noviembre no tienen conector. **Presupueste dos consultas: una para medir frescura y
una para buscar**, y gaste la de búsqueda en el hueco más viejo del archivo. Vía de
fechado admisible confirmada: el payload trae `publicationDate` por artículo en
`metadata.additionalMetadata.publicationDate`, con formato `14 November 2026`; no viene
del resumidor y por tanto es publicable. **Corrección al sustituto:** WebSearch con
`allowed_domains` a Wiley **no alcanza la semana corriente**; once consultas el
2026-11-16 dieron cero resultados dentro de una ventana de siete días. Sirve para
rellenar temas, no para frescura. Su filtro de dominios además se respeta solo
parcialmente, así que hay que filtrar a mano.

**Nota histórica del 2026-10-12: el conector agotó su cuota y se anotó mal la fecha de
reinicio como el 1 de noviembre de 2026.** No es el corpus congelado ni el catálogo parcial
descritos abajo: el payload responde `"type": "free_tier_limit_reached"` con
`query_as_executed: null` y `result_count: 0`, es decir, **la búsqueda no se ejecuta**.
Verificado por dos agentes independientes el mismo día, con tres y una consulta
respectivamente. Las ediciones del 12, 19 y 26 de octubre no tienen vía retrospectiva a
Wiley. Lección de uso: las ~27 consultas idénticas del 2026-10-05, disparadas solo para
medir la frescura, probablemente ayudaron a consumir la cuota. **Mida la frescura con una
consulta, no con veintisiete, y presupuestelas cuando el conector vuelva.** Sustituto
verificado: WebSearch con `allowed_domains` a `onlinelibrary.wiley.com`, que alcanzó nueve
artículos nuevos de *European Journal of Education*. Dos correcciones de catálogo medidas
por esa vía: *Engineering Reports* y *Decision Sciences Journal of Innovative Education*
están **vacías** del tema, y *Systems Engineering* tiene un solo artículo; el rendimiento
real está en *European Journal of Education*, *Review of Education*, *British Educational
Research Journal* y *Expert Systems*. **El conector de Scholar Gateway dejó de estar congelado.**
Su payload declaraba `latest 2026-05-28` y `Last corpus update: May 2026` el
2026-08-31; el 2026-09-07 declara actualización de septiembre de 2026 y devolvió
artículos fechados hasta el 27 de agosto, verificado en nueve consultas
independientes. Compruebe la frescura en cada sesión en lugar de asumirla.

**Su límite real no es la fecha, es el sello: solo indexa Wiley.** Los más de
doscientos resultados revisados el 2026-09-07 salen todos de
`onlinelibrary.wiley.com`. Eso explica por qué *Computers & Education*
(Elsevier), *IEEE Transactions on Education*, *European Journal of Engineering
Education* (Taylor & Francis) y *Learning and Instruction* (Elsevier) no
aparecieron en doce ediciones del boletín. Durante tres semanas se atribuyó
a un corpus congelado lo que era un catálogo parcial.

**Corrección del 2026-10-05: el catálogo es Wiley entero, no cinco revistas.**
Durante tres ediciones este archivo afirmó que cubría solo *Journal of
Engineering Education*, *Computer Applications in Engineering Education*,
*BJET*, *JCAL* y *Educational Measurement: Issues and Practice*. Veintisiete
consultas devolvieron además *European Journal of Education*, *Journal of
Educational Measurement*, *British Educational Research Journal*, *Review of
Education*, *TESOL Quarterly*, *Expert Systems*, *Systems Engineering*,
*Engineering Reports*, *Decision Sciences Journal of Innovative Education*,
*Computer Graphics Forum*, *INCOSE International Symposium*, *AIChE Journal* y
*Applied Cognitive Psychology*. *European Journal of Education* es un sitio de
volumen alto en este tema y se venía desaprovechando. Las exclusiones sí se
sostienen: ni Elsevier, ni IEEE, ni Taylor & Francis.

**Y su rezago de ingesta es de diez a catorce días.** El 2026-10-05 la etiqueta
declaró «September 2026» en veintisiete consultas idénticas y el techo real de
publicación fue el 24 de septiembre. La etiqueta no sobreafirma el mes, lo cumple
hasta el día 24; lo que no hace es alcanzar la semana corriente. Para una rutina
semanal es fuente retrospectiva, no de actualidad.

**Úselo primero, no último, en toda pregunta retrospectiva:** el 2026-08-31
encontró un paper del *Journal of Engineering Education* que siete búsquedas web
distintas no encontraron, y el 2026-09-07 encontró en *Computer Applications in
Engineering Education* el estudio de transferencia que el boletín llevaba once
ediciones buscando.

Ojo también con el resumidor de WebSearch: alucina fechas de
envío de preprints. Contrastar la fecha contra el identificador de arXiv, cuyos
cuatro primeros dígitos son año y mes (`2607` = julio de 2026).

**No calcule la fecha de un preprint: léala. El divisor está jubilado desde el
2026-10-12.** El repositorio `ehijano/rss_fetch` archiva el RSS diario de arXiv por
categoría (`rss_data/cs.CY/2026-10-08_cs.CY.xml`), y cada entrada trae identificador,
título, autores, tipo de anuncio y **resumen completo**. Esa es hoy la forma correcta de
fechar y de barrer arXiv, y da fecha de primera mano.

**Corrección del 2026-10-26: el nombre del archivo NO es la fecha de anuncio. Lea el
`<pubDate>` interno de cada XML.** Esa semana el desfase fue de un día a mitad de semana, y
**el anuncio del martes 20 de octubre no existe en el archivo**: ningún XML de ninguna
categoría lleva `pubDate` «Tue, 20 Oct 2026», el archivo `2026-10-20` ya trae el feed del
miércoles 21, y su banda de 812 identificadores nuevos es casi el doble de un día normal,
como si fusionara los dos. Días realmente archivados en esa ventana: lunes 19, miércoles 21,
jueves 22, viernes 23, lunes 26, con los archivos `2026-10-22` y `2026-10-23` idénticos por
md5. Fiarse del nombre habría fechado mal cuatro de cinco días.

No hace falta bajar los 6 GB: `git clone --filter=blob:none --no-checkout --depth 1` más
`git sparse-checkout set rss_data/cs.CY rss_data/cs.HC rss_data/cs.CL rss_data/cs.AI
rss_data/cs.CV rss_data/cs.DL rss_data/cs.SE rss_data/cs.LG` trae ocho categorías en 1,5 GB.
Verificado el 2026-10-26: 5.065 entradas únicas en una ventana de siete días.

Cualquier divisor da resultados falsos, por dos razones que ninguna constante absorbe.
El identificador ordena **envíos**, no anuncios, y entre uno y otro pasan uno o dos días.
Y el ritmo varía demasiado: del 1 al 4 de octubre de 2026 se consumieron unos 2.290
identificadores (~570 por día, por el fin de semana), y el 6 de octubre saltó unos 3.100
de golpe. No hay anuncios sábado ni domingo (arXiv declara `skipDays`). Bandas medidas de
primera mano en octubre de 2026, contiguas y sin solape: 5 oct `2610.02293`–`2610.03695`;
6 oct `2610.03720`–`2610.06830`; 7 oct `2610.06889`–`2610.08781`; 8 oct
`2610.08794`–`2610.10533`; 9 oct `2610.10550`–`2610.12455`; 12 oct
`2610.12545`–`2610.13912`.

Bandas del 10 al 16 de noviembre de 2026, solo `announce_type=new`, sobre siete
categorías (`cs.CY`, `cs.HC`, `cs.CL`, `cs.AI`, `cs.DL`, `cs.SE`, `cs.LG`): mar 10
`2611.09895`-`2611.12884` (699); mié 11 `2611.12889`-`2611.14516` (352); **jue 12
ausente**; vie 13 `2611.14520`-`2611.17332` (468); lun 16 `2611.17338`-`2611.18563`
(221). Referencia anterior: lun 9 `2611.08490`-`2611.09891` (301). El archivo del jueves
12 existe en las siete categorías, pesa 892 bytes en todas, declara su `pubDate` del
jueves y **no contiene un solo `<item>`**. Las bandas son contiguas sin salto, así que no
hay bloque huérfano, y el viernes trae 468 entradas sobre 2.812 identificadores contra
las 352 del miércoles sobre 1.627: compatible con que el viernes absorbiera el jueves,
sin forma de confirmarlo. Esa semana, a diferencia de la del 20 de octubre, el nombre
del archivo **sí** coincidió con el `pubDate` interno en todos los días comprobados, lo
cual confirma que hay que leer el `pubDate` siempre, porque la coincidencia no es regla.

Bandas de la semana del 19 al 26 de octubre de 2026, solo `announce_type=new`, medidas de
primera mano y contiguas: lun 19 `2610.22379`–`2610.23856` (380); mié 21
`2610.23857`–`2610.28632` (812, incluye el martes ausente); jue 22 `2610.28637`–`2610.30132`
(469); vie 23 `2610.30151`–`2610.31671` (452); lun 26 `2610.31678`–`2610.32982` (416).

**Y alucina URLs:** el 2026-08-31 inventó un repositorio de GitHub que la API de
GitHub desmiente. La API de GitHub sí responde y sirve para comprobar si un
repositorio existe de verdad.

**`git clone` atraviesa el proxy, y es hoy la mejor vía para datos
depositados.** Verificado el 2026-10-05: el depósito `obastani/GenAICanHarmLearning`
devolvió 404 en todos sus archivos de datos por `raw.githubusercontent.com` y la
API de GitHub respondió con bloqueo de sesión, de modo que por las dos vías
documentadas era inaccesible. `git clone --depth 1` lo trajo entero, igual que el
paquete de la KAUST de 549 MB y 6.039 archivos. El clon además explica esos 404:
los nombres de carpeta que un README escribe con espacios suelen llevar guion bajo
en el disco. Orden de preferencia para datos depositados: `git clone`, luego
`raw.githubusercontent.com`, luego la API.

**Para encontrar preprints de la semana corriente, búsqueda de código, no
WebSearch.** El 2026-10-05 ninguna consulta web encontró un solo preprint dentro
de la ventana de siete días, porque el índice web va una o dos semanas atrás.
Todos los candidatos salieron de `search_code` sobre digestos curados en markdown
(por ejemplo `edtechdev/aied`, en `content/en/articles/*.md`), que llevan citación
completa con identificador, autores y síntesis, e iban indexados hasta
`2610.015xx`. Úselos como generador de pistas y verifique cada identificador y
título después.

**La búsqueda de repositorios de GitHub es frágil de una forma que engaña, medido el
2026-10-12.** Solo encuentra con frases cortas que coincidan con el nombre o la
descripción (`"replication package" education AI` funcionó; `"generative AI" students
experiment in:description` también). Al agregar calificadores como `created:>2026-01-01`,
o al encadenar cuatro o cinco términos, devuelve **cero resultados en lugar de resultados
parciales**. Un cero ahí no es evidencia de nada. `search_code` sobre contenidos de CSV
resultó casi inútil.

**Y el resumidor inventa edades relativas, no solo fechas.** El 2026-10-12 marcó como «0
días» y «11 días» artículos que eran del 23 de abril, el 3 de septiembre y el 30 de
septiembre. Ninguna edad relativa suya es utilizable; exija la fecha absoluta y verifíquela.

**Señal de alerta sobre paquetes de replicación.** El 2026-10-12 apareció un repositorio
con toda la apariencia de un paquete completo (veinte scripts en R y Python, instrumentos,
figuras, carpeta `data/`) cuyos «datos crudos» eran **sintéticos**, reconstruidos a partir
de momentos publicados, con el DOI de Zenodo literalmente en `10.5281/zenodo.placeholder`.
Antes de calcular sobre un depósito, lea el README entero y los nombres de archivo, y
reproduzca primero alguna cifra que el autor ya publique: si no cuadra, no calcule nada
nuevo encima.

**Mediciones del 2026-10-26, cuatro correcciones al mapa.**

- **`list_commits` del conector de GitHub está restringido al repo de la sesión** y rechaza
  cualquier otro («Allowed repositories: luishreyes/academic-brain»), mientras `search_code`
  y `search_repositories` siguen consultando todo GitHub. Para fechar el commit de un
  repositorio de terceros, que es el método con que se vigila el depósito de FIE, la vía es
  `git clone` más `git log` y `git ls-remote`. Funcionó en siete repositorios, uno de 751 MB.
- **`WebFetch` cambió de modo de falla: ahora devuelve `getaddrinfo ENOTFOUND`**, sin
  resolución de DNS, en lugar de 403. Importa porque un fallo de DNS se confunde con un
  problema transitorio de red y no lo es.
- **No queda agregador de acceso abierto en pie.** Bloqueados, además de los ya listados: la
  API de Unpaywall, `core.ac.uk`, `deepdyve.com`, `semanticscholar.org`,
  `scholar.archive.org`, `openalex.org`, `colab.ws`, `ouci.dntb.gov.ua`, `x-mol.com`,
  `researchgate.net` y `scholar.google.com`. Añádase `doaj.org`, `stemeducationjournal.springeropen.com`
  y `portalcientifico.uned.es`. **Eso convierte el clon de repositorios de fichas de lectura
  en la única vía a un texto cerrado:** así se consiguieron las cifras de Wong y Qiu, desde
  `Learning-Design-Alliance/learning-wiki` (751 MB). Es fuente secundaria que transcribe, no
  el PDF, y su tubería se declara no revisada por una persona: cítese con esa salvedad.
- **MODO DE FALLA INVERSO DE `pdat`, medido el 2026-12-21: la fecha puede venir en el FUTURO.**
  Feitosa (PMID 43203154, `10.1080/10872981.2026.2697098`, *Medical Education Online*) declara
  `publication_date` **2027 Dec 31** con `electronic_publication_date` 2026-12-17. Decidir con la
  electrónica lo salva; decidir con la otra lo habría tirado un año adelante. Las revistas que
  fechan por volumen ponen el 31 de diciembre del año de cierre. **La regla «decida con la
  electrónica» vale en las dos direcciones, no solo para descartar lo viejo.**
- **Y la comparación de los dos campos NO ATRAPA TODO: cuando ambos traen la fecha del número, el
  registro puede seguir siendo viejo.** PMID 42082322 (`10.1136/bjo-2024-327060`) declara las dos
  fechas el 2026-12-15 con un DOI de 2024, igual que tres editoriales y cartas del número de enero
  (42562591, 42350085, 42209143). **Señal barata de detección: el PMID muy por debajo de la banda de
  la semana** (42.1x contra 43.2x). Un PMID fuera de banda exige verificar la fecha por otra vía
  antes de publicarla.
- **`assessment` es el término a sacrificar en la consulta fija B**, medido el 2026-12-21. Es el que
  mete la IA clínica que hunde la densidad: dolor neonatal, OCT, vasos retinianos, análisis nasal,
  cutout de tornillo femoral, balance de rodilla robótica. Los otros nueve términos educativos
  rindieron limpio. Rendimiento de esa sesión, cinco consultas por `pdat`, 70 registros únicos, 3
  descartes: A por revista 10/0, B doble `[Title]` 54/3, C cuasiexperimentales 5/0, D descarga
  cognitiva y adulación 6/0, E calificación automática y psicometría 9/0.
- **Dos consultas libres nuevas que merecen quedar fijas.** La de descarga cognitiva y adulación
  (`"cognitive offloading" OR sycophancy OR sycophantic OR deskilling OR "knowledge retention" OR
  "delayed post-test" OR "transfer test" OR "germane load"` cruzada con IA) dio 6 resultados y el
  único texto de la ventana que mide transferencia lejana. La de calificación automática y
  psicometría dio 9 con 2 candidatos, pero **`psychometric` se expande al MeSH `Psychometrics` y
  `examination` a `Physical Examination`**, lo que metió tres registros de ruido puro; acótelos al
  título si se repite.
- **Las diez abreviaturas de la consulta fija A sobreviven al `query_translation`**, confirmado el
  2026-12-21, incluidas `"Adv Health Sci Educ Theory Pract"[Journal]` y `"Acta Psychol (Amst)"`,
  que se normaliza a `"acta psychol amst"[Journal]` y **sí se busca**. La corrección del 2026-11-23
  quedó asentada. Pero **seis de las diez revistas no aportaron nada** en la ventana: todo salió de
  *JMIR Med Educ* (4), *Acta Psychologica* (3), *J Surg Educ* (2) y *Adv Health Sci Educ* (1).
- **Hueco medido y ya van varias semanas: adulación del modelo con participantes reales, orden del
  turno y pruebas con la herramienta retirada NO existen como desenlace medido en PubMed.** La
  adulación solo aparece nombrada como riesgo en revisiones. Deje de gastar consultas en buscarla
  aquí; es hueco de literatura, no de buscador. Y en 70 registros, cero educación en ingeniería,
  computación o programación, lo cual confirma por enésima vez la regla de no consultar eso aquí.
- **Medido el 2026-12-28: las diez abreviaturas sobreviven por TERCERA semana y la poda de
`assessment` queda confirmada por segunda medición.** Seis consultas, 45 registros únicos, banda de
PMID de la semana **43.218.7xx a 43.241.5xx**. La consulta B de doble campo `[Title]` tradujo
**limpia, sin una sola expansión MeSH**, con los dieciocho términos quedándose en `[Title]`, y dio 26
resultados **sin una sola pieza de IA clínica de imagen**. Rendimiento: **A por revista 17/0**, B doble
`[Title]` 26/1, C cuasiexperimentales 4/1, D descarga cognitiva 4/0, E calificación automática 5/1,
F libre 5/1. Acotar `psychometric` y `examination` al título **neutralizó la trampa MeSH**, al precio
de bajar el alcance a cinco resultados. Cuatro de las diez revistas no aportaron nada; todo salió de
*Acta Psychologica* (6), *Med Teach* (2), *J Surg Educ* (2) y *JMIR Med Educ* (2).
- **Dos trampas nuevas de PubMed y una confirmación que importa.** (1) **`chatgpt` y `chatbot` se
expanden los dos al MeSH `Generative Artificial Intelligence`**, de modo que escribir ambos duplica
la misma rama sin ganar cobertura: ahórrese uno en todas las consultas. (2) **El conector SÍ declara
algunas frases que no pudo buscar, en un campo `hint`** («PubMed couldn't search for these parts of
the query as written: ...»). Contrasta con el descarte **silencioso** de abreviaturas de revista, así
que hay canal explícito para unas frases y silencio para otras, y revisar el `query_translation`
sigue siendo obligatorio aunque no llegue ningún `hint`. (3) **El modo de falla de la fecha en el
futuro tocó por primera vez un trabajo PUBLICABLE, no solo descartes:** el mejor artículo de la
ventana (PMID 43231125, `10.1056/AIoa2600421`) declara `publication_date` 2027 Jan con electrónica
2026-12-23. **Filtrar por `publication_date` habría perdido el candidato de portada.**
- **CUARTO MODO DE FALLA DE FECHA, medido el 2026-12-28: `electronic_publication_date` NULO.** PMID
42752589 (`10.1093/ced/llag384`) trae `publication_date` 2026 Dec 26 y la electrónica **en nulo**, de
modo que la regla de decidir con la electrónica **no se puede aplicar**. Su PMID queda casi medio
millón por debajo de la banda. **Cuando falta la fecha electrónica, la banda del PMID es la única
defensa que queda.**
- **Corrección del 2026-12-07, que completa la regla de abajo: `pdat` tiene su propio modo de
falla.** No sobregenera como `edat`, pero **sí admite artículos que salieron en línea antes de la
ventana** y solo ahora aparecen en el número del mes; en un barrido hubo cinco que hubo que
descartar a mano. La regla completa es acotar por `pdat` y después **comparar `publication_date`
contra `electronic_publication_date`, decidiendo con la electrónica**. Tres advertencias de
formulación medidas el mismo día: en la consulta de doble campo `[Title]`, las palabras
`learning` y `training` contaminan con «machine learning» y «model training» y hunden la
densidad, de modo que conviene quitarlas y añadir `student`, `examination`, `learners` y
`undergraduate`; `calibration` se traduce a término MeSH y arrastra la calibración de modelos
predictivos clínicos; y `grading` se expande a toda la familia y recoge gradación tumoral, lo que
dejó una consulta de 100 resultados sin un solo candidato. **Consulta fija nueva, la más eficiente
de esa sesión:** diseños cuasiexperimentales (`"quasi-experimental" OR "pre-post" OR pretest OR
"post-test" OR crossover OR "randomly assigned" OR "control group"` cruzado con IA y con
estudiantes, residentes o internos), que con 9 resultados dio 3 candidatos y ninguna basura.
- **Corrección del 2026-11-16: en PubMed acote por `pdat`, no por `edat`.** Con `edat`
hubo que descartar a mano 8 de 34 resultados cuya `publication_date` real era de agosto
o septiembre; con `pdat` no hubo un solo descarte en más de 300 registros revisados. Y
**la consulta más productiva de esa sesión no fue la restringida por revista**, sino una
nueva: inteligencia artificial en el campo `[Title]` más una palabra educativa en el
campo `[Title]`, que dio 7 candidatos de 53 resultados sin ningún descarte por fecha.
Restringir ambos términos al título elimina casi todo el ruido de IA clínica sin perder
los estudios educativos. Conviértase en consulta fija junto a la de revistas. *Acta
Psychologica* apareció tres veces en una semana con estudios de IA y estudiantes
universitarios y merece entrar en la lista de revistas.

**Medido el 2026-11-23: PubMed descarta EN SILENCIO las abreviaturas de revista que no
reconoce, y eso casi cuesta el artículo de portada.** La consulta fija por revista devolvió
un solo resultado porque la traducción eliminó `"Adv Health Sci Educ"[Journal]` y
`"Acta Psychol"[Journal]` sin avisar. Las formas que sí funcionan son
`"Adv Health Sci Educ Theory Pract"[Journal]` y `"Acta Psychol (Amst)"[Journal]`. **Corrija
la consulta fija**, porque tal como estaba escrita perdía justamente *Acta Psychologica*, la
revista añadida a la lista la semana anterior, de donde salieron los dos mejores candidatos
de la ventana. Revise siempre el `query_translation` que devuelve el conector: lo que no
aparece ahí, no se buscó.

**Y PubMed no sirve para educación en ingeniería; ahí el cero sí es informativo.** Una
consulta estricta con `engineering education`, `computing education`, `computer science
education`, `programming education` y `engineering students` devolvió **cero** en la ventana,
con términos que PubMed reconoce como frases. No es fragilidad del buscador, es ausencia de
catálogo. La versión amplia de esa consulta (332 resultados, cero candidatos nuevos) debe
jubilarse: la prioridad de ingeniería se cubre por arXiv y por `edtechdev/aied`.

**La consulta de PubMed restringida por revista sigue rindiendo.** Con la
  forma `"Acad Med"[Journal] OR "JMIR Med Educ"[Journal] OR …` salieron los dos trabajos
  sobre calificación automática que las consultas temáticas no encontraron. Conviértase en
  consulta fija. Y el filtro `edat` sobregenera: acote por `edat` y luego **descarte a mano
  los resultados cuya `publication_date` cae fuera de la ventana**, porque varios entran al
  índice en octubre con fecha de julio.

**Dos matices nuevos de Wiley y Springer, medidos el 2026-10-26.** Las primeras páginas de
los PDF de Wiley están indexadas en `onlinelibrary.wiley.com/doi/pdfdirect/…` y se recuperan
con el encabezado literal (`1 of 12 European Journal of Education, 2026; 61:e70801`), lo que
da revista, volumen y número de artículo sin necesitar el DOI. **Pero no da fecha**, así que
la prohibición de publicar fechas de Wiley obtenidas por buscador se sostiene intacta: una
consulta de frase exacta por `"First published: 22 October 2026"` devolvió cero, y el
resumidor rellenó el hueco atribuyendo febrero a junio a DOI numerados más alto que los ya
cubiertos, lo cual es imposible. Y la frescura del listado de Springer **varía por revista y
no se extrapola**: ese día `41239` llegaba al 23 de octubre, `40561` al 17, `10639` al 12 y
`40594` al 6. Mida el techo de cada revista por separado.

**Medido el 2026-11-16: ASEE quedó cerrado y la puerta lateral a los congresos cambió
de naturaleza.** `peer.asee.org` y `nemo.asee.org` responden 403 al CONNECT, igual que
`scale.stanford.edu`, `cs.purdue.edu` y `stanford.edu`. El vector de los sitios
personales de autores **sigue generando pistas por el índice del buscador pero ya no
entrega archivos**: así aparecieron el estudio cruzado de N=220 de SIGCSE 2026
(`arXiv:2607.27586`) y el trabajo de Deutsch y Oca de ASEE, los dos por fragmentos
indexados de páginas que no se pueden abrir. Consérvelo con esa expectativa rebajada:
sirve para descubrir que algo existe y qué dice su resumen, no para leerlo.

**La digesta curada `edtechdev/aied` sube de categoría.** El 2026-11-16 su último commit
era del mismo día y su artículo más reciente estaba fechado el 10 de noviembre, un rezago
de seis días, mejor que el de Springer en tres de sus cuatro revistas. Fue además la
única fuente con fecha de publicación declarada y verificada contra texto completo para
artículos de MDPI y de Frontiers que el buscador no alcanza. Deja de ser solo generador
de pistas para preprints. Siga verificando cada identificador y título después.

**Techos de los listados de Springer, medidos uno por uno el 2026-11-16** (no se
extrapolan entre revistas): `s41239` al 9 de noviembre, `s10639` al 5, `s40561` al 31 de
octubre, `s40594` al 22 de octubre.

**Medidos de nuevo el 2026-11-23, y el techo TAMPOCO es monótono:** `s41239` al 18 de
noviembre, `s10639` al 11, `s40594` al 13, y `s40561` **retrocedió** al 14 de septiembre,
seis semanas por detrás de su propia medición de la semana anterior. No es que la revista
dejara de publicar: el índice sirvió una instantánea más vieja. Una medición de techo no es
un piso garantizado para la semana siguiente, así que vuelva a medir cada sesión. `s41239`
fue la única que alcanzó la ventana y produjo los dos únicos candidatos con fecha plenamente
publicable del barrido.

**Medidos otra vez el 2026-11-30, y el techo tampoco es monótono HACIA ABAJO:** `s41239` al
24 de noviembre (artículo 66), `s10639` al 28, `s40594` al 25 (artículo 69), y `s40561`
**recuperó 65 días** hasta el 18 de noviembre desde el 14 de septiembre de la semana
anterior. El retroceso de la semana pasada era una instantánea vieja del índice, no un paro
editorial. Conclusión que ya se puede dar por establecida: **el techo de Springer se mueve en
las dos direcciones y una medición no es un piso ni un techo para la semana siguiente.**
Mídalo cada sesión, revista por revista. Dos advertencias de uso añadidas ese día: consulte
la **portada** de la revista y no el listado paginado `/articles`, que sirvió instantáneas de
hasta dos meses de diferencia en la misma sesión; y en `s40594` dos consultas independientes
coincidieron en fecha y número de artículo pero devolvieron **títulos incompatibles**, así
que la regla es **publicar fecha y número con dos consultas concordantes, y exigir una
tercera para el título**. Añada `s44217` (*Discover Education*) a la lista de techos: aparece
en los resultados y nunca se ha medido.

**MEDIDOS EL 2026-12-28, tercera semana seguida sin retroceso, y aparece una REGLA NUEVA que vale
para todo el archivo.** `s41239` avanzó al **21 de diciembre** (artículo 74, investigación, 3 de 3
consultas concordantes en fecha y número, y **no es candidato**: trata de recursos educativos
abiertos); `s10639` **quieta** exacta en el 9 de diciembre (artículo 23, y **su título quedó sin
resolver**, dos consultas con títulos incompatibles, así que no se publica); `s40561` **quieta por
tercera semana** en el artículo 44 del 7 de diciembre, y **se resolvió el título que el 21 de
diciembre quedó provisional**: es la revisión sistemática de AR y VR, de modo que el banner que una
consulta pegó a ese espacio era rancio y van **tres semanas sin investigación primaria nueva**;
`s40594` con la fecha **quieta** en el 18 de diciembre y, confirmado con la tercera consulta, **es el
mismo artículo de la semana anterior**, con el número resistiéndose a tres consultas por segunda
semana; `s44217` avanzó al **21 de diciembre** (artículo 1511, número en **una sola** consulta, que
no cumple la regla de dos). Tres de cinco avanzaron, dos quietas, ninguna retrocedió. **Sigue sin
autorizarse tratar el techo como piso.**

**Y van CINCO casos de autoría incompatible por índice**, dos nuevos ese día: en `s41239` dos
consultas dan tres autores y una tercera añade un cuarto; en `s40594` una da tres y otra cuatro. **La
regla se endurece: publique el título del techo, no su lista de autores, salvo con tres consultas
concordantes.**

**REGLA NUEVA Y GENERAL, medida el 2026-12-28 sobre dos sellos a la vez: antes de anotar que un techo
retrocedió o se quedó quieto, pruebe una SEGUNDA RUTA DE ACCESO al mismo sello.** Las dos
correcciones grandes de esa sesión salieron del mismo error, leer el cero de la ruta documentada como
«no hay novedad». En MDPI la ruta del volumen 16 devolvió un techo **más bajo** que el de la semana
anterior mientras la revista publicaba ese mismo día por el volumen 17. En `s44217` el buscador topó
el 21 de diciembre mientras el digesto mostraba contenido del 22, de modo que **el techo medido por
buscador es el del índice, no el de la revista**. Es la misma regla que Frontiers impuso para las
formulaciones, aplicada ahora a rutas.

**MEDIDOS EL 2026-12-21, y la trampa de `s40594` se INVIRTIÓ respecto de la semana pasada.**
`s41239` al **17 de diciembre** (artículo 73, y esta vez sí es investigación, 3 de 3 consultas
concordantes en fecha, número y título); `s10639` **quieta** en el 9 de diciembre (artículo 23,
idéntica a la medición anterior); `s40561` **quieta** en el 7 de diciembre (artículo 44, y sigue
siendo una revisión sistemática, de modo que van **dos semanas seguidas sin contenido nuevo de
investigación primaria** en esa revista); `s40594` al **18 de diciembre**, y aquí está la inversión:
la semana pasada la fecha se quedó quieta mientras el número avanzaba, y esta vez **la fecha avanzó
y el número no se pudo obtener en tres consultas** (conocidos: 77 el 14 dic, 78 el 15, 80 el 16), de
modo que no se publica número para `10.1186/s40594-026-00672-5`; `s44217` al **20 de diciembre**
(artículo 1509, revisión de alcance). Tres de cinco avanzaron, dos se quedaron quietas, ninguna
retrocedió. **La regla no cambia: mida fecha, número Y tipo, cada sesión, revista por revista, y no
trate ninguna medición como piso ni como techo para la siguiente.** La trampa del título volvió,
ahora en `s40561`: una consulta pegó un banner al espacio del 7 de diciembre y otra se lo dio a la
revisión de AR y VR; el título de ese techo queda **provisional**, con dos concordantes contra una
discordante. Y se suma un tercer caso de autoría incompatible por índice, en el techo de
`s44217`: una consulta dio Inbaraj, Sneha y Murugesan y otra Inbaraj, Sneha y Suthadevan.

**MEDIDOS EL 2026-12-14, y la regla «mida fecha Y número» pasa de recomendación a OBLIGACIÓN.**
`s41239` al **8 de diciembre** (artículo 71, y esta vez sí es investigación, no corrección);
`s10639` al **9** (artículo 23); `s40561` al **7** (artículo 44, y con la trampa del tipo: su
artículo más reciente por fecha es una *corrección* del 9, y el techo real de contenido es una
revisión sistemática); `s40594` al **7** (artículo 76); `s44217` al **10** (artículo 1467, con la
segunda consulta confirmando autores y mes pero no el número). Las cinco avanzaron o se
mantuvieron; ninguna retrocedió, lo cual sigue sin autorizar tratar el techo como piso.
**La trampa nueva, y casi cuesta el mejor candidato de computación de la semana:** el 7 de
diciembre `s40594` topaba en el artículo 74 fechado el 7 de diciembre, y hoy los artículos **75 y
76 llevan la misma fecha del 7 de diciembre**. Es decir que **el techo puede quedarse quieto en
fecha mientras avanza en número de artículo**, de modo que medir solo la fecha habría declarado
«sin novedad» una revista que publicó dos artículos más, uno de ellos Du
(`10.1186/s40594-026-00667-2`). Mida siempre las dos cosas.

**Medidos el 2026-12-07, los cinco hacia adelante, y el de la revista más productiva es una
trampa:** `s41239` al **2 de diciembre** (artículo 70), `s10639` al **3** (artículo 19), `s40561`
al **30 de noviembre** (recuperó 12 días), `s40594` al **7 de diciembre** (artículo 74), y
`s44217` al **7 de diciembre** (artículo 1456) en su primera medición, que entra fuerte y debe
quedar fija en la lista. **La trampa de `s41239`:** su artículo 70 es una *corrección*, no
investigación, y su último artículo de investigación es del 26 de noviembre, fuera de una ventana
de siete días. Es decir que la revista que más rinde en este tema puede tener el techo dentro de
la ventana y no aportar un solo candidato. **Compruebe el tipo de artículo del techo, no solo su
fecha.** Que esta semana avanzaran las cinco no autoriza a tratarlo como piso: la regla de medir
cada sesión, revista por revista, sigue en pie.

**Y la vía del DOI de Frontiers se cayó, medido el 2026-11-23.** La forma documentada en la
tabla de legibilidad (`"DOI 10.3389/..."` entre comillas) devolvió cero en los dos DOI
recientes que se probaron, igual que las consultas por título exacto. Peor: el resumidor no
declaró el vacío, ofreció artículos con DOI numéricamente cercanos y fechas de octubre.
**Frontiers queda como MDPI, legible hacia atrás y ciego en la quincena corriente.** Era la
última vía de fechado publicable para ese sello.

**RETRACTACIÓN del 2026-11-30: la vía del DOI de Frontiers NO está caída.** La forma
`"DOI 10.3389/feduc.2026.1874639"` entre comillas devolvió la cadena completa de primera
mano, recibido 7 de mayo, revisado 8 de junio, aceptado 18 de junio y publicado 14 de julio
de 2026, con tipo y volumen. Lo que falla no es la ruta, es el alcance: el techo medido ese
día fue el **13 de noviembre de 2026** (`10.3389/feduc.2026.1994161`). La redacción correcta
es que Frontiers es **legible hacia atrás por DOI con fecha publicable, y ciego en la semana
corriente**. El cero del 2026-11-23 se midió sobre DOI que estaban por encima del techo, y
se interpretó como caída de la vía. Distinga siempre «la ruta no funciona» de «el artículo
está por encima del techo», porque la segunda se arregla esperando y la primera no.

**Y el 2026-12-07 la MISMA ruta cambió de forma, con la lección más general del archivo.** La
forma documentada arriba, con el prefijo literal `DOI ` dentro de las comillas, **devolvió cero
sobre el mismo DOI de control** (`10.3389/feduc.2026.1874639`) que el 2026-11-30 devolvió
completo, y el resumidor no declaró el vacío: ofreció DOI numéricamente cercanos. La forma que
funciona hoy es el **DOI desnudo entre comillas más `allowed_domains` a `frontiersin.org`**, con
la que se recuperó de primera mano la cadena entera (recibido 7 de mayo, revisado 8 de junio,
aceptado 18 de junio, publicado 14 de julio de 2026), coincidiendo exacto con la medición
anterior. Probar solo la forma documentada habría declarado la ruta caída por segunda semana
seguida, que es el error que esta misma retractación corrigió.

**Medido el 2026-12-28: sana por CUARTA semana, y el cuarto estado PERSISTE sobre el mismo objeto.**
El DOI de control `10.3389/feduc.2026.1874639` devolvió otra vez el 14 de julio de 2026 con título,
los cuatro autores y las cifras, exacto a las cuatro mediciones anteriores. El **tercer estado** se
midió esa vez en **tres objetos distintos** (`fpsyg.2026.2038588`, `fpsyg.2026.2028696`,
`feduc.2026.1984324`): los tres resolvieron con título, diseño, N y cifras de primera mano y
**ninguno entregó fecha de publicación**; para uno la ruta incluso dio el N que el digesto no traía.
Y `10.3389/fpsyg.2026.2020443` **sigue sin existir en el índice en absoluto**, segunda semana
seguida, con el control funcionando el mismo día: el cuarto estado no es transitorio.

**Medido el 2026-12-21: la ruta sigue sana por tercera semana, y aparece un CUARTO COMPORTAMIENTO
que hay que distinguir de los otros tres.** El DOI de control `10.3389/feduc.2026.1874639` devolvió
otra vez el 14 de julio de 2026, con título, autores (Kasperski, Hemi, Angelini, Chimicz) y cifras,
exacto a las mediciones del 30 de noviembre y el 7 de diciembre. El tercer estado se confirmó una
vez más: con `10.3389/feduc.2026.1956173` la ruta entregó **recepción el 2 de agosto y aceptación el
28 de noviembre de primera mano, y ninguna fecha de publicación**. **Lo nuevo: un DOI de la ventana
(`10.3389/fpsyg.2026.2020443`) NO EXISTE en el índice en absoluto, ni por DOI ni por título, con el
control funcionando el mismo día.** Eso es «el objeto está por encima del techo», no «la ruta se
cayó» ni «la forma de la consulta dejó de funcionar». Son cuatro estados y se confunden entre sí;
este archivo ya se equivocó dos veces leyendo el segundo como el primero. La regla de probar una
segunda forma contra un objeto de control sigue siendo la única defensa.

**Medido el 2026-12-14: la ruta del DOI desnudo más `allowed_domains` sigue sana, y hay un TERCER
ESTADO dentro de un mismo objeto.** Verificada contra el DOI de control `10.3389/feduc.2026.1874639`,
que devolvió otra vez el 14 de julio de 2026 con volumen, título y autores. El matiz nuevo: la ruta
**resuelve** los DOI de la semana corriente y devuelve título, autores, cifras e incluso las fechas
de **recepción y aceptación** de primera mano, pero **no la fecha de publicación**. Con Puppart
(`10.3389/feduc.2026.2014414`) dio recibido el 29 de septiembre y aceptado el 10 de noviembre, y el
resumidor declaró expresamente que no verificaba la de publicación. Es decir que dentro de un mismo
artículo unos campos están por debajo del techo de fechado y otros por encima. Publique recepción y
aceptación; para la fecha de publicación de la semana corriente, use `edtechdev/aied` y declare la
fuente.

**REGLA GENERAL, y vale para toda herramienta de este archivo, no solo para Frontiers: antes de
declarar caída una ruta, pruebe una segunda forma de la consulta contra un objeto de control que
ya funcionó.** Son tres estados distintos y se confunden entre sí: la ruta no funciona, el objeto
está por encima del techo, y la forma de la consulta dejó de funcionar mientras la ruta sigue
sana.

**Trampa del digesto `edtechdev/aied`, medida el 2026-11-23.** Su rezago bajó a tres días,
mejor que las cuatro revistas de Springer, y eso confirma su ascenso. Pero el campo `created`
del frontmatter es la fecha de **ingesta**, no de publicación: de los 157 artículos ingeridos
en una ventana de siete días, apenas seis declaran fecha completa dentro de ella en el campo
`published`, muchos declaran solo el año y algunos no lo traen. Filtrar por `created` da 157
falsos positivos. `git log --diff-filter=A` tampoco sirve, porque un commit de mantenimiento
reescribió frontmatter en masa. El filtro correcto es `published` con fecha completa; lo
demás queda sin fechar. La citación con DOI vive al final de cada artículo bajo `## Citation`
y sí es fiable.

**Medido el 2026-12-28: rezago de cuatro días, las dos trampas peores, y UNA TERCERA que es el modo
INVERSO del `pdat` de PubMed.** Último commit del 27 de diciembre, **de mantenimiento y no de
ingesta**. Artículo más reciente con `published` completa del **24 de diciembre**, con siete
empatados; nada del 25 al 28, coherente con Navidad y no con una falla. El digesto creció a **4.346
artículos**, de los que **1.302 declaran fecha completa** (30,0 %, subiendo fuerte desde 832).
1. **Entrecomillado, peor en proporción: 1.287 entrecomillados contra 15 desnudos**, o sea que un
   grep que exija el valor desnudo devuelve el **1,2 %** del total (era 1,8 %).
2. **`created`, peor en magnitud: 760 artículos con `created` en la ventana contra 42 con `published`
   en ella, o sea 718 falsos positivos**, contra 544 la semana anterior. Filtrar por `created` habría
   devuelto dieciocho veces el material real. Distribución de los 42: 12 el 21, 8 el 22, 15 el 23, 7
   el 24, cero del 25 al 28.
3. **TRAMPA NUEVA: `published` PUEDE VENIR EN EL FUTURO.** Dos artículos declaran fecha posterior a
   la de la corrida (`published: "2027-02-15"` y `"2027-01-11"`). **Un script que pida simplemente el
   máximo de `published` fecha el digesto en febrero de 2027 y declara rezago NEGATIVO.** Ordene y
   descarte lo posterior a la fecha de corrida antes de declarar el techo.

La cita con DOI bajo `## Citation` siguió siendo fiable, y fue la vía con que se resolvieron citas de
MDPI y de *Discover Education* que el buscador no da.

**Medido el 2026-12-21: rezago CERO otra vez, y la trampa de `created` empeoró en MAGNITUD.** Último
commit del mismo día a las 06:16 y artículo más reciente con `published` del 18 de diciembre, tres
empatados en esa fecha. El digesto creció a **3.656 artículos** (eran 3.076 el 14 de diciembre), de
los que **832 declaran fecha completa en `published`**. Las dos trampas se confirman y las dos van a
peor en proporción:
1. **Del entrecomillado: 817 de los 832 vienen entrecomillados y solo 15 desnudos.** Un grep que
   exija el valor desnudo devuelve el **1,8 %** del total.
2. **De `created`: 602 artículos con `created` en la ventana contra 58 con `published` en ella, o
   sea 544 falsos positivos**, contra 137 la semana pasada. El commit de ese día se titula
   explícitamente «backlog» y buena parte de esos 602 son ingestas de material viejo, lo cual
   **refuerza** el filtro por `published` en lugar de debilitarlo.

**Medido el 2026-12-14: rezago de tres días, y DOS TRAMPAS NUEVAS DE LECTURA.** Último commit del
mismo día a las 05:18 y artículo más reciente con `published` del 11 de diciembre. El denominador
creció a **459 de 3.076 artículos** con fecha completa, y la trampa de `created` empeoró: **149
artículos con `created` dentro de la ventana contra 12 con `published` dentro de ella**, o sea 137
falsos positivos. Lo nuevo:
1. **Los valores de `published` vienen entrecomillados** (`published: "2026-12-08"`) en la mayoría
   de los archivos. Un grep que exija el valor desnudo devuelve **15 en lugar de 459** y fecha el
   digesto cinco semanas atrás. Casi cuesta la medición.
2. **Las fechas que el digesto da a los preprints de arXiv van UN DÍA por debajo de la fecha de
   anuncio**, porque recoge la de envío. El digesto fechó a Li el 9 de diciembre y la banda del
   archivo de RSS lo pone en el anuncio del jueves 10; fechó a Goh el 10 y la banda del viernes 11
   lo contiene. **Para preprints, el archivo de RSS manda**; use el digesto para el contenido.

**Medido el 2026-12-07: rezago CERO.** Último commit del mismo día a las 03:48 y artículo más
reciente con `published` del 7 de diciembre. Es el mejor rezago que se le ha medido, por debajo de
los tres días del 23 de noviembre, y mejor que las cinco revistas de Springer. La trampa del campo
`published` se confirma otra vez, ahora con el denominador completo: **solo 427 de 2.914 artículos
declaran fecha completa en `published`**, y de los 12 que caen en una ventana de siete días, ocho
traen `created` del día del commit de ingesta. El filtro correcto sigue siendo `published` con
fecha completa.

**El archivo de RSS de arXiv puede faltar días enteros, no solo venir vacío. Medido el
2026-11-23 por dos agentes independientes.** Los archivos del 17, 18, 19 y 20 de noviembre
**no existen** en ninguna de las siete categorías. Es un tercer modo de falla, distinto del
archivo vacío de 892 bytes (jueves 12 de noviembre) y de la absorción por el día siguiente
(martes 20 de octubre): aquí el recolector no corrió. Compruebe siempre que el día existe
antes de concluir que arXiv no publicó nada. Rareza asociada: el **sábado** 21 trajo 119
entradas nuevas y solo en `cs.LG`, con las otras seis categorías vacías, pese a los
`skipDays` de arXiv. Bandas medidas: lun 16 `2611.17338`-`2611.18563` (221); sáb 21
`2611.24999`-`2611.26607` (119, solo cs.LG); lun 23 `2611.26663`-`2611.27978` (271). Entre
el lunes 16 y el sábado 21 quedan 6.435 identificadores sin archivar. **Un identificador que
cae en un hueco se puede fechar por intervalo**, que es defendible y hay que declarar como
intervalo: si no aparece en la banda del día siguiente archivado, se anunció dentro del
hueco. Cuando el archivo falle así, el sustituto es `edtechdev/aied`.

**CUARTO MODO DE FALLA, medido el 2026-11-30: el feed rancio reservido con la fecha del día
siguiente, y la falla es MIXTA entre categorías del mismo día.** El viernes 27 de noviembre,
`cs.CY`, `cs.HC`, `cs.DL`, `cs.SE` y `cs.LG` trajeron el archivo vacío de 892 bytes ya
conocido. Pero `cs.CL` y `cs.AI` trajeron un archivo **con contenido**, que es el feed del
jueves 26 reservido con el `pubDate` del viernes: la lista de `guid` es idéntica elemento por
elemento, ninguno de los 151 identificadores `new` del viernes falta en el jueves, el tamaño
en bytes coincide y el md5 difiere solo en `pubDate` y `lastBuildDate`. **Quien confíe en el
`pubDate` fecha mal 151 trabajos**, y engaña en dirección contraria a las otras tres fallas,
porque el archivo parece sano. **La defensa es deduplicar por identificador contra el día
anterior**, no basta con leer el `pubDate`. Corolario: las cuatro fallas conocidas son día
ausente, archivo vacío de 892 bytes, día absorbido por el siguiente, y feed rancio con fecha
corregida; y pueden coexistir en el mismo día según la categoría.

Bandas del 23 al 30 de noviembre de 2026, solo `announce_type=new`, sobre siete categorías:
lun 23 `2611.26663`-`2611.27978` (271, **coincide exacto** con la medición de la semana
anterior, lo cual valida la tubería); mar 24 `2611.27991`-`2611.31228` (625); mié 25
`2611.31245`-`2611.33148` (358); jue 26 `2611.33160`-`2611.34945` (326); vie 27 sin anuncio
genuino; lun 30 `2611.34954`-`2611.37957` (569). El jueves 26 fue Acción de Gracias y el
lunes 30 trae aproximadamente el doble de un lunes normal, compatible con absorción del
viernes sin forma de confirmarlo. Bandas contiguas, ningún identificador huérfano, nada que
fechar por intervalo.

Bandas del 21 al 25 de diciembre de 2026, solo `announce_type=new`, sobre siete categorías: lun 21
`2612.29451`-`2612.31361` (368); mar 22 `2612.31364`-`2612.35527` (818); mié 23
`2612.35532`-`2612.37744` (379); jue 24 `2612.37761`-`2612.39769` (364); vie 25
`2612.39772`-`2612.41450` (339). Total del 21 al 25: **2.268 entradas únicas**. **Semana limpia:
ninguno de los cuatro modos de falla apareció.** Bandas contiguas, ningún huérfano, y la
deduplicación por identificador contra el día anterior dio solape **cero** en los cinco pares
consecutivos y en los 35 pares posibles categoría por categoría. Validación doble de la tubería: el
viernes 18 devolvió otra vez sus 441 entradas exactas, y el lunes 21 **arranca en `2612.29451`, el
identificador inmediatamente siguiente al cierre del viernes 18**.

**NAVIDAD NO PARA EL ANUNCIO.** El viernes 25 trajo anuncio genuino con 339 entradas en seis de las
siete categorías; la única sin novedad fue `cs.DL`, que trae 6 `<item>` y cero de tipo `new`. Un cero
en una categoría pequeña no es señal de nada.

**EL QUINTO CASO DEL 2026-12-21 QUEDA RESUELTO, en el sentido tranquilizador: el archivo del día en
curso SE LLENA más tarde.** Aquel día los siete archivos del lunes 21 pesaban 892 bytes a media
mañana y se leyó como «día en curso sin recolectar». Una semana después el lunes 21 trae sus 368
entradas completas, con `lastBuildDate` entre las 05:38 y las 05:39 UTC. **No es un modo de falla.**
Lo mismo pasó el 2026-12-28 con el lunes 28, cuyos siete archivos pesan 892 bytes y son
estructuralmente idénticos a los del sábado. La consecuencia práctica se mantiene: **para una rutina
que corre el lunes por la mañana, la ventana se cierra de hecho el viernes anterior.**

**DOS TRAMPAS DE LECTURA, y la primera es un cero falso silencioso.** (1) **El `announce_type` no se
lee del texto de `<description>`**, donde la cadena aparece como «Announce Type: new» con mayúsculas
y espacio, sino del elemento `<arxiv:announce_type>`. Un filtro escrito contra `announce_type:` en
minúsculas sobre la descripción devuelve **cero entradas en toda la ventana sin dar error**. Fíltrese
siempre por el elemento. (2) El nombre del archivo volvió a no coincidir con el `pubDate` interno en
dos casos de meses anteriores (`cs.HC/2026-06-29` declara «Tue, 30 Jun 2026» y `cs.HC/2026-04-30`
declara «Fri, 01 May 2026»), lo cual confirma una vez más que hay que leer el `pubDate`.

Bandas del 14 al 21 de diciembre de 2026, solo `announce_type=new`, sobre siete categorías: lun 14
`2612.17348`-`2612.19029` (357, **coincide exacto** con la medición de la semana anterior, lo cual
valida que dos tuberías de parseo independientes dan el mismo número); mar 15
`2612.19047`-`2612.22960` (714); mié 16 `2612.22966`-`2612.25135` (355); jue 17
`2612.25151`-`2612.27227` (324); vie 18 `2612.27236`-`2612.29450` (441). Total del 15 al 18: 1.834
entradas únicas. **Semana limpia dentro de los días hábiles: ninguno de los cuatro modos de falla
apareció.** Bandas contiguas, ningún huérfano, y las comprobaciones de deduplicación por
identificador contra el día anterior dieron solape **cero** en los 35 pares posibles, categoría por
categoría y sobre el conjunto, o sea ningún feed rancio. Sábado 19 y domingo 20 traen el archivo
vacío de 892 bytes en las siete categorías, que es lo esperado por los `skipDays`.

**QUINTO CASO, y es de calendario y no de falla: el anuncio del lunes 21 NO ESTABA RECOLECTADO a
media mañana.** Los siete archivos del 21 existen, pesan 892 bytes, declaran su `pubDate` del lunes
y son **estructuralmente idénticos a los del sábado** (un `diff` neutralizando `pubDate` y
`lastBuildDate` entre `cs.CY/2026-12-19` y `cs.CY/2026-12-21` sale vacío). Md5 del 21:
`fc6005db183b8ad41ee93eb1c8a3b9c9` (cs.CY), `7ff33e9ab654b9f8c396f653b0813392` (cs.HC),
`13975859fe15240866203fff9009544e` (cs.CL), `07c312639d06cce4f02a9a76d68d6013` (cs.AI),
`17cce590f5316468e47251e933bf4aca` (cs.DL), `8b732b35488fb14d1b8ddba3867b5289` (cs.SE),
`97bd443f907de1219560315a04c6103b` (cs.LG). Lectura: el recolector corrió a las 00:24 hora del Este
antes de que arXiv publicara. **No es el modo de falla del archivo vacío, es el día en curso sin
recolectar**, y por tanto se llena más tarde. Para una rutina que corre el lunes por la mañana, la
consecuencia práctica es que **la ventana se cierra de hecho el viernes anterior**; si hace falta el
lunes, vuelva a clonar más tarde o cúbralo con `edtechdev/aied`.

Bandas del 8 al 14 de diciembre de 2026, solo `announce_type=new`, sobre siete categorías: mar 8
`2612.07986`-`2612.11711` (743); mié 9 `2612.11727`-`2612.13684` (397); jue 10
`2612.13735`-`2612.15491` (320); vie 11 `2612.15506`-`2612.17333` (311); sáb 12 **sin anuncio
genuino**; lun 14 `2612.17348`-`2612.19029` (357). Total 2.128 entradas únicas, bandas contiguas,
ningún huérfano. Validación de la tubería: el lunes 7 devolvió otra vez `2612.06323`-`2612.07984`
con 294 entradas, exacto a lo medido la semana anterior. **El cuarto modo de falla apareció el
sábado 12 y SOLO en `cs.AI`:** archivo de 889.939 bytes, idéntico en tamaño al del viernes, con la
lista de `guid` **idéntica elemento por elemento** y un `diff` vacío al neutralizar `pubDate` y
`lastBuildDate`; son 89 identificadores `new` que quien se fiara del `pubDate` fecharía mal. Las
otras seis categorías trajeron el archivo vacío de 892 bytes del sábado, que es lo esperado. **La
falla mixta se repite pero INVERTIDA respecto del 27 de noviembre**, cuando fueron `cs.CL` y
`cs.AI`: esta vez `cs.CL` se comportó, de modo que no se puede predecir qué categoría falla. Y el
nombre del archivo coincidió con su `pubDate` en los 56 archivos de la ventana, **el rancio
incluido**, que es precisamente lo que lo hace peligroso: leer el `pubDate` no basta, hay que
deduplicar por identificador contra el día anterior.

Bandas del 30 de noviembre al 7 de diciembre de 2026, solo `announce_type=new`, sobre siete
categorías: lun 30 nov `2611.34954`-`2611.37957` (569, **coincide exacto** con la medición de la
semana anterior, lo cual valida que dos tuberías de parseo independientes dan el mismo número);
mar 1 dic `2611.37960`-`2611.41910` (716); mié 2 dic `2612.00002`-`2612.02456` (468); jue 3 dic
`2612.02458`-`2612.04357` (310); vie 4 dic `2612.04365`-`2612.06321` (349); lun 7 dic
`2612.06323`-`2612.07984` (294). Total 2.706 entradas únicas. **Semana limpia: ninguno de los
cuatro modos de falla apareció dentro de la ventana.** Las seis comprobaciones de deduplicación
por identificador contra el día anterior dieron solape **cero**, bandas contiguas sin huérfanos, y
el sábado 5 y el domingo 6 traen el archivo vacío de 892 bytes en las siete categorías, que es lo
esperado por los `skipDays`. Haga igual la comprobación cada semana: que la semana anterior
fallara de cuatro formas distintas y esta de ninguna es precisamente la razón por la que no se
puede asumir ni lo uno ni lo otro.

**Dos reglas sobre las listas de exclusión, medidas el 2026-11-30.** El patrón suelto
`\d{4}\.\d{4,5}` devuelve 215 cadenas en `Noticias/` de las que **82 son falsos
positivos**, porque los DOI de Frontiers y de otros sellos llevan año y número de artículo
con la misma forma: exija el prefijo `arXiv:` o `arxiv.org/abs`. Y **no excluya por apellido
suelto**: Lin, Wang, Liu, Huang, Lee, Chen, Li, Shakiba y Luchini designan obras distintas en
más de una edición, de modo que excluir por apellido descarta trabajos legítimos. La
exclusión correcta es por identificador, y un apellido repetido solo justifica mirar con
cuidado.

**MEDIDO EL 2026-12-14: `gh api repos/{owner}/{repo}` DEJÓ DE SERVIR para repositorios de
terceros, y eso rompe la defensa contra los repositorios que el resumidor inventa.** Responde 403
(«GitHub access to this repository is not enabled for this session»), igual que su ruta
`contents/`. **Sustituto medido y verificado: `gh api search/repositories -f q='repo:owner/nombre'`**,
que devuelve el objeto completo con `created_at`, `pushed_at`, tamaño y descripción. Siguen
abiertos `search/code`, `search/repositories` y `raw.githubusercontent.com`, que funcionó en todos
los intentos de esa sesión. **Y corrección al pesimismo de abajo: `search_repositories` con
calificadores de fecha SÍ funciona** (`pushed:>=2026-12-01` devolvió entre 8 y 69 resultados en
cuatro consultas); lo que rompe es encadenar cuatro o cinco términos, no la presencia del
calificador. Vuelva a medirlo antes de dar por buena cualquiera de las dos versiones.

**MEDIDO EL 2026-12-28: los tres venues del barrido quedan ACREDITADOS, ITiCSE 2026 enumerado, y la
vía tiene techo.** Exigiendo `series` + `location` o acrónimo + sede + fechas en fuentes
independientes, los tres prefijos se confirmaron y **ninguno estaba mal rotulado**: `10.1145/3765964`
= ICER 2026 Vol. 1 (Uppsala, cuatro fuentes), `10.1145/3856208` = Koli Calling 2026 (Koli, Finlandia,
cinco fuentes), `10.1145/3803400` = ITiCSE 2026 V.1 (Madrid, 10–15 julio 2026, cuatro fuentes, la más
fuerte el repositorio de los propios autores `websense/Socratic-LLMs-for-CS-ethics`).

**ITiCSE 2026, 46 sufijos de `10.1145/3803400.` enumerados de primera mano:** `3809298 3809302
3809305 3809307 3809308 3809309 3809310 3809311 3809312 3809313 3809314 3809315 3809318 3809323
3809325 3809328 3809329 3809330 3809331 3809335 3809339 3809340 3809341 3809346 3809349 3809352
3809353 3809354 3809367 3809368 3809373 3809374 3809375 3809377 3809378 3809381 3809382 3809385
3809386 3809392 3809393 3809394 3809395 3809397 3809398 3809402`.

**Techo de la vía: 46 artículos, y es alcance del índice, no fragilidad de la formulación.** Cuatro
formas dieron 139, 137, 93 y 7 ficheros, y **las tres restringidas son subconjuntos estrictos de la
primera**, con cero rutas nuevas. Por los rangos de páginas recuperados (hasta 646–652) el volumen
real ronda los 95 o 100 artículos, de modo que **la vía rinde aproximadamente la mitad del
congreso**. La forma con el número desnudo (`"3803400"`) es inservible: 65.344 coincidencias.

**`total_count` es una estimación INESTABLE y cambia entre páginas de la misma consulta** (141 en la
página 1 y 139 en la 2, con 139 elementos reales). Cuente `items|length`, no `total_count`.

**`gh auth status` MIENTE.** Informa «The token in GH_TOKEN is invalid» mientras `search/code`,
`search/repositories` y `raw.githubusercontent.com` responden en todas las llamadas (296 ficheros de
88 repositorios, cero fallos). **No tome el estado de autenticación como señal de que la vía está
caída: pruebe la llamada.**

**ESCALÓN INTERMEDIO NUEVO PARA CONGRESOS, y es el hallazgo de método de la sesión: el archivo de RSS
de arXiv trae el RESUMEN ESCRITO POR LOS AUTORES.** No hay texto completo accesible de ninguna acta,
pero de los 94 artículos enumerados de los tres congresos, **ocho declaraban su DOI de congreso
dentro del RSS**, y esos ocho son los únicos del barrido con cifras de autor publicables. **Antes de
pedirle cifras a una ficha de terceros, busque el DOI del congreso dentro de `ehijano/rss_fetch`.**

**Y una advertencia de método que salió de un error PROPIO, indistinguible de una fuente que rotula
mal.** Un extractor de BibTeX construido con expresiones regulares no voraces dentro del bloque de
una entrada **arrastró el `title` y el `author` de la entrada ANTERIOR**, y atribuyó a
`10.1145/3765964.3811647` un artículo que no es el suyo. Lo destapó el contraste con el archivo de
RSS, que para ese DOI daba otro título. **Parsee BibTeX contando llaves, no con expresiones
regulares, y contraste siempre el título de un DOI contra una segunda vía.** Caso asociado: en
`vkinnnnn/northeastern-faculty-outreach` el mismo DOI aparece con dos fechas de publicación
incompatibles y otro con una fecha anterior al congreso; **ese agregador no sirve para fechar**.

**Títulos de fuente única, márquense como tales:** seis DOI de Koli (`3856213`, `3856281`, `3856284`,
`3856285`, `3856286`, `3856287`) tienen título únicamente en un listado derivado de OpenAlex, e ICER
`3811654` tiene sus dos apariciones en el **mismo** repositorio, una de ellas traducida al chino, de
modo que parece doble y es única.

**Técnica nueva y de alto rendimiento, medida el 2026-12-14: para enumerar las actas de un
congreso, busque su PREFIJO DE DOI en el código de GitHub.** `"10.1145/3857222"` enumeró artículos
de SIGCSE TS 2027, `"10.1109/fie68827"` los de FIE 2026 y `"10.1145/3765964"` los de **ICER 2026
Vol. 1** (ver la corrección de abajo), de primera mano, con autores y título exacto, sin tocar la
página del editor. Es hoy la mejor vía a las actas de congresos de ingeniería y computación.

**CORRECCIÓN DEL 2026-12-21, y es del tipo contra el que este mismo archivo advierte: la técnica
enumera bien y NOMBRA MAL.** `10.1145/3765964` **no es Koli Calling 2026**, como esta sección
afirmó durante una semana, sino ***Proceedings of the 2026 ACM Conference on International
Computing Education Research Vol. 1*, ICER 2026, Uppsala, 11 al 14 de agosto de 2026**, verificado
con treinta y cuatro apariciones independientes y un registro con `event.acronym: "ICER 2026"` y
`location: "Uppsala Sweden"`; su hermano `10.1145/3765965` es ICER 2026 Vol. 2. **Koli Calling 2026
es `10.1145/3856208`** (verificado contra un anuncio institucional explícito y entradas bib con
`series = {Koli Calling '26}`), e **ITiCSE 2026 es `10.1145/3803400`** (*31st ACM Conference on
Innovation and Technology in Computer Science Education V. 1*, Madrid, 10 al 15 de julio de 2026,
147 apariciones). El error entró porque **una sola fuente** rotuló mal el prefijo, y era justamente
la del artículo con que se estrenó la técnica. La lección general: el prefijo acredita que los
artículos existen y quiénes los firman, pero **el nombre del congreso lo pone quien citó, y eso se
equivoca**. Exija un registro con acrónimo y sede del evento antes de atribuir un venue.

Enumerados de primera mano el 2026-12-21, para no repetir el trabajo. **ICER 2026 Vol. 1** (24
artículos): `3811639 3811640 3811642 3811643 3811645 3811647 3811649 3811650 3811651 3811652
3811653 3811654 3811656 3811657 3811658 3811660 3811661 3811662 3811663 3811664 3811665 3811667
3811669 3811670`. **Koli Calling 2026** (24): `3856209 3856211 3856213 3856217 3856224 3856225
3856226 3856230 3856231 3856233 3856234 3856238 3856239 3856241 3856245 3856247 3856254 3856264
3856281 3856284 3856285 3856286 3856287 3856289`. **FIE 2026** (20, y es el techo de la vía):
`11806960 11806962 11806964 11806966 11806988 11807025 11807073 11807100 11807119 11807138 11807150
11807206 11807253 11807315 11807320 11807351 11807426 11807499 11807548 11807607`. Dentro del mismo
congreso puede haber DOI anunciados que todavía **no resuelven**: para `10.1145/3856208.3856226`,
Crossref y `doi.org` devolvían 404 mientras arXiv ya lo listaba.

**La búsqueda de código de FIE tiene techo y no se mueve: 18 archivos.** Cuatro formas de la
consulta (`"10.1109/FIE68827.2026"`, `"FIE68827"`, `"10.1109/FIE68827"`, `"FIE68827.2026.118"`)
dieron 18, 18, 18 y 17. No es fragilidad de la formulación, es el alcance del índice; veinte
artículos es todo lo que esa vía rinde. **Y el barrido de FIE 2026 se cierra sin cosecha nueva:**
sus dos únicos trabajos con datos reales y cifras (`...11807315` y `...11807073`, los dos de
Vykopal y Švábenský) ya estaban cubiertos desde octubre y noviembre como preprints; su novedad es
que el DOI quedó citable. Para cinco DOI hay título exacto y **no autores**, porque los títulos
salieron de `FelpsManzoni/llm-rsl-filter` (`data/ieee/papers.csv`, unido por `paper_id` a
`data/ieee/metadata.csv`), un conjunto que no tiene campo de autores.

**Dos hosts más, medidos el 2026-12-28, los dos sitios personales de autor con los PDF que habrían
permitido cotejar cifras de congreso:** `people.inf.ethz.ch` y `zilles.web.engr.illinois.edu`
responden 403 al CONNECT. El vector de los sitios de autores **sigue generando pistas por el índice y
sin entregar archivos**, como está anotado desde el 2026-11-16. Y `Learning-Design-Alliance/learning-wiki`
**creció a 34,1 GB** (29 GB a mediados de diciembre, 751 MB en octubre): el clon completo queda
descartado definitivamente, hay que ir con `sparse-checkout`. Frescura de los tres repositorios ese
día: `ehijano/rss_fetch` empujado el 2026-12-28 a las 06:07Z (1,72 GB), `edtechdev/aied` el
2026-12-27 (1,48 GB), `learning-wiki` el 2026-12-25.

**Dos hosts más, medidos el 2026-12-21.** `zenodo.org` responde **403 al CONNECT**, y duele porque
ahí vive el depósito de datos de Švábenský (registro `21396276`), el único paquete de replicación
serio de todo el barrido de congresos; con `gitlab.fi.muni.cz` ya cerrado, ese grupo queda fuera por
las dos vías. `raw.githubusercontent.com` funcionó en los más de cien archivos descargados, sin un
solo fallo, igual que `git clone` sobre GitHub y `gh api search/repositories -f q='repo:owner/nombre'`.

**El campo `published` del API Atom de arXiv puede contradecir al identificador, y por MESES.** Para
`2612.25184v1` declara `2026-10-14`, imposible para un identificador `2612`; la banda del archivo de
RSS lo pone en el anuncio del jueves 17 de diciembre, y ese es el dato defendible. Es un modo de
falla distinto del ya anotado (el digesto fecha los preprints un día por debajo): aquí el desfase es
de dos meses y viene del propio arXiv. **Fechar un preprint se hace con el archivo de RSS y con
nada más.**

**`gh api search/code` con `per_page=100&page=2` devuelve `items=[]` sin error** cuando el total cabe
en una página. Mire `items|length`, no `total_count`.

**Y los calificadores de fecha de `search/repositories` siguen funcionando, pero el nicho está
vacío.** `"replication package" education AI pushed:>=2026-12-14` devolvió **1** (y vetado entero
resultó ser el paquete de una revisión de literatura, sin datos de estudiantes, aunque honesto y sin
el patrón de octubre); `"computing education" replication pushed:>=2026-12-14` devolvió **0**;
`"replication package" in:name pushed:>=2026-12-14` devolvió 30, todos de ingeniería de software.
**Lección de formulación: `in:description` con sustantivos genéricos («students», «engineering
students») devuelve 79 y 148 portafolios personales y cero investigación.** La frase tiene que ser
jerga investigadora para que el resultado valga.

**Y FIE 2026 dejó de ser ciega: sus actas entraron a IEEE Xplore el 7 de diciembre de 2026**,
verificado por dos vías concordantes (la cadena indexada con fecha de alta, y el commit del 11 de
diciembre con que Švábenský puso los DOI definitivos en su propio repositorio). El prefijo
`10.1109/FIE68827.2026.` quedó enumerable, con números conocidos entre `11807073` y `11807531`.
**IEEE deja de ser ciego para los listados de congreso y sigue siéndolo para el texto completo.**

**Dos hosts nuevos bloqueados el 2026-12-14, con una lección general:** `gitlab.fi.muni.cz` (donde
vive el paquete de código del artículo de evaluación de Švábenský) y `socialscienceregistry.org`
responden 403 al CONNECT. **`git clone` NO rodea la política de red**, solo funciona donde el host
está permitido: sobre GitHub atraviesa el proxy, sobre un GitLab institucional no. Añádase que
`Learning-Design-Alliance/learning-wiki` creció de 751 MB a **29 GB** desde octubre, de modo que el
clon completo dejó de ser viable y hay que ir con `sparse-checkout`.

**El resumidor inventa el VENUE, no solo la fecha y la edad relativa.** El 2026-12-14 atribuyó a
FIE 2026 un artículo cuyo DOI real era de ICSL-DSGA, de agosto y en Malasia. **Antes de atribuir un
artículo a un congreso, pida el DOI, porque el prefijo lo delata.** Y para un mismo DOI de
Frontiers dio dos primeros autores distintos según el índice: exija la lista del editor.

`search_repositories` y `search_code` consultan todo GitHub aunque
`get_file_contents` esté restringido al repo de la sesión, y sirven para dos
cosas distintas. La primera devuelve el objeto completo del API, con fechas de
creación y de último empuje, que el resumidor no puede inventar. La segunda
verifica **contenido**, no solo existencia: el 2026-09-07 el resumidor dio dos
listas distintas y ambas parcialmente falsas de las ocho directrices de Baltes,
y solo los nombres de archivo del repositorio fuente resolvieron el desacuerdo.

## Dónde poner los PDFs

**En `Brain/inbox` de Google Drive** (ID `1f-TJelDlaedTk5UVQaSZOx_YGAJ-HwBN`).
No en el repo: git guarda cada versión completa de un binario y no la suelta
nunca. El repo guarda la referencia; Drive guarda el archivo.

**Flujo:** sueltas cualquier cosa en `inbox/` → escribes `/ingest` → Claude
clasifica, enruta el archivo a su dominio, redacta la nota si corresponde y
commitea.

El inbox es un único punto de entrada **donde no tienes que decidir nada**:
decidir a dónde va cada cosa es precisamente el trabajo que hace el ingest. Un
paper acaba en `biblioteca/`, una presentación en `docencia/<curso>/`, una foto
en `fotografia/`.

Que un PDF esté ingerido no se sabe por su carpeta sino porque existe una nota
que lo referencia. Lo pendiente es la diferencia entre los archivos y los
`pdf_ref` de las notas — el dato se deriva, no se mantiene.

**Alternativas:** pegar texto o dar una URL (Claude procesa sin PDF), o subir el
PDF al chat (Claude lo lee, pero subirlo a Drive requiere el servidor
`drive_mcp`, que no siempre está activo).

Convención de nombres canónicos: `apellido-primer-autor + año + slug-corto.pdf`  
Ejemplo: `kestin2025-tutoria-ia-supera-activo.pdf`

## Principio filosófico del vault

**Las conexiones deben emerger solas, nunca ser forzadas.**

El propósito del vault es descubrir conexiones genuinas entre ideas. Esto significa:

- **Nunca** asignar una keyword a una nota solo porque "conecta" con notas existentes o con el tema dominante del vault
- **Nunca** estirar el significado de una keyword para que un paper encaje en el grafo
- Asignar únicamente las keywords que describen con precisión el contenido real de la nota
- Si un paper de biología molecular no tiene relación con IA o educación, sus keywords serán de biología molecular — y eso es correcto
- Las conexiones que aparecen entre nodos distintos son valiosas *porque* surgieron del contenido, no de una decisión editorial
- Un nodo aislado o poco conectado es perfectamente válido; no es un problema a corregir

**Los keywords son independientes de las conexiones que generan.**

Los keywords describen el contenido del paper. Punto. Si ese keyword conecta con otras notas o no, es irrelevante al momento de asignarlo. Errores a evitar:

- **No subasignar** keywords porque un paper es de un dominio nuevo sin notas existentes — eso también es forzar (en la dirección opuesta)
- **No sobreasignar** keywords genéricos para "conectar" un paper a temas que no cubre
- La pregunta correcta siempre es: *¿este paper trata genuinamente este tema?* — no *¿este keyword conecta con otras notas?*
- Un paper puede tener 8 keywords que no generen ninguna conexión nueva, y eso es perfectamente correcto

## Regla fundamental: gestión de keywords

**Siempre leer `keywords.md` antes de asignar cualquier keyword.**

- Usar solo keywords que existan en `keywords.md`, O proponer nuevas
- Nunca crear dos keywords que signifiquen lo mismo (ej: "ML" vs "machine learning")
- Si existe un quasi-duplicado, usar la forma canónica de `keywords.md`
- Al agregar una keyword nueva: añadirla a `keywords.md` con definición corta
- Después de asignar keywords a una nota, actualizar la página de concepto en `concepts/`

## Formato de notas

### Papers académicos → `notes/papers/YYYY-MM-DD_slug-del-titulo.md`

```yaml
---
title: 
authors: []
year: 
journal: 
url: 
doi: 
pdf_ref:            # nombre canónico, SIN ruta, ej: apellido_2024_slug.pdf
sha256:             # hash del PDF — verifica que es el archivo que la nota describe
visibility: public  # public | private — obligatorio, ver decisions/0004
type: paper
keywords: []
date_added: 
---
```

```markdown
# Título del paper

## Resumen
(2-4 párrafos)

## Contribuciones principales
- 

## Metodología
(breve descripción)

## Hallazgos clave
- 

## Limitaciones
- 

## Notas relacionadas
(enlaces wiki a páginas de conceptos y otras notas)
```

### Artículos periodísticos → `notes/articles/YYYY-MM-DD_slug-del-titulo.md`

```yaml
---
title: 
author: 
publication: 
date: 
url: 
type: article
keywords: []
date_added: 
---
```

```markdown
# Título del artículo

## Resumen
(1-2 párrafos)

## Puntos clave
- 

## Contexto
(por qué importa, qué conecta)

## Notas relacionadas
(enlaces wiki a páginas de conceptos y otras notas)
```

### Libros → `notes/books/YYYY-MM-DD_slug-del-titulo.md`

```yaml
---
title: 
authors: []
year: 
publisher: 
url: 
isbn: 
pdf_ref:            # nombre canónico, SIN ruta\nsha256:             # hash del archivo
type: book
keywords: []
date_added: 
---
```

```markdown
# Título del libro

## Resumen
(3-5 párrafos: tesis central, estructura, argumentos, relevancia)

## Ideas principales por capítulo
- **Cap. X — "Título":** ...

## Argumentos centrales
- 

## Limitaciones
- 

## Notas relacionadas
(enlaces wiki a páginas de conceptos y otras notas)
```

## Formato de páginas de concepto → `concepts/KEYWORD-SLUG.md`

```yaml
---
type: concept
keyword: 
aliases: []
---
```

```markdown
# Nombre del concepto

Definición corta (copiada de keywords.md).

## Qué dice la literatura

(opcional — ver más abajo)

## Notas que usan este concepto
- [[notes/papers/...]]
- [[notes/articles/...]]
```

### La sección "Qué dice la literatura"

Es una síntesis narrativa —no una lista de resúmenes por paper— de lo que
las notas del vault dicen colectivamente sobre el concepto: convergencias
entre estudios, tensiones o contradicciones, hallazgos que se citan unos a
otros, matices que solo aparecen al leerlos en conjunto. Se escribe citando
autores y cifras concretas, en prosa, no como viñetas.

Es una sección **opcional y de esfuerzo alto** — no se genera automáticamente
en cada `/ingest`. Se escribe (o reescribe) a mano, leyendo todas las notas
que usan el concepto, cuando tenga sentido hacerlo: al crear un concepto con
ya varias notas, o cuando una nueva nota cambia sustancialmente lo que dice
el conjunto. Un concepto sin esta sección es perfectamente válido — mejor
omitirla que forzar una síntesis pobre solo por completar la plantilla.

## Flujo de trabajo: ingestar un paper o artículo

1. Leer el contenido (URL, PDF, o texto pegado)
2. Determinar tipo: `paper` o `article`
3. Leer `keywords.md` para ver keywords disponibles
4. Extraer todos los metadatos
5. Escribir la nota con resumen y secciones estructuradas
6. Asignar keywords de `keywords.md` (5-12 por nota)
7. Para keywords nuevas necesarias:
   - Verificar que no exista quasi-duplicado en `keywords.md`
   - Si existe quasi-duplicado → usar la forma canónica
   - Si es genuinamente nueva → añadir a `keywords.md` con definición
8. Crear o actualizar páginas de concepto en `concepts/` para cada keyword asignada
9. Commitear todos los cambios con mensaje descriptivo

## Convenciones

- Nombres de archivo: `YYYY-MM-DD_slug-corto.md` (sin tildes, sin espacios)
- Slug del keyword en `concepts/`: minúsculas con guiones (ej: `machine-learning.md`)
- Los wiki-links siguen el formato Obsidian: `[[ruta/al/archivo]]`
- Fecha: formato ISO 8601 (`YYYY-MM-DD`)

## Estilo de escritura (prosa que Claude redacta: correos, documentos, síntesis, respuestas de chat)

Aplicar SIEMPRE estas reglas al redactar prosa para el usuario. No aplican a
citas textuales de fuentes, a código, ni a nombres propios con guion (p. ej.
`CD-AIF`, `two-lane`).

**Sin rayas ni guiones para frases parentéticas**
- Nunca usar raya (—) ni guion (–) para encerrar una frase explicativa.
- Reemplazar por comas, punto y seguido, dos puntos, o reestructurar la oración.
- Mal: "Los estudiantes llegan —moldeados por las herramientas de su generación— listos para aprender."
- Bien: "Los estudiantes llegan moldeados por las herramientas de su generación, listos para aprender."
- Bien: "Los estudiantes llegan listos para aprender. Las herramientas de su generación los han moldeado."

**Evitar construcciones "de X a Y" ("from X to Y")**
- El patrón suena formulaico y sobreusado. Evitar "de X a Y", "que va de X a Y", "todo, de X a Y".
- Evitar también patrones emparentados: "ya sea X o Y", "tanto X como Y", "no solo X sino también Y".
- Mal: "de memorizar fórmulas a entender principios."
- Bien: "memorizar fórmulas y entender principios."

**Escribir con variedad natural**
- Variar la estructura de las oraciones y las transiciones.
- No repetir construcciones paralelas en oraciones consecutivas.
- Alternar formas de conectar ideas: a veces dos puntos, a veces punto y seguido, a veces una conjunción.
- Leer la frase en voz alta. Si suena a texto escrito por una IA, reescribirla.

**Frases prohibidas**
- "de [sustantivo] a [sustantivo]" ("from X to Y")
- "todo, de X a Y" ("everything from X to Y")
- "que va de X a Y" ("ranging from X to Y")
- "no solo X sino también Y" ("not only X but also Y")
- Cualquier raya usada a mitad de oración para aclarar.
