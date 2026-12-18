import os
resource = 'alert'
healthy = {'hold': 3, 'threshold': 90}
failure = {'hold': 0}

def probe(hold, threshold):
    return 'Pages for spike and outage', [hold<=2,hold<=10], bool(2<hold<=5 and threshold==90)
