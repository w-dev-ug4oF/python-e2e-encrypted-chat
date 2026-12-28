"""Text, numbers and bytes: how the computer sees messages
Checkpoint: 'hello \U0001F600'.encode() and back with decode, no loss; different lengths explained.
Exercise: Encode three phrases with accents/emoji and compare text and byte lengths.
"""
text = 'hello \U0001F600'
data = text.encode('utf-8')
print(len(text), len(data), data.decode('utf-8'))
