"""Liste, dizionari e funzioni: organizzare i dati
Checkpoint: funzione crea_messaggio(autore, testo) restituisce dict; lista cronologia stampata.
Esercizio: Aggiungi campo 'ora' e funzione che conta i messaggi per autore.
"""
def crea_messaggio(autore, testo):
    return {'autore': autore, 'testo': testo}
print(crea_messaggio('Ada', 'ciao'))
