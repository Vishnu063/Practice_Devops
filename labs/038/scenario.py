import os
resource = 'ports'
healthy = {'host': 18080, 'target': 8080, 'listener': 8080}
failure = {'target': 80}

def probe(host, target, listener):
    return 'Forwarding chain', [host,target,listener], bool(target==listener==8080 and host==18080)
