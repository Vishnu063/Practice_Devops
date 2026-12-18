import os
resource = 'mount'
healthy = {'destination': '/app/config', 'source': 'settings', 'read_only': 'yes'}
failure = {'destination': '/tmp/config'}

def probe(destination, source, read_only):
    return 'Mounted path', destination, bool(destination=='/app/config' and source=='settings' and read_only=='yes')
