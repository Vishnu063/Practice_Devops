import os
resource = 'export'
healthy = {'limit_mb': 512, 'parallel': 2, 'batch': 100}
failure = {'batch': 400}

def probe(limit_mb, parallel, batch):
    return 'Peak resident MiB', parallel*batch*2, bool(parallel*batch*2<=limit_mb and parallel>=2 and limit_mb<=512)
