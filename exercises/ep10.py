"""SHA-256 hashes: fingerprints of data
Checkpoint: Same input = same hash; one changed character = unrecognizable hash.
Exercise: Compute fingerprints of two fake keys and compare them.
"""
import hashlib
print(hashlib.sha256(b'hello').hexdigest())
print(hashlib.sha256(b'hello!').hexdigest())
