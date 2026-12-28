# End-to-End Encrypted Chat in Python

[Italiano](README.it.md)

A small, readable, **educational** end-to-end encrypted chat built step by step
in the Common Resources & Power Python series (20 episodes, from Python basics
to a working encrypted channel through a blind relay).

We build with consolidated libraries only — no home-grown cryptography:

- **X25519** key exchange (elliptic-curve Diffie–Hellman)
- **HKDF-SHA256** key derivation, one key per direction
- **AES-256-GCM** authenticated encryption (confidentiality + integrity)
- Authenticated sequence numbers: tampered or replayed messages are rejected
- Length-prefixed JSON framing over TCP, with a declared 64 KiB limit
- A **blind relay** that routes opaque envelopes and queues them for offline
  recipients — it holds no keys and cannot read content
- Safety numbers to compare out of band against man-in-the-middle attacks

## Quick start

```sh
pip install -r requirements.txt
python benchmark.py                      # end-to-end demo through the relay
python -m unittest discover -s tests -v  # 8 automated tests
```

## Layout

| File | What it does |
| --- | --- |
| `crypto_session.py` | Identity keys, fingerprints, safety numbers, encrypted session |
| `framing.py` | Length-prefixed JSON messages over TCP |
| `relay.py` | Blind relay with offline queue (metadata only) |
| `benchmark.py` | Final demo: Alice ↔ Bob through the relay |
| `tests/test_benchmark.py` | Roundtrip, tamper, replay, wrong-recipient, blind-relay tests |
| `esercizi/` | One small exercise per episode (ep01–ep20) |

## Honest limits

This is a teaching project, **not** a production messenger:

- The relay sees **metadata**: who talks to whom, when, and envelope size.
- No forward secrecy ratchet: a compromised identity key exposes past sessions
  derived from it. Real messengers (e.g. Signal) add a double ratchet.
- Identity keys live on the device; protecting and backing them up is on you.
- No multi-device sync, no group chat, no NAT traversal: behind NAT you need
  a reachable relay.
- Out-of-order delivery is rejected by design (strict sequence numbers).

## Series

- YouTube: https://www.youtube.com/@CommonResourcesPower
- School: https://common-resources-power-school.pages.dev/
- Forum: https://common-resources-power.pages.dev/

## License

MIT — see [LICENSE](LICENSE).
