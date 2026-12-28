"""Chiavi pubbliche e private: l'idea che cambia tutto
Checkpoint: Generare identita', stampare chiave pubblica e fingerprint; privata mai stampata/condivisa.
Esercizio: Genera due identita' e confronta fingerprint.
"""
import sys; sys.path.insert(0, '..')
from crypto_session import generate_identity, public_bytes, fingerprint
k = generate_identity(); print(fingerprint(public_bytes(k)))
