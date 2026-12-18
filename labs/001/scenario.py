import os
resource = 'worker'
healthy = {'workers': 4, 'poll_ms': 100, 'retries': 2}
failure = {'poll_ms': 0}

def probe(workers, poll_ms, retries):
    return 'Poll calls per second', 1000/max(.01,poll_ms)*workers, bool(1000/max(.01,poll_ms)*workers<=100 and workers>=2)
