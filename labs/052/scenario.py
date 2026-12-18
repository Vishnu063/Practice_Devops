import os
resource = 'strategy'
healthy = {'replicas': 3, 'capacity': 3, 'surge': 1, 'unavailable': 1}
failure = {'unavailable': 0}

def probe(replicas, capacity, surge, unavailable):
    return 'First scheduling options', capacity-replicas+unavailable, bool(replicas==3 and capacity==3 and unavailable==1 and surge<=1)
