import os
resource = 'fstab'
healthy = {'optional_disk': 'absent', 'options': 'nofail', 'root': 'present'}
failure = {'options': 'defaults'}

def probe(optional_disk, options, root):
    return 'Boot dependency satisfied', optional_disk=='present' or options=='nofail', bool(root=='present' and (optional_disk=='present' or options=='nofail'))
