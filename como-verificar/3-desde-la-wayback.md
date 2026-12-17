# 3. Rehacer el texto desde la Wayback Machine

No publicamos las copias de las notas, porque son de los medios. Pero cuando las archivamos, también le
pedimos a la [Wayback Machine](https://web.archive.org) (archive.org) que guardara su propia copia. Con esa
copia podés rehacer el texto y comprobar que da la misma huella que sellamos.

## Con `texto_nota.py`

1. Bajá [`texto_nota.py`](texto_nota.py) e instalá lo que necesita: `pip install beautifulsoup4`.
2. En la tabla del informe, copiá el enlace **captura** de la nota.
3. Corré:

   ```bash
   python3 texto_nota.py "https://web.archive.org/web/20261214234728/https://www.elterritorio.com.ar/noticias/2026/05/04/883119-capturaron-en-posadas-al-jefe-de-una-narcobanda-que-cruzaba-droga-desde-paraguay"
   ```

4. Responde:

   ```
   3754 caracteres de texto → texto_wayback.txt
   SHA256 del texto: 1a1ded080d965e37fc76617a7372af56dc6fdc06df0145a34773df62460ba773
   ```

5. Compará esa huella con la columna **SHA256 del texto** de la tabla. Si es igual, el texto de la
   Wayback es exactamente el que sellamos.
6. Con `texto_wayback.txt` y el `.ots` de la tabla, comprobá el sello en opentimestamps.org ([paso 2](2-el-sello.md)).

## Qué hace el script

- Baja la captura en el modo **`id_`** de la Wayback, que entrega la página tal como se capturó, sin la barra
  ni los cambios de archive.org. La captura viene comprimida y el script la descomprime.
- Saca **el titular y el cuerpo** de la nota, siempre de la misma manera: los datos de la nota que trae la
  página (`articleBody`) o, si no los trae, los párrafos del artículo. Deja afuera menús, publicidad y notas
  relacionadas.
- Normaliza los espacios y los acentos, para que la huella no dependa de detalles invisibles.

El código está explicado en el mismo archivo y tiene menos de 100 líneas.

## Si no coincide

- **La captura de la Wayback es de otro momento** y el medio editó la nota entre una y otra. La tabla lo
  marca cuando lo detectamos.
- **No hay captura**: la tabla dice «—». Esa fuente solo se puede comprobar con nuestra copia, que
  entregamos a quien quiera verificarla.
- **La Wayback borró la captura**: pasa cuando un medio lo pide. Vale lo mismo que en el caso anterior.

Siguiente: [4. Las cuentas a mano](4-las-cuentas-a-mano.md)
