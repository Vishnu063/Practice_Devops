import os
resource = 'policy'
healthy = {'identity': 'allow', 'boundary': 'staging', 'org_deny': 'production'}
failure = {'boundary': 'development'}

def probe(identity, boundary, org_deny):
    return 'Effective staging decision', identity=='allow' and boundary=='staging', bool(identity=='allow' and boundary=='staging' and org_deny=='production')
