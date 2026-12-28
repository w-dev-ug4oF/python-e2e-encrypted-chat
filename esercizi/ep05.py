"""Moduli, file ed errori: progetti veri con venv e pip
Checkpoint: Salvare e ricaricare la cronologia su file; errore file assente gestito senza crash.
Esercizio: Salva la cronologia in JSON e ricaricala (ponte Ep.6).
"""
try:
    print(open('cronologia.txt').read())
except FileNotFoundError:
    print('nessuna cronologia: si parte da zero')
