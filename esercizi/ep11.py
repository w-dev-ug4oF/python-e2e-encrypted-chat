"""Cifratura simmetrica e AES-GCM: chiave, nonce, tag
Checkpoint: Cifrare/decifrare con chiave generata; byte alterato = rifiuto (InvalidTag).
Esercizio: Prova a decifrare con chiave diversa e descrivi l'errore.
"""
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
k = AESGCM.generate_key(256); aes = AESGCM(k); nonce = os.urandom(12)
ct = aes.encrypt(nonce, b'segreto', None)
print(aes.decrypt(nonce, ct, None))
