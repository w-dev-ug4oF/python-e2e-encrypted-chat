"""Sessione cifrata end-to-end (Episodi 11-15, 18).

Solo librerie consolidate (`cryptography`), nessuna crittografia inventata:
- scambio chiavi X25519 (Diffie-Hellman su curva ellittica),
- derivazione chiavi HKDF-SHA256,
- cifratura autenticata AES-256-GCM (confidenzialita' + integrita').

Ogni direzione usa una chiave diversa e ogni messaggio porta un numero di
sequenza autenticato (AAD): messaggi manomessi o riprodotti (replay)
vengono rifiutati.
"""
import base64
import hashlib
import os

from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric.x25519 import (
    X25519PrivateKey,
    X25519PublicKey,
)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.hkdf import HKDF


def generate_identity() -> X25519PrivateKey:
    return X25519PrivateKey.generate()


def public_bytes(private_key: X25519PrivateKey) -> bytes:
    return private_key.public_key().public_bytes(
        serialization.Encoding.Raw, serialization.PublicFormat.Raw
    )


def fingerprint(pub: bytes) -> str:
    """Identificativo pseudonimo derivato dalla chiave pubblica."""
    return hashlib.sha256(pub).hexdigest()[:16]


def safety_number(pub_a: bytes, pub_b: bytes) -> str:
    """Numero da confrontare fuori banda (voce, di persona) contro MITM.

    Simmetrico: entrambe le parti calcolano lo stesso valore.
    """
    first, second = sorted([pub_a, pub_b])
    digest = hashlib.sha256(b"safety-v1" + first + second).hexdigest()
    digits = "".join(str(int(digest[i:i + 2], 16) % 10) for i in range(0, 60, 2))
    return " ".join(digits[i:i + 5] for i in range(0, 30, 5))


class Session:
    """Canale cifrato tra due identita'. `initiator` decide le direzioni."""

    def __init__(self, my_private: X25519PrivateKey, peer_public: bytes,
                 initiator: bool):
        shared = my_private.exchange(X25519PublicKey.from_public_bytes(peer_public))
        my_pub = public_bytes(my_private)
        first, second = sorted([my_pub, peer_public])
        material = HKDF(
            algorithm=hashes.SHA256(),
            length=64,
            salt=hashlib.sha256(first + second).digest(),
            info=b"chat-e2e-python-v1",
        ).derive(shared)
        key_initiator_to_responder, key_responder_to_initiator = (
            material[:32], material[32:]
        )
        if initiator:
            self._send_key = AESGCM(key_initiator_to_responder)
            self._recv_key = AESGCM(key_responder_to_initiator)
        else:
            self._send_key = AESGCM(key_responder_to_initiator)
            self._recv_key = AESGCM(key_initiator_to_responder)
        self._send_seq = 0
        self._last_recv_seq = -1

    def encrypt(self, plaintext: str) -> dict:
        """Restituisce la 'busta' opaca che viaggia sul relay."""
        seq = self._send_seq
        self._send_seq += 1
        nonce = os.urandom(12)  # mai riutilizzare un nonce con la stessa chiave
        aad = f"v1:{seq}".encode()
        ciphertext = self._send_key.encrypt(nonce, plaintext.encode("utf-8"), aad)
        return {
            "v": 1,
            "seq": seq,
            "nonce": base64.b64encode(nonce).decode(),
            "ct": base64.b64encode(ciphertext).decode(),
        }

    def decrypt(self, envelope: dict) -> str:
        seq = envelope["seq"]
        if seq <= self._last_recv_seq:
            raise ValueError("replay o messaggio fuori ordine rifiutato")
        nonce = base64.b64decode(envelope["nonce"])
        ciphertext = base64.b64decode(envelope["ct"])
        # Solleva InvalidTag se il messaggio e' stato manomesso.
        plaintext = self._recv_key.decrypt(nonce, ciphertext, f"v1:{seq}".encode())
        self._last_recv_seq = seq
        return plaintext.decode("utf-8")
