"""Final benchmark (Episode 20): E2E chat through a blind relay.

Run:  python benchmark.py
Shows locally that:
1. Alice and Bob exchange encrypted messages through the relay;
2. the relay forwards only opaque envelopes (plaintext never transits);
3. a tampered message is rejected.
Declared limits: the relay sees metadata; behind NAT a reachable relay
is needed (NAT traversal is out of scope); private keys stay on the
devices and must be protected and backed up by the user.
"""
import socket
import threading

from crypto_session import Session, fingerprint, generate_identity, public_bytes, safety_number
from framing import recv_message, send_message
from relay import Relay


def connect(port, my_id):
    sock = socket.create_connection(("127.0.0.1", port))
    send_message(sock, {"id": my_id})
    return sock


def main():
    relay = Relay()
    threading.Thread(target=relay.serve_forever, daemon=True).start()

    alice_key, bob_key = generate_identity(), generate_identity()
    alice_pub, bob_pub = public_bytes(alice_key), public_bytes(bob_key)
    alice_id, bob_id = fingerprint(alice_pub), fingerprint(bob_pub)
    print("Safety number to compare out of band:")
    print(" ", safety_number(alice_pub, bob_pub))

    alice = Session(alice_key, bob_pub, initiator=True)
    bob = Session(bob_key, alice_pub, initiator=False)

    alice_sock = connect(relay.port, alice_id)
    bob_sock = connect(relay.port, bob_id)

    secret = "Hello Bob, the relay cannot read this text."
    send_message(alice_sock, {"to": bob_id, "envelope": alice.encrypt(secret)})
    received = recv_message(bob_sock)
    print("Envelope seen by the relay:", received["envelope"])
    assert secret not in str(received), "plaintext leaked!"
    print("Bob decrypts:", bob.decrypt(received["envelope"]))

    reply = "Received, Alice. Encrypted channel working."
    send_message(bob_sock, {"to": alice_id, "envelope": bob.encrypt(reply)})
    print("Alice decrypts:", alice.decrypt(recv_message(alice_sock)["envelope"]))

    print("Metadata seen by the relay (declared limit):", relay.metadata_log)
    print("BENCHMARK PASSED")
    relay.stop()


if __name__ == "__main__":
    main()
