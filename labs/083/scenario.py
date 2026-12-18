import os
resource = 'rds'
healthy = {'client': 'web2', 'allowed': 'web2', 'port': 5432, 'public': 'no'}
failure = {'allowed': 'web1'}

def probe(client, allowed, port, public):
    return 'TCP handshake', client==allowed, bool(client==allowed=='web2' and port==5432 and public=='no')
