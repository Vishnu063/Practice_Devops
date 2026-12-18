import os
resource = 'lock'
healthy = {'holder': 'none', 'active': 'none', 'checked': 71}
failure = {'holder': '71', 'checked': 0}

def probe(holder, active, checked):
    return 'Lock owner and live run', [holder,active], bool(active=='none' and holder=='none' and checked==71)
