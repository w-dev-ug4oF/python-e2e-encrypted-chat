"""Decisions and loops: the program that reacts
Checkpoint: Local mini-chat: repeats input until the user types 'exit'.
Exercise: Count sent messages and print the count on close.
"""
n = 0
while True:
    msg = input('> ')
    if msg == 'exit': break
    n += 1; print('you wrote:', msg)
print('messages:', n)
