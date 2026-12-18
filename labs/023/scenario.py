import os
resource = 'pool'
healthy = {'requests': 100, 'slots': 25, 'duration': 1, 'timeout': 6}
failure = {'slots': 10}

def probe(requests, slots, duration, timeout):
    return 'Estimated seconds', requests*duration/slots, bool(requests==100 and requests*duration/slots<min(5,timeout) and slots<=40)
