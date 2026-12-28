"""Public and private keys: the idea that changes everything
Checkpoint: Generate an identity, print public key and fingerprint; private key never printed/shared.
Exercise: Generate two identities and compare fingerprints.
"""
import sys; sys.path.insert(0, '..')
from crypto_session import generate_identity, public_bytes, fingerprint
k = generate_identity(); print(fingerprint(public_bytes(k)))
