import os
resource = 'state'
healthy = {'desired': 443, 'observed': 443, 'source': 'app'}
failure = {'observed': 80}

def probe(desired, observed, source):
    return 'Plan before and after', [observed,desired], bool(desired==observed==443 and source=='app')
