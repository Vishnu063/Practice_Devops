import os
resource = 'agent'
healthy = {'tail': '/var/log/api.log', 'current': '/var/log/api.log', 'permission': 'read'}
failure = {'tail': '/var/log/old.log'}

def probe(tail, current, permission):
    return 'Tracked file', tail, bool(tail==current=='/var/log/api.log' and permission=='read')
