"""Decisioni e cicli: il programma che reagisce
Checkpoint: Mini-chat locale: ripete l'input finche' l'utente scrive 'esci'.
Esercizio: Conta i messaggi inviati e stampalo alla chiusura.
"""
n = 0
while True:
    msg = input('> ')
    if msg == 'esci': break
    n += 1; print('hai scritto:', msg)
print('messaggi:', n)
