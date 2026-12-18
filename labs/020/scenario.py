import os
resource = 'billing'
healthy = {'s3_gib': 900, 'other_gib': 50, 'endpoint': 'on'}
failure = {'endpoint': 'off'}

def probe(s3_gib, other_gib, endpoint):
    return 'Daily estimate at lab rate', .05*(other_gib+(0 if endpoint=='on' else s3_gib)), bool(other_gib+(0 if endpoint=='on' else s3_gib)<=100 and s3_gib==900)
