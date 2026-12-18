import os
resource = 'node'
healthy = {'kubelet': 'running', 'network': 'up', 'surviving': 2}
failure = {'kubelet': 'stopped'}

def probe(kubelet, network, surviving):
    return 'Lease renewed', kubelet=='running' and network=='up', bool(kubelet=='running' and network=='up' and surviving>=2)
