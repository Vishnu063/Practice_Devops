import os
resource = 'apply'
healthy = {'network': 1, 'instances': 2, 'quota': 2}
failure = {'instances': 0, 'quota': 1}

def probe(network, instances, quota):
    return 'Missing instances', 2-instances, bool(network==1 and instances==2 and quota>=instances)
