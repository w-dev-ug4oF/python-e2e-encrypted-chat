"""JSON and tests: structured messages that verify themselves
Checkpoint: A valid message passes; one without 'text' is rejected.
Exercise: Add a text length limit with a dedicated test.
"""
import json
msg = {'author': 'Ada', 'text': 'hello'}
assert json.loads(json.dumps(msg)) == msg
print('ok')
