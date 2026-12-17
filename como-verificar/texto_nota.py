"""Saca el texto de una nota periodística (titular + cuerpo) y calcula su huella SHA256.

Sirve para comprobar que el texto de una nota es el que sellamos, a partir de la copia de la
Wayback Machine, sin necesitar nuestra copia: el HTML completo de un diario cambia en cada
descarga (publicidad, scripts), pero el texto de la nota no.

Uso:
  python3 texto_nota.py nota.html                         # una copia guardada
  python3 texto_nota.py https://web.archive.org/web/20261214234728/https://...   # baja la captura
Escribe el texto al lado (nota.html.txt, o texto_wayback.txt) e imprime su SHA256.

Cómo saca el texto (siempre igual, para que la huella se pueda repetir):
  1. Si la página trae los datos de la nota (JSON-LD con «articleBody», como La Nación, Clarín,
     Infobae), usa el titular («headline») y ese cuerpo.
  2. Si no, usa el <h1> y los párrafos <p> del <article> (o de la página), sin menús ni publicidad.
  3. Quita los espacios repetidos, deja una línea por párrafo (de más de 40 caracteres) y
     normaliza los acentos (Unicode NFC). Sin salto de línea al final.
Requiere: Python 3 y beautifulsoup4 (pip install beautifulsoup4). Para capturas en Zstandard, el programa zstd.
"""
import gzip
import hashlib
import json
import re
import subprocess
import sys
import unicodedata
import urllib.request

from bs4 import BeautifulSoup


def descomprimir(datos):
    if datos[:2] == b"\x1f\x8b":
        return gzip.decompress(datos)
    if datos[:4] == b"\x28\xb5\x2f\xfd":  # Zstandard
        return subprocess.run(["zstd", "-dc"], input=datos, capture_output=True, check=True).stdout
    return datos


def bajar_wayback(url):
    """Baja la captura tal como la guardó la Wayback (modo id_: sin la barra ni los cambios de archive.org)."""
    m = re.match(r"https?://web\.archive\.org/web/(\d+)[a-z_]*/(.+)", url)
    if not m:
        sys.exit("No es una dirección de la Wayback Machine (https://web.archive.org/web/AAAAMMDD.../...)")
    pedido = urllib.request.Request(f"https://web.archive.org/web/{m.group(1)}id_/{m.group(2)}",
                                    headers={"User-Agent": "texto_nota.py (verificacion de fuentes)"})
    with urllib.request.urlopen(pedido, timeout=90) as r:
        return r.read()


def _limpio(x):
    return unicodedata.normalize("NFC", re.sub(r"\s+", " ", x)).strip()


def _json_ld(sopa):
    for t in sopa.find_all("script", type="application/ld+json"):
        try:
            d = json.loads(t.string or "")
        except ValueError:
            continue
        for o in (d if isinstance(d, list) else d.get("@graph", [d]) if isinstance(d, dict) else []):
            if isinstance(o, dict) and o.get("articleBody"):
                return o.get("headline", ""), o["articleBody"]
    return None


def texto(datos):
    """Texto de la nota a partir del HTML (bytes)."""
    sopa = BeautifulSoup(descomprimir(datos), "html.parser")
    j = _json_ld(sopa)
    if j and len(j[1]) > 300:
        cuerpo = BeautifulSoup(j[1], "html.parser").get_text("\n")
        parr = [_limpio(p) for p in re.split(r"\n+", cuerpo) if len(_limpio(p)) > 40]
        return "\n".join([_limpio(j[0])] + parr)
    for t in sopa(["script", "style", "noscript", "iframe", "aside", "nav", "footer", "header", "form", "figcaption"]):
        t.decompose()
    raiz = sopa.find("article") or sopa.body or sopa
    h1 = sopa.find("h1")
    parr = [_limpio(p.get_text(" ", strip=True)) for p in raiz.find_all("p")]
    parr = [p for p in parr if len(p) > 40]
    return "\n".join(([_limpio(h1.get_text(" ", strip=True))] if h1 else []) + parr)


def huella(t):
    return hashlib.sha256(t.encode("utf-8")).hexdigest()


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    origen = sys.argv[1]
    if origen.startswith("http"):
        datos, salida = bajar_wayback(origen), "texto_wayback.txt"
    else:
        datos, salida = open(origen, "rb").read(), origen + ".txt"
    t = texto(datos)
    with open(salida, "w", encoding="utf-8", newline="") as g:
        g.write(t)
    print(f"{len(t)} caracteres de texto → {salida}")
    print(f"SHA256 del texto: {huella(t)}")


if __name__ == "__main__":
    main()
