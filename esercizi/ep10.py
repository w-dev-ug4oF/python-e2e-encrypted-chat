"""Hash SHA-256: impronte digitali dei dati
Checkpoint: Stesso input = stesso hash; un carattere cambiato = hash irriconoscibile.
Esercizio: Calcola fingerprint di due chiavi finte e confrontale.
"""
import hashlib
print(hashlib.sha256(b'ciao').hexdigest())
print(hashlib.sha256(b'ciao!').hexdigest())
