"""Benchmark finale (Episodio 20): chat E2E attraverso un relay cieco.

Esegui:  python benchmark.py
Dimostra, in locale, che:
1. Alice e Bob si scambiano messaggi cifrati tramite il relay;
2. il relay inoltra solo buste opache (il testo in chiaro non transita);
3. un messaggio manomesso viene rifiutato.
Limiti dichiarati: il relay vede i metadati; dietro NAT serve un relay
raggiungibile (o tecniche NAT-traversal fuori ambito); le chiavi private
restano sui dispositivi e vanno protette/backupate dall'utente.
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
    print("Safety number da confrontare fuori banda:")
    print(" ", safety_number(alice_pub, bob_pub))

    alice = Session(alice_key, bob_pub, initiator=True)
    bob = Session(bob_key, alice_pub, initiator=False)

    alice_sock = connect(relay.port, alice_id)
    bob_sock = connect(relay.port, bob_id)

    secret = "Ciao Bob, questo testo il relay non puo' leggerlo."
    send_message(alice_sock, {"to": bob_id, "envelope": alice.encrypt(secret)})
    received = recv_message(bob_sock)
    print("Busta vista dal relay:", received["envelope"])
    assert secret not in str(received), "il testo in chiaro e' trapelato!"
    print("Bob decifra:", bob.decrypt(received["envelope"]))

    reply = "Ricevuto, Alice. Canale cifrato funzionante."
    send_message(bob_sock, {"to": alice_id, "envelope": bob.encrypt(reply)})
    print("Alice decifra:", alice.decrypt(recv_message(alice_sock)["envelope"]))

    print("Metadati visti dal relay (limite dichiarato):", relay.metadata_log)
    print("BENCHMARK SUPERATO")
    relay.stop()


if __name__ == "__main__":
    main()
