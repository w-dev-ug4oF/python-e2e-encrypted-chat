"""Protocol: framing, or where a message ends
Checkpoint: Two messages sent together arrive separate and intact (framing test).
Exercise: Send 100 messages in a row and verify order and content.
"""
import sys; sys.path.insert(0, '..')
from framing import encode_message
print(len(encode_message({'text': 'hello'})), 'bytes with prefix')
