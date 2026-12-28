"""JSON e test: messaggi strutturati che si verificano da soli
Checkpoint: Test che un messaggio valido passa e uno senza 'testo' viene rifiutato.
Esercizio: Aggiungi limite lunghezza testo con test dedicato.
"""
import json
msg = {'autore': 'Ada', 'testo': 'ciao'}
assert json.loads(json.dumps(msg)) == msg
print('ok')
