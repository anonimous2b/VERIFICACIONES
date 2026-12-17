"""Saca de la salida de «ots info» los pasos de cada camino que llega a un bloque de Bitcoin.

Un sello de OpenTimestamps es un árbol: se pide a varios calendarios a la vez y cada uno puede
anclarlo en un bloque distinto. Este script deja un archivo de pasos por cada bloque, listo para
rehacer_sello.py.

Uso:  ots info nota.txt.ots > info.txt
      python3 pasos_sello.py info.txt          → pasos_bloque<N>.txt (uno por bloque)
"""
import re
import sys

if len(sys.argv) != 2:
    sys.exit(__doc__)
ramas = {}  # columna del texto → pasos de la rama abierta en esa columna
for linea in open(sys.argv[1], encoding="utf-8").read().splitlines()[2:]:  # salta «File sha256 hash» y «Timestamp:»
    if not linea.strip() or linea.strip().startswith("#"):
        continue
    flecha = linea.lstrip().startswith("-> ")              # «-> » abre una rama nueva
    paso = linea.split("-> ", 1)[1] if flecha else linea.strip()
    columna = len(linea) - len(linea.lstrip()) + (3 if flecha else 0)
    for c in [c for c in ramas if c > columna or (flecha and c == columna)]:
        del ramas[c]                                        # se cerraron las ramas más adentro
    if paso.startswith("verify"):
        m = re.search(r"BitcoinBlockHeaderAttestation\((\d+)\)", paso)
        if m:
            pasos = [p for c in sorted(ramas) for p in ramas[c]]
            nombre = f"pasos_bloque{m.group(1)}.txt"
            open(nombre, "w", encoding="utf-8").write(
                f"# {len(pasos)} pasos hasta el bloque {m.group(1)} de Bitcoin (sacados de «ots info»)\n" + "\n".join(pasos) + "\n")
            print(f"{nombre}: {len(pasos)} pasos")
        continue
    ramas.setdefault(columna, []).append(paso)
