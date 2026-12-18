import os
resource = 'dns'
healthy = {'policy': 'ClusterFirst', 'server': 'cluster', 'port': 53}
failure = {'policy': 'Default'}

def probe(policy, server, port):
    return 'Resolver used', server if policy=='ClusterFirst' else 'node', bool(policy=='ClusterFirst' and server=='cluster' and port==53)
