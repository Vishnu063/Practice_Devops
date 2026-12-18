import os
resource = 'policy'
healthy = {'source': 'web', 'selected': 'web', 'port': 8080, 'default': 'deny'}
failure = {'selected': 'jobs'}

def probe(source, selected, port, default):
    return 'Policy matches', source==selected, bool(source==selected=='web' and port==8080 and default=='deny')
