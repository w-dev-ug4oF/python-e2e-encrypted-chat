# Chat cifrata end-to-end in Python

[English](README.md)

Una chat cifrata end-to-end piccola, leggibile e **didattica**, costruita passo
passo nella serie Python di Common Resources & Power (20 episodi, dalle basi
di Python a un canale cifrato funzionante attraverso un relay cieco).

Usiamo solo librerie consolidate — nessuna crittografia inventata:

- Scambio chiavi **X25519** (Diffie–Hellman su curva ellittica)
- Derivazione chiavi **HKDF-SHA256**, una chiave per direzione
- Cifratura autenticata **AES-256-GCM** (confidenzialità + integrità)
- Numeri di sequenza autenticati: messaggi manomessi o riprodotti rifiutati
- Framing JSON con lunghezza prefissata su TCP, limite dichiarato 64 KiB
- **Relay cieco** che instrada buste opache e le accoda per destinatari
  offline — non possiede chiavi e non può leggere i contenuti
- Safety number da confrontare fuori banda contro attacchi man-in-the-middle

## Avvio rapido

```sh
pip install -r requirements.txt
python benchmark.py                      # demo end-to-end attraverso il relay
python -m unittest discover -s tests -v  # 8 test automatici
```

## Struttura

| File | Cosa fa |
| --- | --- |
| `crypto_session.py` | Chiavi identità, fingerprint, safety number, sessione cifrata |
| `framing.py` | Messaggi JSON con lunghezza prefissata su TCP |
| `relay.py` | Relay cieco con coda offline (solo metadati) |
| `benchmark.py` | Demo finale: Alice ↔ Bob attraverso il relay |
| `tests/test_benchmark.py` | Test roundtrip, manomissione, replay, destinatario sbagliato, relay cieco |
| `esercizi/` | Un piccolo esercizio per episodio (ep01–ep20) |

## Limiti dichiarati

È un progetto didattico, **non** un messenger di produzione:

- Il relay vede i **metadati**: chi parla con chi, quando, dimensione busta.
- Nessun ratchet di forward secrecy: una chiave identità compromessa espone
  le sessioni derivate. I messenger reali (es. Signal) aggiungono un double
  ratchet.
- Le chiavi private restano sul dispositivo: protezione e backup sono tuoi.
- Niente multi-dispositivo, gruppi o NAT traversal: dietro NAT serve un relay
  raggiungibile.
- Consegna fuori ordine rifiutata per scelta (sequenza stretta).

## Serie

- YouTube: https://www.youtube.com/@CommonResourcesPower
- Scuola: https://common-resources-power-school.pages.dev/
- Forum: https://common-resources-power.pages.dev/

## Licenza

MIT — vedi [LICENSE](LICENSE).
