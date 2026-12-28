"""From shared secret to session keys: HKDF
Checkpoint: Alice/Bob session encrypts and decrypts in both directions (roundtrip test).
Exercise: Explain in words why two directional keys reduce risk.
"""
import sys; sys.path.insert(0, '..')
from crypto_session import Session, generate_identity, public_bytes
a, b = generate_identity(), generate_identity()
alice = Session(a, public_bytes(b), True); bob = Session(b, public_bytes(a), False)
print(bob.decrypt(alice.encrypt('hello Bob')))
