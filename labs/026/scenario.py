import os
resource = 'template'
healthy = {'approved': 7, 'selected': 7, 'artifact': 'present'}
failure = {'selected': 6}

def probe(approved, selected, artifact):
    return 'Launch revision', selected, bool(approved==selected==7 and artifact=='present')
