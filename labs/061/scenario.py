import os
resource = 'namespace'
healthy = {'namespace': 'prod', 'secret': 'prod', 'key': 'token'}
failure = {'secret': 'staging'}

def probe(namespace, secret, key):
    return 'Secret available locally', namespace==secret, bool(namespace==secret=='prod' and key=='token')
