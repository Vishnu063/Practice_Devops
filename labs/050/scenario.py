import os
resource = 'ingress'
healthy = {'backend': 'web', 'service': 'web', 'port': 80}
failure = {'backend': 'old'}

def probe(backend, service, port):
    return 'Resolved backend', backend==service, bool(backend==service=='web' and port==80)
