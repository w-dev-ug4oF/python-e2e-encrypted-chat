"""Automated benchmark tests. Run from the repository root:
    python -m unittest discover -s tests -v
"""
import socket
import sys
import threading
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cryptography.exceptions import InvalidTag

from crypto_session import Session, fingerprint, generate_identity, public_bytes, safety_number
from framing import encode_message, recv_message, send_message
from relay import Relay


def make_pair():
    a, b = generate_identity(), generate_identity()
    return (Session(a, public_bytes(b), initiator=True),
            Session(b, public_bytes(a), initiator=False), a, b)


class TestSession(unittest.TestCase):
    def test_roundtrip_both_directions(self):
        alice, bob, _, _ = make_pair()
        self.assertEqual(bob.decrypt(alice.encrypt("hello")), "hello")
        self.assertEqual(alice.decrypt(bob.encrypt("reply")), "reply")

    def test_plaintext_not_in_envelope(self):
        alice, _, _, _ = make_pair()
        self.assertNotIn("secret", str(alice.encrypt("secret")))

    def test_tamper_rejected(self):
        alice, bob, _, _ = make_pair()
        env = alice.encrypt("intact")
        env["ct"] = env["ct"][:-4] + "AAAA"
        with self.assertRaises((InvalidTag, Exception)):
            bob.decrypt(env)

    def test_replay_rejected(self):
        alice, bob, _, _ = make_pair()
        env = alice.encrypt("only once")
        bob.decrypt(env)
        with self.assertRaises(ValueError):
            bob.decrypt(env)

    def test_wrong_recipient_cannot_decrypt(self):
        alice, _, _, _ = make_pair()
        eve = Session(generate_identity(), public_bytes(generate_identity()),
                      initiator=False)
        with self.assertRaises(Exception):
            eve.decrypt(alice.encrypt("not for Eve"))

    def test_safety_number_symmetric(self):
        a, b = generate_identity(), generate_identity()
        self.assertEqual(safety_number(public_bytes(a), public_bytes(b)),
                         safety_number(public_bytes(b), public_bytes(a)))


class TestFramingAndRelay(unittest.TestCase):
    def test_framing_roundtrip(self):
        left, right = socket.socketpair()
        send_message(left, {"text": "with accents and 😀"})
        self.assertEqual(recv_message(right), {"text": "with accents and 😀"})

    def test_relay_is_blind_and_queues_offline(self):
        relay = Relay()
        threading.Thread(target=relay.serve_forever, daemon=True).start()
        alice, bob, a_key, b_key = make_pair()
        alice_id = fingerprint(public_bytes(a_key))
        bob_id = fingerprint(public_bytes(b_key))
        alice_sock = socket.create_connection(("127.0.0.1", relay.port))
        send_message(alice_sock, {"id": alice_id})
        # Bob offline: the envelope is queued.
        send_message(alice_sock,
                     {"to": bob_id, "envelope": alice.encrypt("for later")})
        import time; time.sleep(0.2)
        bob_sock = socket.create_connection(("127.0.0.1", relay.port))
        send_message(bob_sock, {"id": bob_id})
        queued = recv_message(bob_sock)
        self.assertNotIn("for later", str(queued))
        self.assertEqual(bob.decrypt(queued["envelope"]), "for later")
        # The relay recorded metadata only.
        self.assertTrue(all(set(m) == {"from", "to", "size"}
                            for m in relay.metadata_log))
        relay.stop()


if __name__ == "__main__":
    unittest.main()
