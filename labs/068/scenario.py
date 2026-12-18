import os
resource = 'database'
healthy = {'physical': 'ledger7', 'declared': 'ledger7', 'prevent_destroy': 'yes'}
failure = {'declared': 'ledger8', 'prevent_destroy': 'no'}

def probe(physical, declared, prevent_destroy):
    return 'Replacement proposed', physical!=declared, bool(physical==declared=='ledger7' and prevent_destroy=='yes')
