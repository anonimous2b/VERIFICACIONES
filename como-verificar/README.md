# Cómo se comprueba una fuente

![Cómo se sella y se comprueba una nota, paso a paso](opentimestamps.gif)

Cada nota que citamos tiene tres cosas en la tabla de su informe:

| Qué | Para qué sirve |
|---|---|
| **SHA256 del texto** | La huella del texto de la nota (titular y cuerpo). Si cambia una letra, cambia toda la huella. |
| **Sello** (`.ots`) | El recibo de OpenTimestamps que ancla esa huella en un bloque de Bitcoin, con su fecha. |
| **Captura de la Wayback** | Una copia de la nota guardada por un archivo independiente (archive.org). |

Para comprobarlo no hace falta confiar en nosotros ni en OpenTimestamps.

1. [La huella: qué es un SHA256](1-la-huella.md)
2. [El sello: comprobarlo en opentimestamps.org](2-el-sello.md)
3. [Rehacer el texto desde la Wayback Machine](3-desde-la-wayback.md)
4. [Las cuentas a mano: del sello a la raíz de Merkle](4-las-cuentas-a-mano.md)
5. [Qué prueba y qué no](5-que-prueba-y-que-no.md)

## Las herramientas de esta carpeta

| Archivo | Qué hace |
|---|---|
| [`texto_nota.py`](texto_nota.py) | Saca el texto de una nota (de una copia o de una captura de la Wayback) y calcula su huella. |
| [`rehacer_sello.py`](rehacer_sello.py) | Rehace las cuentas de un sello paso a paso, solo con Python (15 líneas). |
| [`pasos_sello.py`](pasos_sello.py) | Saca de `ots info` los pasos de cada camino hasta Bitcoin, para `rehacer_sello.py`. |
| [`ejemplo/`](ejemplo/) | Los pasos del sello de la nota del ejemplo, ya sacados. |

Se necesita Python 3. `texto_nota.py` usa además `beautifulsoup4` (`pip install beautifulsoup4`).
