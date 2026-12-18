import os
resource = 'versions'
healthy = {'current': 42, 'history': '41,42', 'marker': 'absent'}
failure = {'marker': 'present'}

def probe(current, history, marker):
    return 'GET result', 404 if marker=='present' else 200, bool(current==42 and history=='41,42' and marker=='absent')
