"""Symmetric encryption and AES-GCM: key, nonce, tag
Checkpoint: Encrypt/decrypt with a generated key; altered byte = rejection (InvalidTag).
Exercise: Try decrypting with a different key and describe the error.
"""
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
k = AESGCM.generate_key(256); aes = AESGCM(k); nonce = os.urandom(12)
ct = aes.encrypt(nonce, b'secret', None)
print(aes.decrypt(nonce, ct, None))
