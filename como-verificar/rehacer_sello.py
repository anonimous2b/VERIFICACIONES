# Rehace a mano el camino de un sello de OpenTimestamps, paso por paso. Solo usa Python, sin librerías.
# Uso: python3 rehacer_sello.py <nota.html> <pasos.txt>
import hashlib, sys
dato = hashlib.sha256(open(sys.argv[1], "rb").read()).digest()       # la huella de la nota
print("huella de la nota:", dato.hex())
for n, linea in enumerate(l.split() for l in open(sys.argv[2]) if l.strip() and not l.startswith("#")):
    if linea[0] == "sha256":    dato = hashlib.sha256(dato).digest()  # calcular el SHA256
    elif linea[0] == "append":  dato = dato + bytes.fromhex(linea[1])  # pegar bytes al final
    elif linea[0] == "prepend": dato = bytes.fromhex(linea[1]) + dato  # pegar bytes al principio
    print(f"{n + 1:3}. {' '.join(linea)[:40]:40} → {dato.hex()[:32]}…")
print("\nresultado:", dato.hex())
print("al revés, como lo muestran mempool.space y blockstream.info:")
print(dato[::-1].hex())
