import os
resource = 'memory'
healthy = {'limit': 384, 'heap': 256, 'native': 64}
failure = {'heap': 384}

def probe(limit, heap, native):
    return 'OOM flag', heap+native>limit, bool(heap+native<=limit<=512 and heap>=192)
