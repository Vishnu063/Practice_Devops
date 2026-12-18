import os
resource = 'backend'
healthy = {'locking': 'on', 'key': 'prod', 'writers': 2}
failure = {'locking': 'off'}

def probe(locking, key, writers):
    return 'Admitted writers', 1 if locking=='on' else writers, bool(locking=='on' and key=='prod' and writers==2)
