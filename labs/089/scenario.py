import os
resource = 'fallback'
healthy = {'incoming': 1000, 'local_hits': 850, 'attempts': 1}
failure = {'local_hits': 0, 'attempts': 3}

def probe(incoming, local_hits, attempts):
    return 'Database calls per second', (incoming-local_hits)*attempts, bool(incoming==1000 and 800<=local_hits<=incoming and (incoming-local_hits)*attempts<=200 and attempts>=1)
