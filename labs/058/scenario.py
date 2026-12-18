import os
resource = 'deletion'
healthy = {'disk': 'detached', 'controller': 'running', 'finalizers': 0}
failure = {'controller': 'stopped', 'finalizers': 1}

def probe(disk, controller, finalizers):
    return 'Pending cleanup callbacks', finalizers, bool(disk=='detached' and controller=='running' and finalizers==0)
