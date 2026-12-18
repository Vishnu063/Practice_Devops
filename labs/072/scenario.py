import os
resource = 'runner'
healthy = {'cli': 1.7, 'required': 1.7, 'backend': 'reachable'}
failure = {'cli': 1.4}

def probe(cli, required, backend):
    return 'Runner version', cli, bool(cli==required==1.7 and backend=='reachable')
