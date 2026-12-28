"""Framing dei messaggi su TCP (Episodio 8).

TCP e' un flusso di byte senza confini: ogni messaggio JSON viene preceduto
da 4 byte con la sua lunghezza (big-endian), cosi' chi riceve sa dove
finisce un messaggio e dove inizia il successivo.
"""
import json
import struct

MAX_MESSAGE = 64 * 1024  # limite dichiarato: niente messaggi illimitati


def encode_message(obj: dict) -> bytes:
    payload = json.dumps(obj, ensure_ascii=False).encode("utf-8")
    if len(payload) > MAX_MESSAGE:
        raise ValueError("messaggio troppo grande")
    return struct.pack(">I", len(payload)) + payload


def recv_exact(sock, n: int) -> bytes:
    """Legge esattamente n byte o solleva ConnectionError."""
    chunks = []
    remaining = n
    while remaining > 0:
        chunk = sock.recv(remaining)
        if not chunk:
            raise ConnectionError("connessione chiusa dal peer")
        chunks.append(chunk)
        remaining -= len(chunk)
    return b"".join(chunks)


def send_message(sock, obj: dict) -> None:
    sock.sendall(encode_message(obj))


def recv_message(sock) -> dict:
    (length,) = struct.unpack(">I", recv_exact(sock, 4))
    if length > MAX_MESSAGE:
        raise ValueError("messaggio dichiarato troppo grande")
    return json.loads(recv_exact(sock, length).decode("utf-8"))
