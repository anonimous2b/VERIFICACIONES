# 2. El sello: comprobarlo en opentimestamps.org

[OpenTimestamps](https://opentimestamps.org) es un servicio público y gratuito que ancla huellas en la
cadena de bloques de Bitcoin. No hace falta tener bitcoins ni una cuenta.

## Cómo se sella

1. Se calcula la huella del archivo ([paso 1](1-la-huella.md)).
2. Se manda **solo la huella** a los «calendarios» de OpenTimestamps: el archivo no sale de la computadora.
3. El calendario junta miles de huellas de a pares hasta que queda una sola, la **raíz**, y la escribe
   en una transacción de Bitcoin.
4. Cuando se mina el bloque, la raíz queda grabada. Esto **tarda entre una y varias horas**: mientras
   tanto el recibo está **pendiente**.
5. Queda un archivo **`.ots`**, el recibo: la receta de cuentas para ir de la huella del archivo a la raíz
   del bloque.

## Cómo se comprueba

Necesitás dos archivos: **el recibo `.ots`** (está en la tabla de cada informe) y **el archivo sellado**.
En nuestro caso, el archivo sellado es el texto de la nota, que podés rehacer desde la Wayback
([paso 3](3-desde-la-wayback.md)).

1. Entrá a <https://opentimestamps.org>.
2. Arrastrá el **`.ots`** al recuadro.
3. Cuando te pida el archivo original, arrastrá el **texto** (`texto_wayback.txt`).
4. La página responde en qué **bloque de Bitcoin** quedó sellado y en qué fecha.

La página calcula la huella en tu navegador: el archivo no se sube.

Si el sello todavía está pendiente, la página lo dice. Volvé a bajar el `.ots` de la tabla unas horas después:
lo actualizamos cuando entra en un bloque.

## Un segundo testigo: el bloque

Para no depender de opentimestamps.org, comprobá el bloque en un explorador de Bitcoin:

1. En <https://mempool.space> buscá el número de bloque (por ejemplo, **980204**).
2. En los detalles del bloque buscá la **Merkle root** («raíz de Merkle»).
3. Esa raíz tiene que ser la misma a la que llegan las cuentas del sello ([paso 4](4-las-cuentas-a-mano.md)).
4. Lo mismo en <https://blockstream.info>, otro explorador independiente.

Siguiente: [3. Rehacer el texto desde la Wayback](3-desde-la-wayback.md)
