import os
resource = 'hpa'
healthy = {'request': 100, 'usage': 140, 'target': 70, 'metrics': 'on'}
failure = {'request': 0}

def probe(request, usage, target, metrics):
    return 'Utilization percent', 100*usage/request if request else 'undefined', bool(request>0 and usage/request>.7 and target==70 and metrics=='on')
