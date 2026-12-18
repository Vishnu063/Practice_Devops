import os
resource = 'iam'
healthy = {'put': 'allow', 'get': 'allow', 'prefix': 'invoices'}
failure = {'get': 'deny'}

def probe(put, get, prefix):
    return 'GetObject decision', get, bool(put==get=='allow' and prefix=='invoices')
