"""X25519 in Python: generare e scambiare chiavi pubbliche
Checkpoint: Alice e Bob si scambiano le pubbliche e calcolano lo stesso segreto condiviso (mai trasmesso).
Esercizio: Verifica che un terzo con altra chiave ottiene segreto diverso.
"""
import sys; sys.path.insert(0, '..')
from crypto_session import generate_identity, public_bytes
from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PublicKey
a, b = generate_identity(), generate_identity()
s1 = a.exchange(X25519PublicKey.from_public_bytes(public_bytes(b)))
s2 = b.exchange(X25519PublicKey.from_public_bytes(public_bytes(a)))
assert s1 == s2; print('segreto condiviso identico, mai trasmesso')
