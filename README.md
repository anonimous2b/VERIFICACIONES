# Verificaciones del Mapa del delito

Acá están las pruebas de las fuentes que citan los informes del Mapa del delito: de cada nota de un diario,
la **huella** de su texto, el **sello** que la ancla en la cadena de bloques de Bitcoin y el enlace a la
**captura de la Wayback Machine**, un archivo independiente.

Con eso, cualquiera puede comprobar **qué decía cada nota y desde cuándo**, sin confiar en nosotros.

![Cómo se sella y se comprueba una nota, paso a paso](como-verificar/opentimestamps.gif)

## Informes

| Informe | Notas | Texto sellado en Bitcoin | Texto igual al de la Wayback | |
|---|---|---|---|---|
| [El río de ida y vuelta: secuestros en el río Paraná](puertos/README.md) | 61 | 61 | 59 | [ver el informe](https://informes-mapa-delito.netlify.app/puertos/) |
| [La justicia federal, de 1983 a hoy](justicia-federal/README.md) | 71 | 66 | 0 | sin publicar |
| [Cuatro contratos, cuatro causas](cuatro-contratos/README.md) | 37 | 35 | 0 | sin publicar |
| [Cómo leer mempool.space](como-leer-mempool/README.md) | 4 | 0 | 0 | [ver el informe](https://anonimous2b.github.io/COMO-LEER-MEMPOOL/) |

Actualizado el 17/12/2026. Los sellos tardan unas horas en entrar en un bloque de Bitcoin: mientras tanto
figuran como «pendiente», con la huella y el recibo `.ots` ya publicados.

## Cómo se comprueba

Paso a paso, sin saber programar: **[como-verificar](como-verificar/README.md)**.

1. [La huella: qué es un SHA256](como-verificar/1-la-huella.md)
2. [El sello: comprobarlo en opentimestamps.org](como-verificar/2-el-sello.md)
3. [Rehacer el texto desde la Wayback Machine](como-verificar/3-desde-la-wayback.md)
4. [Las cuentas a mano: del sello a la raíz de Merkle](como-verificar/4-las-cuentas-a-mano.md)
5. [Qué prueba y qué no](como-verificar/5-que-prueba-y-que-no.md)

## Qué hay y qué no hay acá

- **Sí:** las huellas SHA256, los recibos `.ots`, los enlaces a la Wayback y las herramientas para comprobarlos.
- **No:** las copias de las notas. Son de los medios que las publicaron. El texto de cada una se puede rehacer
  desde la Wayback con [`texto_nota.py`](como-verificar/texto_nota.py) y da la misma huella que sellamos.
- **El sello no dice que la nota sea verdad.** Prueba qué decía y desde cuándo. Lo que afirma una sola
  fuente, en los informes va atribuido a esa fuente.
