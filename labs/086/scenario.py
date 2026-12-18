import os
resource = 'stats'
healthy = {'actual': 500000, 'estimate': 500000}
failure = {'estimate': 20}

def probe(actual, estimate):
    return 'Estimate ratio', estimate/actual, bool(actual==500000 and .8*actual<=estimate<=1.2*actual)
