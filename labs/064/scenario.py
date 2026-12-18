import os
resource = 'manifest'
healthy = {'api': 'apps/v1', 'kind': 'Deployment', 'replicas': 3}
failure = {'api': 'extensions/v1beta1'}

def probe(api, kind, replicas):
    return 'Discovery match', api=='apps/v1', bool(api=='apps/v1' and kind=='Deployment' and replicas==3)
