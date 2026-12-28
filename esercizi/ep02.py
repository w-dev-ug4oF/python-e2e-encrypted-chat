"""Testo, numeri e byte: come il computer vede i messaggi
Checkpoint: 'ciao 😀'.encode() e ritorno con decode senza perdita; lunghezze diverse spiegate.
Esercizio: Codifica tre frasi con accenti/emoji e confronta len testo e byte.
"""
testo = 'ciao 😀'
dati = testo.encode('utf-8')
print(len(testo), len(dati), dati.decode('utf-8'))
