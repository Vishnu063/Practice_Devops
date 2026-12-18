import os
resource = 'volume'
healthy = {'capacity': 100, 'visible': 30, 'hidden_cache': 10, 'audit': 25}
failure = {'hidden_cache': 65}

def probe(capacity, visible, hidden_cache, audit):
    return 'Allocated MiB', visible+hidden_cache+audit, bool(visible+hidden_cache+audit<=capacity*.85 and audit==25 and capacity==100)
