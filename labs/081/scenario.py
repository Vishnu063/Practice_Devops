import os
resource = 'trace'
healthy = {'dns': 20, 'pool_wait': 40, 'query': 100, 'render': 40}
failure = {'pool_wait': 4840}

def probe(dns, pool_wait, query, render):
    return 'Critical span durations ms', [dns,pool_wait,query,render], bool(dns+pool_wait+query+render<400 and query==100)
