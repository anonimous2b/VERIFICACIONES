# 1. La huella: qué es un SHA256

Un **SHA256** es una cuenta que convierte cualquier archivo, sea un texto, una foto o un video, en
64 letras y números. Es su **huella**:

```
1a1ded080d965e37fc76617a7372af56dc6fdc06df0145a34773df62460ba773
```

Tiene tres propiedades:

- **El mismo archivo da siempre la misma huella**, en cualquier computadora.
- **Si cambia una sola letra, la huella cambia entera.** En la nota del ejemplo, pasar de «narcobanda» a
  «narcobando» cambia casi todos los caracteres de la huella.
- **Desde la huella no se puede reconstruir el archivo.** Por eso se puede publicar o mandar a un
  servidor sin entregar el contenido.

## Calcularla vos

En la consola de Linux o de Mac:

```bash
sha256sum texto.txt          # Linux
shasum -a 256 texto.txt      # Mac
```

En Windows (PowerShell):

```powershell
Get-FileHash texto.txt -Algorithm SHA256
```

Para el texto de una nota, usá [`texto_nota.py`](texto_nota.py), que lo saca y calcula la huella en un
solo paso. Cómo se hace desde la Wayback está en [el paso 3](3-desde-la-wayback.md).

## Por qué sellamos el texto y no la página entera

La página completa de un diario cambia en cada descarga: la publicidad, los scripts, las notas
relacionadas. Si sellamos la página, nadie más puede volver a bajarla igual, byte por byte. El texto de
la nota (titular y cuerpo) no cambia, salvo que el medio lo edite. Por eso sellamos el texto: cualquiera
lo puede rehacer desde la Wayback y llegar a la misma huella.

Siguiente: [2. El sello](2-el-sello.md)
