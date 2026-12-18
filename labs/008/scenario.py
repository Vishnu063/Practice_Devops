import os
resource = 'storage'
healthy = {'queue': 900, 'iops': 100, 'incoming': 50}
failure = {'iops': 40}

def probe(queue, iops, incoming):
    return 'Drain time seconds', queue/(iops-incoming) if iops>incoming else 'infinite', bool(iops-incoming>=queue/60 and iops<=150)
