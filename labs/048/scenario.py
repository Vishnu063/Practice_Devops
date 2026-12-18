import os
resource = 'registry'
healthy = {'tag': 'v23', 'auth': 'valid', 'registry': 'ecr'}
failure = {'tag': 'v32'}

def probe(tag, auth, registry):
    return 'Registry response', 404 if tag!='v23' else 200, bool(tag=='v23' and auth=='valid' and registry=='ecr')
