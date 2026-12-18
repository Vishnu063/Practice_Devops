import os
resource = 'driver'
healthy = {'endpoint': 'writer', 'cache_seconds': 30, 'retry': 'yes'}
failure = {'endpoint': 'node1', 'cache_seconds': 3600}

def probe(endpoint, cache_seconds, retry):
    return 'Resolved target', endpoint, bool(endpoint=='writer' and cache_seconds<=60 and retry=='yes')
