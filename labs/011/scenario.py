import os
resource = 'vpc'
healthy = {'default_route': 'igw', 'ingress': 'ops', 'return_high': 'allow'}
failure = {'default_route': 'nat'}

def probe(default_route, ingress, return_high):
    return 'Inbound route target', default_route, bool(default_route=='igw' and ingress=='ops' and return_high=='allow')
