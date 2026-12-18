import os
resource = 'recovery'
healthy = {'detect': 5, 'restore': 15, 'dns': 5, 'lag': 3}
failure = {'restore': 40, 'lag': 12}

def probe(detect, restore, dns, lag):
    return 'Modeled RTO and RPO minutes', [detect+restore+dns,lag], bool(detect==5 and dns==5 and 0<restore and detect+restore+dns<=30 and 0<=lag<=5)
