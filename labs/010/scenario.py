import os
resource = 'limits'
healthy = {'nofile': 512, 'clients': 200, 'overhead': 32}
failure = {'nofile': 128}

def probe(nofile, clients, overhead):
    return 'Descriptor headroom', nofile-clients-overhead, bool(clients>=200 and clients+overhead<=nofile<=1024)
