import os
resource = 'pool'
healthy = {'instances': 6, 'per_instance': 12, 'maximum': 100}
failure = {'per_instance': 20}

def probe(instances, per_instance, maximum):
    return 'Remaining sessions', maximum-instances*per_instance, bool(instances==6 and 1<=per_instance and instances*per_instance<=maximum-10 and maximum==100)
