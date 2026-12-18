import os
resource = 'secrets'
healthy = {'active': 9, 'cached': 9, 'old': 'disabled'}
failure = {'cached': 8}

def probe(active, cached, old):
    return 'Client credential generation', cached, bool(cached==active==9 and old=='disabled')
