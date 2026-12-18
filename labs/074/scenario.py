import os
resource = 'pipeline'
healthy = {'environment': 'stage', 'key': 'stage', 'role': 'stage', 'guard': 'on'}
failure = {'key': 'prod', 'role': 'prod', 'guard': 'off'}

def probe(environment, key, role, guard):
    return 'Target state and identity', [key,role], bool(environment==key==role=='stage' and guard=='on')
