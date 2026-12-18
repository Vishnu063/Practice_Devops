import os
resource = 'capacity'
healthy = {'incoming': 1000, 'workers': 10, 'per_worker': 100, 'admitted': 950}
failure = {'workers': 2, 'admitted': 1000}

def probe(incoming, workers, per_worker, admitted):
    return 'Excess admitted requests', max(0,admitted-workers*per_worker), bool(incoming==1000 and per_worker==100 and 900<=admitted<=min(incoming,workers*per_worker) and workers<=12)
