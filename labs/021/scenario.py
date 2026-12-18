import os
resource = 'target'
healthy = {'probe': '/ready', 'port': 8080, 'expected': 200}
failure = {'probe': '/health'}

def probe(probe, port, expected):
    return 'Probe response', 200 if probe=='/ready' else 404, bool(probe=='/ready' and port==8080 and expected==200)
