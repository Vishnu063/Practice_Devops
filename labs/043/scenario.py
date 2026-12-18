import os
resource = 'mount'
healthy = {'path': '/data', 'type': 'volume', 'record': 42}
failure = {'type': 'layer'}

def probe(path, type, record):
    return 'Read after recreation', record if type=='volume' and path=='/data' else 'missing', bool(type=='volume' and path=='/data' and record==42)
