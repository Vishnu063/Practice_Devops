import os
resource = 'unit'
healthy = {'cwd': '/srv/bill', 'config': 'app.ini', 'user': 'bill'}
failure = {'cwd': '/'}

def probe(cwd, config, user):
    return 'Resolved configuration', os.path.normpath(os.path.join(cwd,config)), bool(os.path.normpath(os.path.join(cwd,config))=='/srv/bill/app.ini' and user=='bill')
