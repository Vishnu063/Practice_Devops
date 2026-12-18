import os
resource = 'scheduler'
healthy = {'selector': 'linux', 'available': 'linux', 'cpu': 250}
failure = {'selector': 'windows'}

def probe(selector, available, cpu):
    return 'Matching nodes', int(selector==available), bool(selector==available=='linux' and cpu<=500)
