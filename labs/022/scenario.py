import os
resource = 'alb'
healthy = {'a': 'HTTP', 'b': 'HTTP', 'c': 'HTTP', 'backend': 'HTTP'}
failure = {'b': 'HTTPS'}

def probe(a, b, c, backend):
    return 'Failed target handshakes', [a!=backend,b!=backend,c!=backend], bool(a==b==c==backend=='HTTP')
