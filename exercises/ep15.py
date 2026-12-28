"""Safety numbers: defending against the man in the middle (MITM)
Checkpoint: Identical safety number for Alice and Bob; it changes if a key is replaced.
Exercise: Simulate MITM with a third key and show the number changes.
"""
import sys; sys.path.insert(0, '..')
from crypto_session import generate_identity, public_bytes, safety_number
a, b = generate_identity(), generate_identity()
print(safety_number(public_bytes(a), public_bytes(b)))
