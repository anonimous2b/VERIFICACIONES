# 4. Las cuentas a mano: del sello a la raíz de Merkle

opentimestamps.org hace las cuentas por vos. Si no querés confiar en esa página, las podés rehacer con
[`rehacer_sello.py`](rehacer_sello.py), 15 líneas de Python que solo usan tres operaciones:

- **`sha256`**: calcular la huella de lo que hay;
- **`append X`**: pegar los bytes X al final;
- **`prepend X`**: pegar los bytes X al principio.

## Qué es una raíz de Merkle

Una raíz de Merkle resume muchas huellas en una sola. Se arma de a pares:

```
                  RAÍZ = H(H12 + H34)          ← la que queda grabada en el bloque
                 /                   \
       H12 = H(H1 + H2)        H34 = H(H3 + H4)
         /        \              /        \
       H1          H2          H3          H4    ← una huella por cada transacción
```

Para probar que H3 está en el árbol no hace falta mostrar todas: alcanza con su camino, que es H4 (su pareja)
y H12 (la pareja del nivel de arriba). En cada nivel se pega la pareja al principio o al final y se
calcula la huella. Eso son los `prepend` y `append` del sello.

Un sello de OpenTimestamps encadena **dos árboles**:

1. **El del calendario**, que junta las huellas de miles de personas para pagar una sola transacción.
2. **El del bloque de Bitcoin**, que junta todas las transacciones del bloque. Su raíz está en la cabecera
   del bloque y la muestra cualquier explorador.

En el medio está **la transacción de Bitcoin** que lleva adentro la raíz del calendario. Es el paso con un
`prepend` largo que empieza con `01000000`, y después del primer `6a20` («guardar estos 32 bytes») viene la
raíz del calendario.

## Rehacerlo

1. Sacá los pasos del sello con el cliente oficial de OpenTimestamps (`pip install opentimestamps-client`):

   ```bash
   ots info nota.txt.ots > info.txt
   python3 pasos_sello.py info.txt        # deja pasos_bloque<N>.txt, uno por cada bloque
   ```

2. Rehacé las cuentas:

   ```bash
   python3 rehacer_sello.py texto_wayback.txt pasos_bloque<N>.txt
   ```

3. La última línea es la raíz de Merkle **tal como la muestran los exploradores**. Buscá el bloque `<N>` en
   <https://mempool.space> y compará con su **Merkle root**.

### Ojo: los bytes al revés

Las cuentas terminan en un valor y el explorador muestra otro que parece distinto, por ejemplo:

```
cuentas:     f1e1b05ed557ca9607602d49afd054542110972d66105b921add5011292b9414
explorador:  14942b291150dd1a925b10662d9710215454d0af492d600796ca57d55eb0e1f1
```

**Son el mismo número con los bytes en orden inverso.** Es una convención del programa original de Bitcoin.
Si leés el primero de a pares desde el final (`14`, `94`, `2b`, `29`…), te da el segundo. `rehacer_sello.py`
muestra las dos formas.

## El ejemplo ya hecho

En [`ejemplo/`](ejemplo/) están los pasos del sello de la **copia completa** de la nota 883119 de El Territorio
(la de la captura del jefe de una narcobanda en Posadas). Ese sello llega a Bitcoin por dos caminos:

| Archivo | Pasos | Bloque | Raíz de Merkle (como la muestra el explorador) |
|---|---|---|---|
| `pasos_883119_bloque980204.txt` | 78 | [980204](https://mempool.space/block/0000000000000000000046aa6c385a360147ab82b011d8dd72272c34e76e21d0) | `14942b291150dd1a925b10662d9710215454d0af492d600796ca57d55eb0e1f1` |
| `pasos_883119_bloque980206.txt` | 75 | [980206](https://mempool.space/block/000000000000000000011da17130c398356e2910fce73592a4827bfff0898c88) | `0d6bcffcfc27c4271e805b22e2cba87c2c8227f7508144ef7b57390b866a17af` |

`ots_info_883119.txt` es la salida completa de `ots info`, de donde salen los pasos. Las primeras líneas del
camino al bloque 980204:

```
huella de la nota: bd88a33d12f298b27a0a73fe4e15b5c0df012b68f6df69883364c86a8b9eff91
  1. append 891cc48769a7de84dcf6e6ea36601c46  → bd88a33d12f298b27a0a73fe4e15b5c0…
  2. sha256                                   → 8d3b1d9daadd38ebd1c9db6fc4618256…
  …
 78. sha256                                   → f1e1b05ed557ca9607602d49afd05454…
```

Los pasos 1 a 35 son el árbol del calendario. Del 36 al 39 está la transacción: su número, leído al revés, es
`b7e262ea…0dfd`. Del 40 al 78, el árbol del bloque: 6.812 transacciones necesitan 13 niveles, de 3 pasos cada uno.

Siguiente: [5. Qué prueba y qué no](5-que-prueba-y-que-no.md)
