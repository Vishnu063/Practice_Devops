import os
resource = 'ec2'
healthy = {'system': 'pass', 'interface': 'dhcp', 'root': 'attached'}
failure = {'interface': 'disabled'}

def probe(system, interface, root):
    return 'System and guest status', [system,interface], bool(system=='pass' and interface=='dhcp' and root=='attached')
