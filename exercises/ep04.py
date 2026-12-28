"""Lists, dictionaries and functions: organizing data
Checkpoint: create_message(author, text) returns a dict; history list printed.
Exercise: Add a 'time' field and a function counting messages per author.
"""
def create_message(author, text):
    return {'author': author, 'text': text}
print(create_message('Ada', 'hello'))
