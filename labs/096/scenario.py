import os
resource = 'breaker'
healthy = {'timeout_ms': 1000, 'attempts': 1, 'fallback': 'pending', 'key': 'on'}
failure = {'timeout_ms': 8000, 'attempts': 3, 'fallback': 'none', 'key': 'off'}

def probe(timeout_ms, attempts, fallback, key):
    return 'Worst case blocking ms', timeout_ms*attempts, bool(0<timeout_ms*attempts<=2000 and attempts>=1 and fallback=='pending' and key=='on')
