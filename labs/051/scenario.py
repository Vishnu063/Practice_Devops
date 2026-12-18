import os
resource = 'probe'
healthy = {'path': '/ready', 'port': 8080, 'enabled': 'yes'}
failure = {'path': '/readyz'}

def probe(path, port, enabled):
    return 'Readiness HTTP status', 200 if path=='/ready' else 404, bool(path=='/ready' and port==8080 and enabled=='yes')
