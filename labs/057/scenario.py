import os
resource = 'config'
healthy = {'published': 8, 'loaded': 8, 'method': 'env'}
failure = {'loaded': 7}

def probe(published, loaded, method):
    return 'Worker value', loaded, bool(published==loaded==8 and method=='env')
