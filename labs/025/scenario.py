import os
resource = 'asg'
healthy = {'desired': 2, 'max_size': 5, 'alarm': 'active'}
failure = {'max_size': 2}

def probe(desired, max_size, alarm):
    return 'Permitted scale out', max_size-desired, bool(4<=max_size<=6 and alarm=='active' and desired==2)
