#!/usr/bin/env python3
"""Saca una figura de un PDF hacia docs/figuras/ y escribe el bloque `figura`.

El boletin documenta esta herramienta en docs/formato-boletin.md desde agosto y
el archivo no existia. Lo que hace es lo que esa documentacion promete y nada
mas: rasteriza una pagina, recorta una region declarada en porcentajes de la
pagina, guarda el PNG con el nombre canonico y imprime el bloque listo para
pegar en el boletin.

Depende de `pdftoppm` (poppler) y de Pillow, que es lo que hay en el entorno.
No descarga nada: el PDF tiene que estar ya en disco, bajado de Brain/biblioteca
en Drive.

Uso:
    python3 tools/extraer-figuras.py /tmp/kestin2025.pdf --listar

    python3 tools/extraer-figuras.py /tmp/kestin2025.pdf \
        --pagina 4 --recorte 8,22,92,58 --prefijo 2026-08-03-kestin-fig01 \
        --fuente "arXiv:2607.19371 - CC BY 4.0"

El recorte son cuatro numeros, x1,y1,x2,y2, en porcentaje del ancho y del alto
de la pagina, con el origen arriba a la izquierda. Se declaran en porcentaje y no
en pixeles para que el mismo recorte sirva a cualquier resolucion.
"""

import argparse
import os
import shutil
import subprocess
import sys
import tempfile

from PIL import Image

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DESTINO = os.path.join(RAIZ, "docs", "figuras")
TRATAMIENTOS = ("gris", "calido", "color")


def exigir_poppler():
    for binario in ("pdftoppm", "pdfinfo"):
        if shutil.which(binario) is None:
            sys.exit(
                "Falta %s (paquete poppler-utils). Sin el no hay rasterizado." % binario
            )


def numero_de_paginas(pdf):
    salida = subprocess.run(
        ["pdfinfo", pdf], capture_output=True, text=True, check=True
    ).stdout
    for linea in salida.splitlines():
        if linea.startswith("Pages:"):
            return int(linea.split(":", 1)[1].strip())
    sys.exit("pdfinfo no declaro el numero de paginas de %s" % pdf)


def listar(pdf):
    """Imprime una ficha por pagina para decidir de donde sacar la figura."""
    total = numero_de_paginas(pdf)
    print("%s - %d pagina(s)" % (os.path.basename(pdf), total))
    try:
        from pypdf import PdfReader

        lector = PdfReader(pdf)
    except Exception as error:  # pragma: no cover - depende del PDF
        print("  (sin capa de texto legible: %s)" % error)
        return
    for indice, pagina in enumerate(lector.pages, start=1):
        try:
            texto = (pagina.extract_text() or "").split()
        except Exception:
            texto = []
        pistas = [
            p
            for p in texto
            if p.lower().strip(".:;,()").startswith(("fig", "figura", "table", "tabla"))
        ]
        resumen = " ".join(texto[:14])
        marca = " [%s]" % ", ".join(sorted(set(pistas))[:4]) if pistas else ""
        print("  %3d  %s%s" % (indice, resumen[:88], marca))


def rasterizar(pdf, pagina, dpi, carpeta):
    prefijo = os.path.join(carpeta, "pagina")
    subprocess.run(
        [
            "pdftoppm",
            "-png",
            "-r",
            str(dpi),
            "-f",
            str(pagina),
            "-l",
            str(pagina),
            pdf,
            prefijo,
        ],
        check=True,
        capture_output=True,
    )
    producidos = sorted(
        os.path.join(carpeta, n) for n in os.listdir(carpeta) if n.endswith(".png")
    )
    if not producidos:
        sys.exit("pdftoppm no produjo imagen para la pagina %d" % pagina)
    return producidos[0]


def recortar(ruta_png, recorte):
    imagen = Image.open(ruta_png)
    ancho, alto = imagen.size
    x1, y1, x2, y2 = recorte
    caja = (
        int(round(ancho * x1 / 100.0)),
        int(round(alto * y1 / 100.0)),
        int(round(ancho * x2 / 100.0)),
        int(round(alto * y2 / 100.0)),
    )
    if caja[0] >= caja[2] or caja[1] >= caja[3]:
        sys.exit("El recorte %s no encierra ninguna region." % (recorte,))
    return imagen.crop(caja)


def leer_recorte(texto):
    partes = [p.strip() for p in texto.split(",")]
    if len(partes) != 4:
        sys.exit("--recorte espera cuatro numeros: x1,y1,x2,y2 en porcentaje.")
    try:
        valores = [float(p) for p in partes]
    except ValueError:
        sys.exit("--recorte solo admite numeros.")
    for v in valores:
        if not 0 <= v <= 100:
            sys.exit("--recorte va en porcentaje de la pagina, entre 0 y 100.")
    return valores


def bloque_figura(ruta_publicada, indice, pie, fuente, ratio, tratamiento):
    lineas = ["```figura", "src: %s" % ruta_publicada]
    if indice:
        lineas.append("indice: %s" % indice)
    if pie:
        lineas.append("pie: %s" % pie)
    if fuente:
        lineas.append("fuente: %s" % fuente)
    if ratio:
        lineas.append("ratio: %s" % ratio)
    lineas.append("tratamiento: %s" % tratamiento)
    lineas.append("```")
    return "\n".join(lineas)


def main():
    parser = argparse.ArgumentParser(
        description="Saca una figura de un PDF hacia docs/figuras/.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument("pdf", help="Ruta al PDF ya descargado.")
    parser.add_argument(
        "--listar",
        action="store_true",
        help="Imprime una ficha por pagina y no extrae nada.",
    )
    parser.add_argument("--pagina", type=int, help="Pagina de la que se recorta (1-N).")
    parser.add_argument("--recorte", help="x1,y1,x2,y2 en porcentaje de la pagina.")
    parser.add_argument(
        "--prefijo", help="Nombre del archivo sin extension, ej 2026-12-07-peh-fig01."
    )
    parser.add_argument("--fuente", default="", help="Credito y licencia para el pie.")
    parser.add_argument("--pie", default="", help="Pie de figura.")
    parser.add_argument("--indice", default="", help='Rotulo, ej "Fig. 02".')
    parser.add_argument("--ratio", default="", help='Proporcion, ej "16/9".')
    parser.add_argument(
        "--tratamiento", default="gris", choices=TRATAMIENTOS, help="Por defecto gris."
    )
    parser.add_argument("--dpi", type=int, default=300, help="Resolucion, 300 por defecto.")
    args = parser.parse_args()

    if not os.path.isfile(args.pdf):
        sys.exit("No existe el archivo %s" % args.pdf)
    exigir_poppler()

    if args.listar:
        listar(args.pdf)
        return

    faltan = [n for n, v in (("--pagina", args.pagina), ("--prefijo", args.prefijo)) if not v]
    if faltan:
        sys.exit("Para extraer hacen falta %s (o use --listar)." % " y ".join(faltan))

    total = numero_de_paginas(args.pdf)
    if not 1 <= args.pagina <= total:
        sys.exit("El PDF tiene %d pagina(s); pidio la %d." % (total, args.pagina))

    recorte = leer_recorte(args.recorte) if args.recorte else [0.0, 0.0, 100.0, 100.0]

    os.makedirs(DESTINO, exist_ok=True)
    nombre = args.prefijo if args.prefijo.endswith(".png") else args.prefijo + ".png"
    salida = os.path.join(DESTINO, nombre)

    with tempfile.TemporaryDirectory() as carpeta:
        pagina_png = rasterizar(args.pdf, args.pagina, args.dpi, carpeta)
        imagen = recortar(pagina_png, recorte)
        imagen.save(salida, optimize=True)

    ancho, alto = imagen.size
    peso = os.path.getsize(salida) / 1024.0
    print("Escrito %s  (%dx%d px, %.0f kB)" % (salida, ancho, alto, peso))
    if not args.fuente:
        print(
            "AVISO: sin --fuente. El formato exige credito y licencia en el pie, y las\n"
            "       figuras de editorial cerrada no se publican: deje el marco de semitono."
        )
    print()
    print(
        bloque_figura(
            "figuras/" + nombre,
            args.indice,
            args.pie,
            args.fuente,
            args.ratio,
            args.tratamiento,
        )
    )


if __name__ == "__main__":
    main()
