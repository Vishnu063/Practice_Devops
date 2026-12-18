import os
resource = 'network'
healthy = {'frontend': 'shop', 'backend': 'shop', 'alias': 'api'}
failure = {'backend': 'default'}

def probe(frontend, backend, alias):
    return 'Embedded DNS lookup', frontend==backend, bool(frontend==backend=='shop' and alias=='api')
