import os
resource = 'container'
healthy = {'command': 'serve', 'mode': 'prod', 'image': 'api1'}
failure = {'command': 'build'}

def probe(command, mode, image):
    return 'Process exit code', 0 if command=='serve' else 2, bool(command=='serve' and mode=='prod' and image=='api1')
