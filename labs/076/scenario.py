import os
resource = 'scrape'
healthy = {'target': 9091, 'listener': 9091, 'path': '/metrics'}
failure = {'target': 8080}

def probe(target, listener, path):
    return 'Scrape up', int(target==listener), bool(target==listener==9091 and path=='/metrics')
