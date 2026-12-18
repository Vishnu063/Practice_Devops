import os
resource = 'pod'
healthy = {'mode': 'production', 'image': 'v2', 'port': 8080}
failure = {'mode': 'prodution'}

def probe(mode, image, port):
    return 'Previous process exit', 0 if mode=='production' else 78, bool(mode=='production' and image=='v2' and port==8080)
