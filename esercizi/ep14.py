"""Da segreto condiviso a chiavi di sessione: HKDF
Checkpoint: Sessione Alice/Bob cifra e decifra in entrambe le direzioni (test roundtrip).
Esercizio: Spiega a parole perche' due chiavi direzionali riducono i rischi.
"""
import sys; sys.path.insert(0, '..')
from crypto_session import Session, generate_identity, public_bytes
a, b = generate_identity(), generate_identity()
alice = Session(a, public_bytes(b), True); bob = Session(b, public_bytes(a), False)
print(bob.decrypt(alice.encrypt('ciao Bob')))
