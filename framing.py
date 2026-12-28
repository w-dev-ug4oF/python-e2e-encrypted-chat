"""Message framing over TCP (Episode 8).

TCP is a byte stream without boundaries: every JSON message is preceded
by 4 bytes holding its length (big-endian), so the receiver knows where
one message ends and the next begins.
"""
import json
import struct

MAX_MESSAGE = 64 * 1024  # declared limit: no unbounded messages


def encode_message(obj: dict) -> bytes:
    payload = json.dumps(obj, ensure_ascii=False).encode("utf-8")
    if len(payload) > MAX_MESSAGE:
        raise ValueError("message too large")
    return struct.pack(">I", len(payload)) + payload


def recv_exact(sock, n: int) -> bytes:
    """Read exactly n bytes or raise ConnectionError."""
    chunks = []
    remaining = n
    while remaining > 0:
        chunk = sock.recv(remaining)
        if not chunk:
            raise ConnectionError("connection closed by peer")
        chunks.append(chunk)
        remaining -= len(chunk)
    return b"".join(chunks)


def send_message(sock, obj: dict) -> None:
    sock.sendall(encode_message(obj))


def recv_message(sock) -> dict:
    (length,) = struct.unpack(">I", recv_exact(sock, 4))
    if length > MAX_MESSAGE:
        raise ValueError("declared message too large")
    return json.loads(recv_exact(sock, length).decode("utf-8"))
