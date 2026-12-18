import os
resource = 'iam'
healthy = {'put': 'allow', 'kms_generate': 'allow', 'encrypt': 'on'}
failure = {'kms_generate': 'deny'}

def probe(put, kms_generate, encrypt):
    return 'KMS GenerateDataKey result', kms_generate, bool(put==kms_generate=='allow' and encrypt=='on')
