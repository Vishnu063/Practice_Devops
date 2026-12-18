import os
resource = 'peering'
healthy = {'forward': 'pcx7', 'reverse': 'pcx7', 'state': 'active'}
failure = {'reverse': 'local'}

def probe(forward, reverse, state):
    return 'Round trip path', [forward,reverse], bool(forward==reverse=='pcx7' and state=='active')
