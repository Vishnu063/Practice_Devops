import os
resource = 'replica'
healthy = {'source_version': 'on', 'dest_version': 'on', 'replicate': 'allow', 'prefix': 'reports'}
failure = {'dest_version': 'suspended'}

def probe(source_version, dest_version, replicate, prefix):
    return 'Destination accepts versions', dest_version=='on', bool(source_version==dest_version=='on' and replicate=='allow' and prefix=='reports')
