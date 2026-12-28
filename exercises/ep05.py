"""Modules, files and errors: real projects with venv and pip
Checkpoint: Save and reload history from a file; missing file handled without crashing.
Exercise: Save the history as JSON and reload it (bridge to Ep. 6).
"""
try:
    print(open('history.txt').read())
except FileNotFoundError:
    print('no history yet: starting from zero')
