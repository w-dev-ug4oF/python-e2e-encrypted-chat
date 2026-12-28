"""Safety number: difendersi dall'uomo nel mezzo (MITM)
Checkpoint: Safety number identico per Alice e Bob; cambia se una chiave viene sostituita.
Esercizio: Simula MITM con terza chiave e mostra che il numero cambia.
"""
import sys; sys.path.insert(0, '..')
from crypto_session import generate_identity, public_bytes, safety_number
a, b = generate_identity(), generate_identity()
print(safety_number(public_bytes(a), public_bytes(b)))
