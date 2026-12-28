"""X25519 in Python: generating and exchanging public keys
Checkpoint: Alice and Bob exchange public keys and compute the same shared secret (never transmitted).
Exercise: Verify that a third party with another key gets a different secret.
"""
import sys; sys.path.insert(0, '..')
from crypto_session import generate_identity, public_bytes
from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PublicKey
a, b = generate_identity(), generate_identity()
s1 = a.exchange(X25519PublicKey.from_public_bytes(public_bytes(b)))
s2 = b.exchange(X25519PublicKey.from_public_bytes(public_bytes(a)))
assert s1 == s2; print('identical shared secret, never transmitted')
