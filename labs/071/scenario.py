import os
resource = 'state'
healthy = {'live': 'i-73', 'address': 'aws_instance.api', 'bound': 'i-73'}
failure = {'bound': 'none'}

def probe(live, address, bound):
    return 'Unmanaged object', bound!=live, bool(bound==live=='i-73' and address=='aws_instance.api')
