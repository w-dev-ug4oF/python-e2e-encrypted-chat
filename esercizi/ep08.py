"""Protocollo: framing, ovvero dove finisce un messaggio
Checkpoint: Due messaggi inviati insieme arrivano separati e integri (test framing).
Esercizio: Invia 100 messaggi di fila e verifica ordine e contenuto.
"""
import sys; sys.path.insert(0, '..')
from framing import encode_message
print(len(encode_message({'testo': 'ciao'})), 'byte con prefisso')
